#!/usr/bin/env python3
"""What kind of findings make up the AI-era excess? (pre-registered: notes/breakthrough-search/PREREG_01_*.md)

For each KEM/signature candidate, the level (assumption / design) of its first severe event within 78 days of public
release, from the technique code of that row. Primary statistic: the design-level share among NGCC first events minus
the share in the three earlier processes pooled, with an attacker-cluster bootstrap. Codings C1 (the paper's split)
and S (structural-key-recovery and trivial-trapdoor moved to the assumption side).
Output: analysis/out/level_of_excess.md, .json
"""
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import survival  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LED = os.path.join(ROOT, "data", "ledger")
OUT = os.path.join(ROOT, "analysis", "out")
W = 78
B = 20000
SEED = 20261226
C1 = {"lattice-reduction", "dual-attack", "meet-in-the-middle", "subfield-subring-structure", "quantum-algorithm",
      "algebraic-groebner-xl", "minrank", "rank-decoding", "isd-decoding", "uov-oil-space", "equivalence-problem-solver",
      "torsion-point-isogeny", "decryption-failure-reaction", "statistical-distinguisher", "weak-key-class",
      "parameter-estimate-refinement", "symmetric-primitive-structure", "braid-conjugacy-cloaking"}
CODINGS = {"C1": C1, "S": C1 | {"structural-key-recovery", "trivial-trapdoor"}, "C2": C1 - {"decryption-failure-reaction"}}
PRE = ["NIST-PQC", "NIST-ADDSIG", "KpqC"]
KEX = {"ngcc-adkex", "ngcc-afs-kex", "ngcc-cretake", "ngcc-dkex", "ngcc-loom", "ngcc-mamba-nike", "ngcc-nev-ake",
       "ngcc-niike", "ngcc-triq-kex"}


def severe_rows(A, definition):
    a = survival.drop_refuted(A)
    a = a[a["event_class"].isin(survival.SEVERE) & (a["scope"] != "variant")]
    bits = pd.to_numeric(a["sec_after_bits"], errors="coerce")
    if definition == "strong":
        a = a[(a["event_class"] == "break-practical") | (bits < 128)]
    elif definition == "practical":
        a = a[a["event_class"] == "break-practical"]
    return a


def load():
    S0 = pd.read_csv(os.path.join(LED, "schemes.csv"), dtype=str, keep_default_na=False)
    A = pd.read_csv(os.path.join(LED, "attacks.csv"), dtype=str, keep_default_na=False)
    T = pd.read_csv(os.path.join(LED, "attack_techniques.csv"), dtype=str, keep_default_na=False)
    T["row_index"] = T["row_index"].astype(int)
    T = T.drop_duplicates("row_index").set_index("row_index")
    S = survival.build_table(S0, A)
    S = S[S["type"].isin(["KEM", "SIG"])].set_index("scheme_id")
    return S, A, T


def candidate_table(S, A, T, definition="all"):
    """One row per candidate: first severe event within the window, its level under each coding, its attacker
    group, and whether it has any assumption-level / design-level severe row within the window."""
    a = severe_rows(A, definition).copy()
    a = a[a["scheme_id"].isin(S.index)]
    a["date"] = pd.to_datetime(a["event_date"], errors="coerce")
    a["t0"] = a["scheme_id"].map(S["t0"])
    a["days"] = (a["date"] - a["t0"]).dt.days
    a = a[a["days"] <= W]
    a["technique"] = [T["technique"].get(i) for i in a.index]
    a["group"] = [T["attacker_group"].get(i) for i in a.index]
    a["ai"] = a["discoverer"] != "human"
    missing = a[a["technique"].isna()]
    a = a[a["technique"].notna()]
    rows = []
    for sid, d in a.groupby("scheme_id"):
        first = d[d["date"] == d["date"].min()]
        r = {"scheme_id": sid, "competition": S.loc[sid, "competition"], "group": first["group"].iloc[0],
             "first_techniques": ";".join(sorted(set(first["technique"])))}
        for name, aset in CODINGS.items():
            r[f"first_{name}"] = "assumption" if first["technique"].isin(aset).any() else "design"
            r[f"anyA_{name}"] = bool(d["technique"].isin(aset).any())
            r[f"anyD_{name}"] = bool((~d["technique"].isin(aset)).any())
        rows.append(r)
    E = pd.DataFrame(rows).set_index("scheme_id")
    C = S[["competition"]].join(E.drop(columns="competition"), how="left")
    C["event"] = C["group"].notna()
    C["cluster"] = np.where(C["event"], C["group"], "scheme:" + C.index)
    C["era"] = np.where(C["competition"] == "NGCC", "NGCC", "earlier")
    return C, a, missing


def boot_share_difference(C, coding, levels=(0.95, 0.99)):
    E = C[C["event"]]
    cl = sorted(E["cluster"].unique())
    pos = {c: i for i, c in enumerate(cl)}
    M = np.zeros((len(cl), 4))   # design NGCC, events NGCC, design earlier, events earlier
    for sid, r in E.iterrows():
        i = pos[r["cluster"]]
        o = 0 if r["era"] == "NGCC" else 2
        M[i, o] += r[f"first_{coding}"] == "design"
        M[i, o + 1] += 1
    tot = M.sum(0)
    point = tot[0] / tot[1] - tot[2] / tot[3]
    rng = np.random.default_rng(SEED)
    pick = rng.integers(0, len(cl), size=(B, len(cl)))
    Sm = M[pick].sum(1)
    ok = (Sm[:, 1] > 0) & (Sm[:, 3] > 0)
    d = Sm[ok, 0] / Sm[ok, 1] - Sm[ok, 2] / Sm[ok, 3]
    out = {"point": point, "ngcc": f"{int(tot[0])}/{int(tot[1])}", "earlier": f"{int(tot[2])}/{int(tot[3])}",
           "clusters": len(cl), "dropped_share": float(1 - ok.mean()),
           "p_two_sided": float(2 * min((d <= 0).mean(), (d >= 0).mean()))}
    for lv in levels:
        out[f"ci{int(lv * 100)}"] = [float(np.percentile(d, 50 * (1 - lv))), float(np.percentile(d, 100 - 50 * (1 - lv)))]
    return out


def risk_ratio(C, col, ref, seed=SEED):
    """78-day risk ratio NGCC / ref for the indicator `col`, Katz and attacker-cluster 95% intervals."""
    d = C[C["competition"].isin(["NGCC", ref])].copy()
    d[col] = d[col].fillna(False).astype(bool)
    n1, n2 = (d["competition"] == "NGCC").sum(), (d["competition"] == ref).sum()
    e1, e2 = d.loc[d["competition"] == "NGCC", col].sum(), d.loc[d["competition"] == ref, col].sum()
    res = {"ngcc": f"{int(e1)}/{int(n1)}", "ref": f"{int(e2)}/{int(n2)}"}
    if e1 == 0 or e2 == 0:
        res.update({"rr": None, "katz": None, "cluster": None})
        return res
    rr = (e1 / n1) / (e2 / n2)
    se = np.sqrt(1 / e1 - 1 / n1 + 1 / e2 - 1 / n2)
    cl = sorted(d["cluster"].unique())
    pos = {c: i for i, c in enumerate(cl)}
    M = np.zeros((len(cl), 4))
    for sid, r in d.iterrows():
        i = pos[r["cluster"]]
        o = 0 if r["competition"] == "NGCC" else 2
        M[i, o] += r[col]
        M[i, o + 1] += 1
    rng = np.random.default_rng(seed)
    Sm = M[rng.integers(0, len(cl), size=(B, len(cl)))].sum(1)
    ok = (Sm[:, 0] > 0) & (Sm[:, 2] > 0) & (Sm[:, 1] > 0) & (Sm[:, 3] > 0)
    b = (Sm[ok, 0] / Sm[ok, 1]) / (Sm[ok, 2] / Sm[ok, 3])
    res.update({"rr": float(rr), "katz": [float(rr * np.exp(-1.96 * se)), float(rr * np.exp(1.96 * se))],
                "cluster": [float(np.percentile(b, 2.5)), float(np.percentile(b, 97.5))], "dropped_share": float(1 - ok.mean())})
    return res


def fmt(x, nd=2):
    return "n/a" if x is None else (f"[{x[0]:.{nd}f}, {x[1]:.{nd}f}]" if isinstance(x, list) else f"{x:.{nd}f}")


def main():
    S, A, T = load()
    res = {"window_days": W, "replicates": B, "seed": SEED}
    C, a, missing = candidate_table(S, A, T)
    md = ["# Level of the AI-era excess (pre-registration 01)", "",
          f"Candidates: {len(C)} (NGCC {int((C.era == 'NGCC').sum())}, earlier {int((C.era == 'earlier').sum())}); with a first "
          f"severe event within {W} days: {int(C.event.sum())}. Severe rows in the window without a technique code: {len(missing)}.", ""]
    res["missing_technique_rows"] = len(missing)

    md += ["## Primary: design-level share of first severe events within 78 days, NGCC minus earlier processes", "",
           "| coding | NGCC design / events | earlier design / events | difference | 95% interval | 99% interval | bootstrap p | dropped |",
           "|---|---|---|---:|---|---|---:|---:|"]
    res["primary"] = {}
    for coding in ("C1", "S"):
        r = boot_share_difference(C, coding)
        res["primary"][coding] = r
        md.append(f"| {coding} | {r['ngcc']} | {r['earlier']} | {r['point']:+.3f} | {fmt(r['ci95'], 3)} | {fmt(r['ci99'], 3)} | "
                  f"{r['p_two_sided']:.4f} | {r['dropped_share']:.3f} |")
    lo = [res["primary"][c]["ci99"][0] for c in ("C1", "S")]
    hi = [res["primary"][c]["ci99"][1] for c in ("C1", "S")]
    verdict = "YES" if min(lo) > 0 else "REVERSE" if max(hi) < 0 else "INCONCLUSIVE"
    res["primary"]["verdict"] = verdict
    md += ["", f"**Pre-registered verdict: {verdict}** (yes needs the 99% interval above 0 under both codings).", ""]

    md += ["By process (first events within 78 days, design / all):", "",
           "| process | C1 | S |", "|---|---|---|"]
    for comp in ["NIST-PQC", "KpqC", "NIST-ADDSIG", "NGCC"]:
        d = C[(C.competition == comp) & C.event]
        md.append(f"| {comp} | {(d.first_C1 == 'design').sum()}/{len(d)} | {(d.first_S == 'design').sum()}/{len(d)} |")
    md.append("")

    # secondary 1, 2, 4: risk ratios by level
    md += ["## Secondary 1, 2, 4: 78-day risk of any severe row of a given level, NGCC against a reference process", "",
           "| definition | coding | level | reference | NGCC | reference | risk ratio | Katz 95% | attacker-cluster 95% |",
           "|---|---|---|---|---|---|---:|---|---|"]
    res["risk_ratios"] = []
    tables = {"all": C}
    for definition in ("strong", "practical"):
        tables[definition] = candidate_table(S, A, T, definition)[0]
    for definition, Cd in tables.items():
        for coding in ("C1", "S", "C2"):
            if definition != "all" and coding == "C2":
                continue
            for level, col in (("assumption", f"anyA_{coding}"), ("design", f"anyD_{coding}")):
                for ref in ("NIST-PQC", "NIST-ADDSIG"):
                    r = risk_ratio(Cd, col, ref)
                    res["risk_ratios"].append({"definition": definition, "coding": coding, "level": level, "ref": ref, **r})
                    md.append(f"| {definition} | {coding} | {level} | {ref} | {r['ngcc']} | {r['ref']} | {fmt(r['rr'])} | "
                              f"{fmt(r['katz'])} | {fmt(r['cluster'])} |")
    md.append("")

    # secondary 3: without the key-exchange protocol candidates
    Cx = C[~C.index.isin(KEX)]
    md += ["## Secondary 3: without the nine NGCC key-exchange protocol candidates", "",
           "| coding | NGCC design / events | earlier design / events | difference | 95% interval | 99% interval |", "|---|---|---|---:|---|---|"]
    res["no_kex"] = {}
    for coding in ("C1", "S"):
        r = boot_share_difference(Cx, coding)
        res["no_kex"][coding] = r
        md.append(f"| {coding} | {r['ngcc']} | {r['earlier']} | {r['point']:+.3f} | {fmt(r['ci95'], 3)} | {fmt(r['ci99'], 3)} |")
    md += ["", "| coding | level | reference | NGCC | reference | risk ratio | Katz 95% | attacker-cluster 95% |", "|---|---|---|---|---|---:|---|---|"]
    for coding in ("C1", "S"):
        for level, col in (("assumption", f"anyA_{coding}"), ("design", f"anyD_{coding}")):
            r = risk_ratio(Cx, col, "NIST-PQC")
            res["no_kex"][f"{coding}_{level}"] = r
            md.append(f"| {coding} | {level} | NIST-PQC | {r['ngcc']} | {r['ref']} | {fmt(r['rr'])} | {fmt(r['katz'])} | {fmt(r['cluster'])} |")
    md.append("")

    # secondary 5: AI credit by level within NGCC (severe rows in the window)
    n = a[a["scheme_id"].map(S["competition"]) == "NGCC"].copy()
    md += ["## Secondary 5: NGCC severe rows within 78 days, AI-credited share by level", "", "| coding | level | rows | AI-credited |", "|---|---|---:|---:|"]
    res["ai_share"] = {}
    for coding in ("C1", "S"):
        lev = np.where(n["technique"].isin(CODINGS[coding]), "assumption", "design")
        for level in ("assumption", "design"):
            k = n[lev == level]
            res["ai_share"][f"{coding}_{level}"] = [int(len(k)), int(k["ai"].sum())]
            md.append(f"| {coding} | {level} | {len(k)} | {int(k['ai'].sum())} ({k['ai'].mean():.2f}) |")
    md.append("")

    # secondary 6: technique of the first event, by era
    md += ["## Secondary 6: technique codes of first severe events within 78 days", ""]
    E = C[C.event].copy()
    E["tech"] = E["first_techniques"].str.split(";")
    X = E.explode("tech")
    tab = pd.crosstab(X["tech"], X["era"])
    tab["level_C1"] = ["assumption" if t in CODINGS["C1"] else "design" for t in tab.index]
    tab["level_S"] = ["assumption" if t in CODINGS["S"] else "design" for t in tab.index]
    md += [tab.sort_values(["level_S", "NGCC"], ascending=[True, False], kind="stable").to_markdown(), "",
           "(A first event with rows of two techniques on the same date appears under both.)", ""]
    res["techniques"] = {t: {c: int(tab.loc[t, c]) for c in ("NGCC", "earlier") if c in tab.columns} for t in tab.index}

    with open(os.path.join(OUT, "level_of_excess.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    with open(os.path.join(OUT, "level_of_excess.json"), "w") as f:
        json.dump(res, f, indent=1)
    C.reset_index().to_csv(os.path.join(OUT, "level_of_excess_candidates.csv"), index=False)
    print("\n".join(md))


if __name__ == "__main__":
    main()
