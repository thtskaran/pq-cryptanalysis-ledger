#!/usr/bin/env python3
"""Were most first severe results obtained with techniques already published at release?
(pre-registered: notes/breakthrough-search/PREREG_09_known_technique.md)

Reads data/ledger/known_technique/units.csv, the two coding passes (coder_a_*.csv, coder_b_*.csv) and the third
reading (adjudication*.csv); writes final.csv, analysis/out/known_technique.md and .json.
"""
import glob
import json
import os
import sys
import warnings

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from second_strike import load, cluster_of, OUT, LED  # noqa: E402

warnings.filterwarnings("ignore")
DIR = os.environ.get("KNOWN_TECHNIQUE_DIR") or os.path.join(LED, "known_technique")
OUT = os.environ.get("KNOWN_TECHNIQUE_OUT") or OUT   # both overridable only for the dry run on synthetic codes
B, SEED = 20000, 20270109
LEVEL = 1 - 0.05 / 9
KNOWN = {"known-applied", "known-pitfall"}


def read(prefix):
    fs = sorted(glob.glob(os.path.join(DIR, prefix + "_*.csv")))
    if not fs:
        return None
    D = pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False) for f in fs], ignore_index=True)
    D["ledger_row"] = D["ledger_row"].astype(int)
    D["technique_status"] = D["technique_status"].str.strip().str.lower()
    return D.drop_duplicates(["scheme_id", "ledger_row"]).set_index(["scheme_id", "ledger_row"])


def cand(D, U, rule="all"):
    """Candidate-level code: 1 if every (rule='all') or any (rule='any') first-day row is known."""
    k = D["technique_status"].isin(KNOWN)
    out = {}
    for sid, g in U.groupby("scheme_id"):
        v = [bool(k.get((sid, r), False)) for r in g["ledger_row"]]
        out[sid] = int(all(v) if rule == "all" else any(v))
    return pd.Series(out)


def kappa(x, y):
    x, y = np.array(x), np.array(y)
    po = float((x == y).mean())
    pe = sum((x == c).mean() * (y == c).mean() for c in sorted(set(x) | set(y)))
    return round(po, 10), (round((po - pe) / (1 - pe), 10) if pe < 1 else float("nan"))


def boot_share(x, cl, level=LEVEL, seed=SEED):
    """x: 0/1 Series indexed by candidate; cl: cluster per candidate. Percentile intervals at 95% and `level`."""
    rng = np.random.default_rng(seed)
    u = sorted(cl.unique())
    M = np.array([[x[cl.index[cl == c]].sum(), (cl == c).sum()] for c in u], dtype=float)
    S = M[rng.integers(0, len(M), size=(B, len(M)))].sum(1)
    v = S[:, 0] / S[:, 1]
    a = (1 - level) / 2
    return {"n": int(len(x)), "known": int(x.sum()), "share": float(x.mean()),
            "ci95": [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))],
            "ci_adj": [float(np.percentile(v, 100 * a)), float(np.percentile(v, 100 * (1 - a)))]}


def boot_diff(x, cl, g, seed=SEED + 1):
    rng = np.random.default_rng(seed)
    u = sorted(cl.unique())
    M = np.array([[x[cl.index[(cl == c) & g]].sum(), ((cl == c) & g).sum(), x[cl.index[(cl == c) & ~g]].sum(), ((cl == c) & ~g).sum()] for c in u], dtype=float)
    S = M[rng.integers(0, len(M), size=(B, len(M)))].sum(1)
    ok = (S[:, 1] > 0) & (S[:, 3] > 0)
    v = S[ok, 0] / S[ok, 1] - S[ok, 2] / S[ok, 3]
    return {"diff": float(x[g].mean() - x[~g].mean()), "ci95": [float(np.percentile(v, 2.5)), float(np.percentile(v, 97.5))]}


def f2(v):
    return f"[{v[0]:.2f}, {v[1]:.2f}]"


def main():
    U = pd.read_csv(os.path.join(DIR, "units.csv"), dtype=str, keep_default_na=False)
    U["ledger_row"] = U["ledger_row"].astype(int)
    A, Bc = read("coder_a"), read("coder_b")
    md = ["# Were most first severe results obtained with techniques already published at release? (pre-registration 09)", ""]
    res = {}

    def done():
        open(os.path.join(OUT, "known_technique.md"), "w").write("\n".join(md) + "\n")
        json.dump(res, open(os.path.join(OUT, "known_technique.json"), "w"), indent=1)
        print("\n".join(md))

    if A is None or Bc is None:
        md.append("Both coding passes are not yet present; nothing computed.")
        return done()
    keys = list(zip(U["scheme_id"], U["ledger_row"]))
    miss = [k for k in keys if k not in A.index or k not in Bc.index]
    ca, cb = cand(A, U), cand(Bc, U)
    po, kap = kappa(ca.values, cb.values)
    ra = pd.Series([A["technique_status"].get(k, "missing") for k in keys])
    rb = pd.Series([Bc["technique_status"].get(k, "missing") for k in keys])
    po4, k4 = kappa(ra.values, rb.values)
    res["reliability"] = {"candidates": int(len(ca)), "agreement": po, "kappa": kap, "rows": len(keys), "row_agreement4": po4, "row_kappa4": k4, "rows_missing": len(miss)}
    md += [f"Two coding passes over {len(keys)} rows of {len(ca)} candidates ({len(miss)} rows missing from a pass). Candidate level, known against not: "
           f"agreement **{po:.2f}**, Cohen's kappa **{kap:.2f}** (bar 0.60). Row level, four codes: agreement {po4:.2f}, kappa {k4:.2f}.", "",
           pd.crosstab(ra.rename("pass A"), rb.rename("pass B")).to_markdown(), ""]
    J = read("adjudication")
    pending = [s for s in ca.index if ca[s] != cb[s] and (J is None or s not in J.index.get_level_values(0))]
    if pending:
        md += [f"{len(pending)} candidates on which the passes differ await a third reading: " + ", ".join(pending) + ".", "",
               "The pre-registered test is not run until they are settled."]
        res["pending"] = pending
        return done()
    F = A.copy()
    F["decided_by"] = "pass A (the passes agree on the candidate)"
    if J is not None:
        for k, r in J.iterrows():
            for c in ("technique_status", "prior_work", "evidence"):
                if c in J.columns:
                    F.loc[k, c] = r[c]
            F.loc[k, "decided_by"] = "third reading"
    F.reset_index().to_csv(os.path.join(DIR, "final.csv"), index=False)
    x = cand(F, U)
    S, a = load()
    cl = cluster_of(S, a).reindex(x.index)
    if kap < 0.6:
        verdict = "NOT MEASURABLE (kappa below 0.6)"
    prim = boot_share(x, cl)
    if kap >= 0.6:
        verdict = "YES, MOST" if prim["ci_adj"][0] > 0.5 else "NO, A MINORITY" if prim["ci_adj"][1] < 0.5 else "INCONCLUSIVE"
    # ---- stricter bar added on 2026-12-27 before the outcome was computed (LOG.md): a coder on a different model
    # codes a seeded sample of 40 candidates; kappa below 0.6 against the adjudicated coding voids the result.
    C = read("coder_c")
    cnote = []
    if C is not None:
        Us = U[U["scheme_id"].isin(set(C.index.get_level_values(0)))]
        cc = cand(C, Us)
        ref = x.reindex(cc.index)
        poc, kc = kappa(cc.values, ref.values)
        res["different_model_check"] = {"candidates": int(len(cc)), "agreement": poc, "kappa": kc, "known_under_c": int(cc.sum()),
                                        "known_under_adjudicated": int(ref.sum()), "disagree": [s for s in cc.index if cc[s] != ref[s]]}
        cnote = [f"Different-model check (added before the outcome was computed): a third coder on another model coded a seeded sample of {len(cc)} "
                 f"candidates. Agreement with the adjudicated coding, known against not: {poc:.2f}, kappa **{kc:.2f}** (bar 0.60). Known in the sample: "
                 f"{int(cc.sum())} of {len(cc)} under that coder, {int(ref.sum())} of {len(cc)} under the adjudicated coding. Candidates on which they differ: "
                 + (", ".join(res["different_model_check"]["disagree"]) or "none") + ".", ""]
        if kc < 0.6 and not verdict.startswith("NOT MEASURABLE"):
            verdict = "NOT ESTABLISHED (" + verdict.lower() + " on the two passes, but the different-model check is below 0.6)"
    res["primary"] = {**prim, "verdict": verdict, "level": LEVEL}
    md += [f"Adjudicated: row codes " + ", ".join(f"{u} {v}" for u, v in F.loc[keys, "technique_status"].value_counts().items()) + ".", "",
           f"## Primary", "", f"First severe event obtained with a technique or pitfall already published at release: **{prim['known']} of {prim['n']} candidates "
           f"({prim['share']:.2f})**; attacker-cluster bootstrap 95% {f2(prim['ci95'])}, {100 * LEVEL:.2f}% {f2(prim['ci_adj'])}.", "",
           f"**Pre-registered verdict: {verdict}** (yes needs the {100 * LEVEL:.2f}% lower limit above 0.5).", ""] + cnote + ["## Secondary (descriptive)", "",
           "| group | candidates | known | share | cluster 95% |", "|---|---:|---:|---:|---|"]
    info = U.drop_duplicates("scheme_id").set_index("scheme_id")
    comp = info["competition"].reindex(x.index)
    sec = {}

    def add(name, idx, xx=None):
        xx = x if xx is None else xx
        idx = [i for i in idx if i in xx.index]
        if len(idx) == 0:
            return
        r = boot_share(xx[idx], cl[idx])
        sec[name] = r
        md.append(f"| {name} | {r['n']} | {r['known']} | {r['share']:.2f} | {f2(r['ci95'])} |")

    for c in ["NIST-PQC", "NIST-ADDSIG", "KpqC", "NGCC"]:
        add(c, x.index[comp == c])
    add("three earlier processes", x.index[comp != "NGCC"])
    first = a.sort_values("date", kind="stable").groupby("scheme_id").first()
    lvl = first["level"].reindex(x.index)
    add("first event is a core result", x.index[lvl == "core"])
    add("first event is design-level", x.index[lvl == "glue"])
    fam = info["family_group"].reindex(x.index)
    for g in ["lattice-structured", "lattice-unstructured", "code", "multivariate"]:
        add("family: " + g, x.index[fam == g])
    add("first event within 78 days", x.index[first["day"].reindex(x.index) <= 78])
    strong = a[a["strong"]].groupby("scheme_id")["day"].min()
    add("candidates whose first event is strong", [i for i in x.index if i in strong.index and strong[i] <= first["day"].get(i, np.inf)])
    unclear = [s for s, g in U.groupby("scheme_id") if any(F["technique_status"].get((s, r), "") == "unclear" for r in g["ledger_row"])]
    add("unclear left out", [i for i in x.index if i not in unclear])
    add("laxer rule: any first-day row known", x.index, cand(F, U, "any"))
    add("pass A's own coding", x.index, ca)
    add("pass B's own coding", x.index, cb)
    res["secondary"] = sec
    d = boot_diff(x, cl, comp == "NGCC")
    res["ngcc_minus_earlier"] = d
    kk = F.loc[keys, "technique_status"]
    days = first["day"].reindex(x.index)
    md += ["", f"NGCC minus the three earlier processes: {d['diff']:+.2f}, cluster 95% {f2(d['ci95'])}. Rows coded known-applied: {int((kk == 'known-applied').sum())}; "
           f"known-pitfall: {int((kk == 'known-pitfall').sum())}; new: {int((kk == 'new').sum())}; unclear: {int((kk == 'unclear').sum())}. "
           f"Median days from release to the first event: known {days[x == 1].median():.0f}, not known {days[x == 0].median():.0f}.", ""]
    res["median_days"] = {"known": float(days[x == 1].median()), "not_known": float(days[x == 0].median())}
    # ---- added after the adversarial review (notes/breakthrough-search/ADVERSARY_09_report.md); not pre-registered
    T = pd.read_csv(os.path.join(LED, "attack_techniques.csv"), dtype=str, keep_default_na=False)
    T["row_index"] = T["row_index"].astype(int)
    tech = T.drop_duplicates("row_index").set_index("row_index")["technique"]
    U2 = U.copy()
    U2["technique"] = [tech.get(r, "") for r in U2["ledger_row"]]
    soft = {s for s, g in U2.groupby("scheme_id") if g["technique"].isin(["generic-bound-cap", "parameter-estimate-refinement"]).all()}
    big = cl.value_counts().index[0]
    post = {}

    def addp(name, idx):
        idx = [i for i in idx if i in x.index]
        r = boot_share(x[idx], cl[idx])
        post[name] = r
        md.append(f"| {name} | {r['n']} | {r['known']} | {r['share']:.2f} | {f2(r['ci95'])} | {r['ci_adj'][0]:.2f} |")

    md += ["## Added after the adversarial review (not pre-registered)", "",
           f"The margin of the primary test over 0.5 is {prim['ci_adj'][0] - 0.5:.3f}. Subsets on which the reviewer showed it is not kept:", "",
           f"| subset | candidates | known | share | cluster 95% | {100 * LEVEL:.2f}% lower limit |", "|---|---:|---:|---:|---|---:|"]
    addp("all (the pre-registered test)", x.index)
    addp("without NGCC", x.index[comp != "NGCC"])
    addp("NGCC alone", x.index[comp == "NGCC"])
    addp("without candidates whose first-day rows are all a length cap or a parameter shortfall", [i for i in x.index if i not in soft])
    addp("first event run, or below 128 bits", [i for i in x.index if i in strong.index and strong[i] <= first["day"].get(i, np.inf)])
    addp("first event aimed at the hardness problem", x.index[lvl == "core"])
    addp("without the largest attacker cluster", x.index[cl != big])
    res["after_review"] = post
    later = {s: int(((a["scheme_id"] == s) & (a["date"] > a.loc[a["scheme_id"] == s, "date"].min())).sum()) for s in x.index}
    kl = [s for s in x.index if x[s] == 1 and later[s] > 0]
    md += ["", f"Candidates whose first-day rows are all a length cap or a parameter shortfall: {len(soft)} (known: {int(x[list(soft)].sum())}). "
           f"Largest attacker cluster: {big} ({int((cl == big).sum())} candidates). "
           f"Of the {int(x.sum())} candidates with a known first event, {len(kl)} have a later severe row in the ledger; those rows are not coded.", "",
           "Median days from release to the first event, by process (known / not known; candidates): " + "; ".join(
               f"{c} {days[(x == 1) & (comp == c)].median():.1f} / {days[(x == 0) & (comp == c)].median():.1f} "
               f"({int(((x == 1) & (comp == c)).sum())} / {int(((x == 0) & (comp == c)).sum())})" for c in ["NIST-PQC", "NIST-ADDSIG", "KpqC", "NGCC"])
           + f"; three earlier processes {days[(x == 1) & (comp != 'NGCC')].median():.1f} / {days[(x == 0) & (comp != 'NGCC')].median():.1f}.", "",
           "The reviewer's own re-coding of four flagged lines gives 89 of 132 and a lower limit of 0.49; its range over the doubtful lines is 80 to 96 "
           "of 132 (0.61 to 0.73). The two coders are instances of one model; a coder on another model could not be run.", ""]
    res["later_severe_among_known"] = len(kl)
    done()


if __name__ == "__main__":
    main()
