# Run inside a sagemath container:  sage -python -u run_new.py <repo_dir> <out.json> [per_call_timeout_s] [param1,param2,...]
# Evaluates the malb/lattice-estimator checkout in <repo_dir> on the frozen parameters in params.py.
# Robust to API changes between 2021-10 and 2026: every lookup has fallbacks and every failure is recorded.
import sys, os, json, time, traceback, signal, inspect, math
from functools import partial
repo, out = sys.argv[1], sys.argv[2]
per_call_timeout = int(sys.argv[3]) if len(sys.argv) > 3 else 900
only = sys.argv[4].split(",") if len(sys.argv) > 4 and sys.argv[4] else None
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, repo)
from params import PARAMS
from sage.all import RR

records, meta = [], {"repo_dir": repo, "argv": sys.argv, "start": time.time()}

def dump():
    with open(out, "w") as f:
        json.dump({"meta": meta, "records": records}, f, indent=1, default=str)

def log2(x):
    try:
        return float(RR(x).log2())
    except Exception:
        try:
            return math.log(float(x), 2)
        except Exception:
            return None

def toint(x):
    try:
        return int(x)
    except Exception:
        return None if x is None else str(x)


def getk(v, *keys):
    for k in keys:
        try:
            if k in v:
                return v[k]
        except Exception:
            pass
        try:
            return v[k]
        except Exception:
            continue
    return None

class Timeout(Exception):
    pass

def _alarm(signum, frame):
    raise Timeout("per-call timeout %ss" % per_call_timeout)
signal.signal(signal.SIGALRM, _alarm)

def fail(stage, exc, **kw):
    rec = dict(stage=stage, failure=(repr(exc)[:200] + " | " + traceback.format_exc()[-600:]).replace("\n", " "))
    rec.update(kw)
    records.append(rec)
    dump()
    print("FAIL", stage, kw, repr(exc)[:200], flush=True)

# ---- import ---------------------------------------------------------------
try:
    import estimator
    meta["sage_version"] = str(__import__("sage.all", fromlist=["version"]).version())
    meta["python"] = sys.version.split()[0]
except Exception as e:
    fail("import", e); sys.exit(0)

def first(*getters):
    for g in getters:
        try:
            v = g()
            if v is not None:
                return v
        except Exception:
            pass
    return None

Params = first(lambda: estimator.LWE.Parameters,
               lambda: estimator.lwe_parameters.LWEParameters,
               lambda: estimator.lwe.LWEParameters,
               lambda: estimator.LWEParameters)
ND = first(lambda: estimator.ND, lambda: estimator.nd.NoiseDistribution, lambda: estimator.NoiseDistribution)
CB = first(lambda: ND.CenteredBinomial, lambda: ND.CentredBinomial)
UNI = first(lambda: ND.Uniform)
red = first(lambda: estimator.reduction)
RC = first(lambda: estimator.RC, lambda: red.RC)
LWE = first(lambda: estimator.LWE, lambda: estimator.lwe)
meta["api"] = dict(Params=repr(Params), ND=repr(ND), CB=repr(CB), RC=repr(RC), LWE=repr(LWE))
if Params is None or CB is None:
    fail("api", RuntimeError("no Parameters/CenteredBinomial class found")); sys.exit(0)

# ---- cost models ------------------------------------------------------------
def get_model(name, **kw):
    cls = getattr(red, name, None) if red is not None else None
    inst = getattr(RC, name, None) if RC is not None else None
    if cls is None and inst is None:
        return None
    if not kw:
        return inst if inst is not None else cls
    # need a variant (e.g. ADPS16 quantum)
    if cls is not None and inspect.isclass(cls):
        try:
            return cls(**kw)             # 2022-06 onwards: mode is an __init__ parameter
        except TypeError:
            return partial(inst if inst is not None else cls(), **kw)   # 2022-01..06: mode is a __call__ parameter
    return partial(cls if cls is not None else inst, **kw)             # pre-2022-01: plain functions

MODEL_SPECS = [("ADPS16_classical", "ADPS16", {}), ("ADPS16_quantum", "ADPS16", {"mode": "quantum"}),
               ("MATZOV", "MATZOV", {}), ("ChaLoy21", "ChaLoy21", {}), ("Kyber_AGPS20", "Kyber", {}),
               ("BDGL16", "BDGL16", {}), ("CheNgu12", "CheNgu12", {})]
if os.environ.get("MODELS"):
    keep = os.environ["MODELS"].split(",")
    MODEL_SPECS = [m for m in MODEL_SPECS if m[0] in keep]
models = {}
meta["model_check_log2cost_beta400_d1000"] = {}
for label, attr, kw in MODEL_SPECS:
    m = get_model(attr, **kw)
    if m is None:
        meta["model_check_log2cost_beta400_d1000"][label] = "absent"
        continue
    try:
        meta["model_check_log2cost_beta400_d1000"][label] = log2(m(400, 1000))
        models[label] = m
    except Exception as e:
        meta["model_check_log2cost_beta400_d1000"][label] = "error: " + repr(e)[:100]
dump()

# ---- attacks ------------------------------------------------------------------
DENY = ("arora-gb", "bkw", "bdd_mitm_hybrid", "dual_mitm_hybrid")
estimate_fn = first(lambda: LWE.estimate)

def individual_attacks():
    mods = [first(lambda: estimator.lwe_primal), first(lambda: estimator.lwe_dual), LWE, estimator]
    names = {"usvp": "primal_usvp", "bdd": "primal_bdd", "bdd_hybrid": "primal_hybrid", "dual": "dual", "dual_hybrid": "dual_hybrid"}
    found = {}
    for k, fn in names.items():
        for mod in mods:
            f = getattr(mod, fn, None) if mod is not None else None
            if f is not None:
                found[k] = f
                break
    return found

def run_one(params_obj, rc):
    """returns dict attack -> Cost"""
    if estimate_fn is not None:
        kw = dict(red_cost_model=rc)
        try:
            sig = inspect.signature(estimate_fn)
            if "quiet" in sig.parameters: kw["quiet"] = True
            if "deny_list" in sig.parameters: kw["deny_list"] = DENY
            if "jobs" in sig.parameters: kw["jobs"] = 1
        except Exception:
            kw["quiet"] = True; kw["deny_list"] = DENY
        res = estimate_fn(params_obj, **kw)
        return dict(res), "LWE.estimate"
    res = {}
    for k, f in individual_attacks().items():
        try:
            res[k] = f(params_obj, red_cost_model=rc)
        except Exception as e:
            res[k] = e
    return res, "individual"

for name, n, q, kind, eta, m in PARAMS:
    if only and name not in only:
        continue
    try:
        if kind == "cb":
            Xs = CB(eta); Xe = CB(eta)
        else:
            Xs = UNI(-eta, eta); Xe = UNI(-eta, eta)
        P = Params(n=n, q=q, Xs=Xs, Xe=Xe, m=m, tag=name)
    except Exception as e:
        fail("params", e, param_set=name); continue
    for label, rc in models.items():
        t0 = time.time()
        signal.alarm(per_call_timeout)
        try:
            res, route = run_one(P, rc)
            signal.alarm(0)
        except BaseException as e:
            signal.alarm(0)
            fail("estimate", e, param_set=name, cost_model=label, seconds=round(time.time() - t0, 1))
            continue
        for attack, v in res.items():
            if isinstance(v, Exception):
                fail("attack", v, param_set=name, cost_model=label, attack=attack); continue
            try:
                rec = dict(param_set=name, cost_model=label, attack=str(attack), route=route,
                           log2_rop=log2(v["rop"]), beta=toint(getk(v, "beta")), d=toint(getk(v, "d")),
                           raw=repr(v)[:400], seconds=round(time.time() - t0, 1))
            except Exception as e:
                fail("parse", e, param_set=name, cost_model=label, attack=str(attack), raw=repr(v)[:400]); continue
            records.append(rec)
            print("OK", name, label, attack, rec["log2_rop"], rec["beta"], flush=True)
        dump()
meta["end"] = time.time()
dump()
print("DONE", out, flush=True)
