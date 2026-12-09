# Run inside a sagemath container (Sage 8.x/py2 or 9.x/py3):
#   sage -python -u run_old.py <repo_dir> <out.json> [per_call_timeout_s]
# Evaluates the old malb/lwe-estimator (single estimator.py, 2017-2022) on the frozen params in params.py.
# estimator.py is exec'd into this module's globals (same as Sage's load()); everything of ours lives in main()
# so that our names never clobber the estimator's module-level names (e.g. Sage's `e`, `pi`).
from __future__ import print_function
import sys, os, json, time, traceback, signal, inspect, math
from functools import partial
from sage.all import *

_repo, _out = sys.argv[1], sys.argv[2]
_per_call_timeout = int(sys.argv[3]) if len(sys.argv) > 3 else 900
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from params import PARAMS

_records, _meta = [], {"repo_dir": _repo, "argv": sys.argv, "start": time.time(),
                       "sage_version": str(version()), "python": sys.version.split()[0]}

def _dump():
    with open(_out, "w") as f:
        json.dump({"meta": _meta, "records": _records}, f, indent=1, default=str)

def _log2(x):
    try:
        return float(RR(x).log2())
    except Exception:
        try:
            return math.log(float(x), 2)
        except Exception:
            return None

def _toint(x):
    try:
        return int(x)
    except Exception:
        return None if x is None else str(x)

def _getk(v, *keys):
    for k in keys:
        try:
            return v[k]
        except Exception:
            continue
    return None

class _Timeout(Exception):
    pass

def _alarm(signum, frame):
    raise _Timeout("per-call timeout %ss" % _per_call_timeout)
signal.signal(signal.SIGALRM, _alarm)

def _fail(stage, exc_, **kw):
    rec = dict(stage=stage, failure=(repr(exc_)[:200] + " | " + traceback.format_exc()[-600:]).replace("\n", " "))
    rec.update(kw)
    _records.append(rec)
    _dump()
    print("FAIL", stage, kw, repr(exc_)[:200])
    sys.stdout.flush()

def _argnames(f):
    try:
        return inspect.getargspec(f).args
    except Exception:
        return list(inspect.signature(f).parameters)

try:
    _src = open(os.path.join(_repo, "estimator.py")).read()
    exec(compile(_src, os.path.join(_repo, "estimator.py"), "exec", 0, True), globals())  # dont_inherit: no print_function leak
except Exception as exc_:
    _fail("load", exc_); sys.exit(0)


def main():
    g = globals()
    has_new_api = "estimate_lwe" in g and "reduction_cost_model" in _argnames(g["estimate_lwe"])
    _meta["api"] = "2017-06+ (reduction_cost_model)" if has_new_api else "legacy (pre 2017-06-04 refactor)"

    def sigma_of(kind, eta):
        if kind == "cb":
            return sqrt(RR(eta) / 2)
        return sqrt((RR(2 * eta + 1) ** 2 - 1) / 12)

    def alpha_of(sigma, q):
        # old-estimator convention: alpha = s/q with s = sqrt(2*pi)*stddev  (== alphaf(sigma, q, sigma_is_stddev=True))
        if "alphaf" in g:
            try:
                return g["alphaf"](sigma, q, sigma_is_stddev=True)
            except TypeError:
                pass
        return sqrt(2 * pi) * sigma / q

    models = {}
    if has_new_api and "BKZ" in g:
        BKZ = g["BKZ"]
        for label, attr, kw in [("sieve", "sieve", {}), ("qsieve", "qsieve", {}), ("ADPS16_classical", "ADPS16", {}),
                                ("ADPS16_quantum", "ADPS16", {"mode": "quantum"}), ("enum", "enum", {})]:
            f = getattr(BKZ, attr, None)
            if f is None:
                continue
            models[label] = partial(f, **kw) if kw else f
        _meta["model_check_log2cost_beta400_d1000"] = {}
        for label, f in models.items():
            try:
                _meta["model_check_log2cost_beta400_d1000"][label] = _log2(f(400, 1000))
            except Exception as exc_:
                _meta["model_check_log2cost_beta400_d1000"][label] = "error " + repr(exc_)[:100]
    _dump()

    ALGOS = ("usvp", "dec", "dual")
    ALL = ("mitm", "arora-gb", "bkw", "usvp", "dec", "dual")

    for p_name, p_n, p_q, p_kind, p_eta, p_m in PARAMS:
        sigma = sigma_of(p_kind, p_eta)
        alpha = alpha_of(sigma, p_q)
        secret = "normal" if p_kind == "cb" else (-p_eta, p_eta)
        if not has_new_api:
            # legacy API: estimate_lwe(n, alpha, q, [samples], skip, small, secret_bounds, h); cost = sieve_or_enum default
            t0 = time.time(); signal.alarm(_per_call_timeout)
            try:
                args = _argnames(g["estimate_lwe"])
                kw = dict(skip=("mitm", "arora-gb", "bkw"))
                if "samples" in args: kw["samples"] = p_m
                if p_kind == "u" and "secret_bounds" in args: kw["secret_bounds"] = (-p_eta, p_eta); kw["small"] = True
                res = g["estimate_lwe"](p_n, alpha, p_q, **kw)
                signal.alarm(0)
            except BaseException as exc_:
                signal.alarm(0); _fail("estimate", exc_, param_set=p_name, cost_model="legacy-default"); continue
            for attack, v in dict(res).items():
                try:
                    rec = dict(param_set=p_name, cost_model="legacy-default(sieve_or_enum)", attack=str(attack), route="legacy",
                               log2_rop=_log2(_getk(v, "rop", "bop")), beta=_toint(_getk(v, "beta", "k")),
                               d=_toint(_getk(v, "d", "m")), raw=repr(v)[:400], seconds=round(time.time() - t0, 1))
                    _records.append(rec); print("OK", p_name, attack, rec["log2_rop"]); sys.stdout.flush()
                except Exception as exc_:
                    _fail("parse", exc_, param_set=p_name, attack=str(attack), raw=repr(v)[:400])
            _dump()
            continue
        for label, rc in models.items():
            for algo in ALGOS:
                t0 = time.time(); signal.alarm(_per_call_timeout)
                try:
                    skip = tuple(a for a in ALL if a != algo)
                    res = g["estimate_lwe"](p_n, alpha, p_q, secret_distribution=secret, m=p_m, reduction_cost_model=rc, skip=skip)
                    signal.alarm(0)
                except BaseException as exc_:
                    signal.alarm(0)
                    _fail("estimate", exc_, param_set=p_name, cost_model=label, attack=algo, seconds=round(time.time() - t0, 1))
                    continue
                for attack, v in dict(res).items():
                    try:
                        rec = dict(param_set=p_name, cost_model=label, attack=str(attack), route="estimate_lwe",
                                   log2_rop=_log2(_getk(v, "rop")), beta=_toint(_getk(v, "beta")), d=_toint(_getk(v, "d")),
                                   raw=repr(v)[:400], seconds=round(time.time() - t0, 1))
                        _records.append(rec); print("OK", p_name, label, attack, rec["log2_rop"], rec["beta"]); sys.stdout.flush()
                    except Exception as exc_:
                        _fail("parse", exc_, param_set=p_name, cost_model=label, attack=str(attack), raw=repr(v)[:400])
                _dump()
    _meta["end"] = time.time()
    _dump()
    print("DONE", _out)

main()
