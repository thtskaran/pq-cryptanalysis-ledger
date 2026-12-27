#!/usr/bin/env python3
"""Attempt 12: designers' attack records and first severe results in six symmetric competitions.
(pre-registered: notes/breakthrough-search/PREREG_12_attack_record_symmetric.md)

Exposure: `attack_record = yes` in data/ledger/attack_record_sym/final.csv, built from two independent coding
passes and the third reading of their disagreements. Outcome: first severe result as coded for attempts 6 and 8
(data/ledger/competitions*/final.csv). Primary: Cox model stratified by competition, with the exposure and log
of the number of designers; attacker-cluster bootstrap at 1 - 0.05/12.
Output: analysis/out/attack_record_sym.md, .json; data/ledger/attack_record_sym/final.csv
"""
import glob
import json
import os
import sys
import warnings

import numpy as np
import pandas as pd
from lifelines import CoxTimeVaryingFitter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from second_strike import OUT, LED  # noqa: E402

warnings.filterwarnings("ignore")
DIR = os.environ.get("ATTACK_RECORD_SYM_DIR") or os.path.join(LED, "attack_record_sym")
OUT = os.environ.get("ATTACK_RECORD_SYM_OUT") or OUT   # both overridable only for the mechanical dry run on synthetic codes
BOOT, SEED = int(os.environ.get("ATTACK_RECORD_SYM_BOOT") or 2000), 20270112
LEVEL = 1 - 0.05 / 12
SLUG = {"AES 1998": "aes", "eSTREAM 2005": "estream", "SHA-3 2008": "sha3", "CAESAR 2014": "caesar", "PHC 2014": "phc", "NIST LWC 2019": "lwc"}


def read(prefix):
    fs = sorted(glob.glob(os.path.join(DIR, prefix + "_*.csv")))
    if not fs:
        return None
    return pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False) for f in fs], ignore_index=True).drop_duplicates("unit_id").set_index("unit_id")


def kappa(x, y):
    x, y = np.array(x), np.array(y)
    po = float((x == y).mean())
    pe = sum((x == c).mean() * (y == c).mean() for c in sorted(set(x) | set(y)))
    return round(po, 10), (round((po - pe) / (1 - pe), 10) if pe < 1 else float("nan"))


def build_final(A, B, units):
    adj = [pd.read_csv(f, dtype=str, keep_default_na=False) for f in sorted(glob.glob(os.path.join(DIR, "adjudication*.csv")))]
    J = pd.concat(adj, ignore_index=True).set_index("unit_id") if adj else pd.DataFrame()
    rows, pending = [], []
    for u in units:
        a = A.loc[u] if u in A.index else None
        b = B.loc[u] if u in B.index else None
        ra = a["attack_record"] if a is not None else "unobtainable"
        rb = b["attack_record"] if b is not None else "unobtainable"
        nd = (a["n_designers"] if a is not None and a["n_designers"] not in ("", "0") else (b["n_designers"] if b is not None else ""))
        base = {"unit_id": u, "n_designers": nd}
        if u in J.index:
            r = J.loc[u]
            rows.append({**base, "attack_record": r["attack_record"], "evidence_id": r.get("evidence_id", ""), "decided_by": "third reading"})
        elif ra == "unobtainable" and rb == "unobtainable":
            rows.append({**base, "attack_record": "unobtainable", "evidence_id": "", "decided_by": "neither pass identified the designers"})
        elif "unobtainable" in (ra, rb):
            k = b if ra == "unobtainable" else a
            rows.append({**base, "attack_record": k["attack_record"], "evidence_id": k["evidence_id"], "decided_by": "one pass only"})
        elif ra == rb:
            rows.append({**base, "attack_record": ra, "evidence_id": a["evidence_id"], "decided_by": "both passes agree"})
        else:
            pending.append(u)
    return pd.DataFrame(rows), pending


def outcomes():
    """One row per candidate: time to the first severe result or to the end of observation."""
    D = pd.concat([pd.read_csv(os.path.join(LED, d, "final.csv"), dtype=str, keep_default_na=False) for d in ("competitions", "competitions2")], ignore_index=True)
    import re
    D["unit_id"] = [SLUG[c] + ":" + re.sub(r"[^A-Za-z0-9]+", "-", n).strip("-").lower() for c, n in zip(D["competition"], D["candidate"])]
    t0 = pd.to_datetime(D["t0"], errors="coerce")
    end = (pd.to_datetime(D["end_of_observation"], errors="coerce") - t0).dt.days.astype(float).clip(lower=0.5)
    sev = (pd.to_datetime(D["first_severe_date"], errors="coerce") - t0).dt.days.astype(float)
    ev = sev.notna() & (sev <= end)
    D["event"] = ev.astype(int)
    D["stop"] = np.where(ev, sev.clip(lower=0.5), end)
    D["e78"] = (ev & (sev <= 78)).astype(int)
    D["practical"] = (ev & (D["first_severe_class"] == "break-practical")).astype(int)
    D["cluster"] = np.where(ev & ~D["attacker_group"].isin(["", "none"]), D["attacker_group"], "unit:" + D["unit_id"])
    return D.set_index("unit_id")[["competition", "event", "stop", "e78", "practical", "cluster"]]


def table(O, X, event="event"):
    df = O.join(X[["x", "logn"]], how="inner").reset_index().rename(columns={"unit_id": "id"})
    df["start"] = 0.0
    if event != "event":
        df["stop"] = np.where(df[event] == 1, df["stop"], df["stop"])
        df["event"] = df[event]
    return df


def fit(df, covs=("x", "logn"), strata="competition"):
    covs = [c for c in covs if df[c].nunique() > 1]
    m = CoxTimeVaryingFitter()
    m.fit(df[["id", "start", "stop", "event"] + covs + [strata]], id_col="id", event_col="event", start_col="start", stop_col="stop", strata=[strata])
    return m


def wald(df, covs=("x", "logn"), strata="competition"):
    out = {"n": int(len(df)), "exposed": int(df["x"].sum()), "events_exposed": int(df.loc[df["x"] == 1, "event"].sum()),
           "events_other": int(df.loc[df["x"] == 0, "event"].sum())}
    try:
        r = fit(df, covs, strata).summary.loc["x"]
        out.update({"hr": float(np.exp(r["coef"])), "ci95": [float(np.exp(r["coef lower 95%"])), float(np.exp(r["coef upper 95%"]))], "p": float(r["p"])})
    except Exception as ex:  # noqa: BLE001
        out.update({"hr": None, "error": str(ex)[:80]})
    return out


def boot(df):
    rng = np.random.default_rng(SEED)
    cl = sorted(df["cluster"].unique())
    members = {c: df.index[df["cluster"] == c].tolist() for c in cl}
    hrs, fail = [], 0
    for _ in range(BOOT):
        pick = rng.choice(cl, len(cl), replace=True)
        idx = [i for c in pick for i in members[c]]
        d = df.loc[idx].copy()
        d["id"] = np.arange(len(d))
        try:
            h = float(np.exp(fit(d).params_["x"]))
            if not np.isfinite(h) or h > 1e6 or h < 1e-6:
                raise ValueError
            hrs.append(h)
        except Exception:  # noqa: BLE001
            fail += 1
    v, al = np.array(hrs), (1 - LEVEL) / 2
    return {"failed_share": fail / BOOT, "boot_ci95": [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))],
            "boot_ci_adj": [float(np.percentile(v, 100 * al)), float(np.percentile(v, 100 * (1 - al)))]}


def mh_rr(df, col):
    """Mantel-Haenszel risk ratio (exposed over unexposed) across competitions."""
    num = den = 0.0
    for _, g in df.groupby("competition"):
        a, n1 = g.loc[g["x"] == 1, col].sum(), (g["x"] == 1).sum()
        c, n0 = g.loc[g["x"] == 0, col].sum(), (g["x"] == 0).sum()
        if n1 and n0:
            num += a * n0 / len(g)
            den += c * n1 / len(g)
    return float(num / den) if den else None


def f(r):
    if r.get("hr") is None:
        return "not estimable"
    return f"{r['hr']:.2f} [{r['ci95'][0]:.2f}, {r['ci95'][1]:.2f}], p = {r['p']:.4f}"


def main():
    U = pd.read_csv(os.path.join(DIR, "units.csv"), dtype=str)
    units = U["unit_id"].tolist()
    A, B = read("coder_a"), read("coder_b")
    md = ["# Attempt 12: designers' attack records and first severe results in six symmetric competitions", "",
          "Pre-registered in `notes/breakthrough-search/PREREG_12_attack_record_symmetric.md`. Generated by `analysis/attack_record_sym.py`.", ""]
    if A is None or B is None:
        md += ["Coding not present yet: nothing computed."]
        open(os.path.join(OUT, "attack_record_sym.md"), "w").write("\n".join(md) + "\n")
        print("coding not present")
        return
    both = [u for u in units if u in A.index and u in B.index and A.loc[u, "attack_record"] in ("yes", "no") and B.loc[u, "attack_record"] in ("yes", "no")]
    po, k = kappa([A.loc[u, "attack_record"] for u in both], [B.loc[u, "attack_record"] for u in both])
    res = {"units": len(units), "both_coded": len(both), "agreement": po, "kappa": k}
    md += ["## Reliability", "",
           f"Units {len(units)}; coded yes or no by both passes {len(both)}; agreement {int(round(po * len(both)))} of {len(both)} ({po:.2f}); "
           f"Cohen's kappa **{k:.2f}** (bar 0.6).", ""]
    if not (k >= 0.6):
        md += ["**MEASUREMENT FAILED: kappa below the pre-registered bar. No model is fitted.**"]
        res["verdict"] = "MEASUREMENT FAILED"
        open(os.path.join(OUT, "attack_record_sym.md"), "w").write("\n".join(md) + "\n")
        json.dump(res, open(os.path.join(OUT, "attack_record_sym.json"), "w"), indent=1)
        print("kappa", k)
        return
    F, pending = build_final(A, B, units)
    if pending:
        md += [f"Awaiting the third reading of {len(pending)} disagreements: " + ", ".join(pending), ""]
        open(os.path.join(OUT, "attack_record_sym.md"), "w").write("\n".join(md) + "\n")
        pd.DataFrame({"unit_id": pending}).to_csv(os.path.join(DIR, "pending.csv"), index=False)
        print("pending", len(pending))
        return
    F.to_csv(os.path.join(DIR, "final.csv"), index=False)
    F = F.set_index("unit_id")
    ok = F[F["attack_record"].isin(["yes", "no"])].copy()
    nd = pd.to_numeric(ok["n_designers"], errors="coerce")
    ok["logn"] = np.log(nd.fillna(nd.median()).clip(lower=1))
    ok["x"] = (ok["attack_record"] == "yes").astype(int)
    O = outcomes()
    T = table(O, ok)
    prim = wald(T)
    prim.update(boot(T.set_index("id", drop=False)))
    lo, hi = prim["boot_ci_adj"]
    verdict = "YES, PROTECTIVE" if hi < 1 else ("YES, HARMFUL" if lo > 1 else "INCONCLUSIVE")
    res.update({"left_out_unobtainable": int((F["attack_record"] == "unobtainable").sum()), "primary": prim, "verdict": verdict,
                "decided_by": F["decided_by"].value_counts().to_dict(), "level": LEVEL})
    md += [f"Decided by: {res['decided_by']}. Left out as unobtainable: {res['left_out_unobtainable']}.", "",
           "## Primary test", "",
           f"Candidates {prim['n']}; with an attack record {prim['exposed']}; first severe results {prim['events_exposed']} among them and "
           f"{prim['events_other']} among the others.", "",
           f"Hazard ratio for an attack record (Cox, stratified by competition, with log designers): **{prim['hr']:.2f}**; "
           f"model 95% [{prim['ci95'][0]:.2f}, {prim['ci95'][1]:.2f}], p = {prim['p']:.4f}; attacker-cluster bootstrap 95% "
           f"[{prim['boot_ci95'][0]:.2f}, {prim['boot_ci95'][1]:.2f}], **{100 * LEVEL:.2f}% [{lo:.2f}, {hi:.2f}]** "
           f"({100 * prim['failed_share']:.1f}% of {BOOT} replicates did not converge and were dropped).", "",
           f"**Verdict: {verdict}.**", "",
           "## Secondary (not used for the verdict)", "", "| analysis | n | exposed | events exposed / other | hazard ratio [95%], p |", "|---|---|---|---|---|"]
    sec = {}

    def add(name, df, covs=("x", "logn"), strata="competition"):
        r = wald(df, covs, strata)
        sec[name] = r
        md.append(f"| {name} | {r['n']} | {r['exposed']} | {r['events_exposed']} / {r['events_other']} | {f(r)} |")

    add("without the team-size term", T, ("x",))
    Tp = T.copy()
    Tp["event"] = Tp["practical"]
    add("practical breaks only (others censored at the end of observation)", Tp)
    add("without SHA-3 2008", T[T["competition"] != "SHA-3 2008"])
    for c in sorted(T["competition"].unique()):
        add(c + " alone", T[T["competition"] == c])
    for nm, C in (("pass A alone", A), ("pass B alone", B)):
        c = C.reindex(ok.index)["attack_record"]
        X2 = ok.copy()
        X2["x"] = (c == "yes").astype(int)
        add(nm, table(O, X2[c.isin(["yes", "no"])]))
    pq = os.path.join(LED, "attack_record", "final.csv")
    if os.path.exists(pq):
        try:
            import attack_record as ar
            S, a = ar.load()
            S = S[S["competition"].isin(ar.PROCESSES)]
            a = a[a["scheme_id"].isin(S.index)]
            Fp = pd.read_csv(pq, dtype=str, keep_default_na=False).set_index("scheme_id")
            okp = Fp[Fp["attack_record"].isin(["yes", "no"])].copy()
            ndp = pd.to_numeric(okp["n_designers"], errors="coerce")
            okp["logn"] = np.log(ndp.fillna(ndp.median()).clip(lower=1))
            okp["x"] = (okp["attack_record"] == "yes").astype(int)
            Tq = ar.table(S, a, okp)[["id", "competition", "x", "logn", "start", "stop", "event"]]
            add("symmetric and post-quantum together (includes attempt 10's seen result)", pd.concat([T[["id", "competition", "x", "logn", "start", "stop", "event"]], Tq], ignore_index=True))
        except Exception as ex:  # noqa: BLE001
            md.append(f"| symmetric and post-quantum together | not computed: {str(ex)[:60]} | | | |")
    rr = mh_rr(T, "e78")
    md += ["", f"Severe result within 78 days, Mantel-Haenszel risk ratio across competitions (with against without an attack record): "
           + (f"{rr:.2f}" if rr is not None else "not estimable") + f" ({int(T.loc[T['x'] == 1, 'e78'].sum())} of {int((T['x'] == 1).sum())} against "
           f"{int(T.loc[T['x'] == 0, 'e78'].sum())} of {int((T['x'] == 0).sum())}).", "",
           "## Shares by competition", "", "| competition | candidates | with an attack record | first severe result: with / without |", "|---|---|---|---|"]
    for c, d in T.groupby("competition", sort=True):
        e1, n1 = int(d.loc[d["x"] == 1, "event"].sum()), int((d["x"] == 1).sum())
        e0, n0 = int(d.loc[d["x"] == 0, "event"].sum()), int((d["x"] == 0).sum())
        md.append(f"| {c} | {len(d)} | {n1} | {e1} of {n1} / {e0} of {n0} |")
    res["secondary"] = sec
    res["rr78"] = rr
    open(os.path.join(OUT, "attack_record_sym.md"), "w").write("\n".join(md) + "\n")
    json.dump(res, open(os.path.join(OUT, "attack_record_sym.json"), "w"), indent=1)
    print(verdict, prim["hr"], prim["boot_ci_adj"])


if __name__ == "__main__":
    main()
