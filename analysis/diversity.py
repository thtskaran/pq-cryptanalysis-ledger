#!/usr/bin/env python3
"""Do breaks cluster by technique and attacker across families? (the common-mode question behind hybrids)

Inputs: data/ledger/attack_techniques.csv (technique, technique_family_agnostic, attacker_group per severe row),
        data/ledger/attacks.csv, schemes.csv, analysis/out/survival_table_all.csv.
Outputs analysis/out/diversity.md with:
  1. technique x family matrix (schemes hit), share of severe events from family-agnostic techniques;
  2. pairwise family "co-failure": for each pair of families, the share of severe-event techniques they share, and an
     empirical common-mode probability rho_hat(A,B) = P(a technique that broke a scheme in B also broke a scheme in A);
  3. attacker clustering: events per attacker group; the effective number of independent attackers; a cluster-robust
     recomputation of the 78-day cohort rate-ratio CIs (resampling attacker groups instead of schemes);
  4. technique temporal diffusion: for techniques that hit >= 2 families, the lag between first use in one family and first
     use in another (how fast a new attack idea crosses family boundaries);
  5. an estimate of rho for the Monte Carlo per candidate hybrid pairing (lattice+code, lattice+multivariate, lattice+hash,
     lattice+isogeny, code+multivariate) with a bootstrap CI.
"""
import os, itertools
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "analysis", "out")
LED = os.path.join(ROOT, "data", "ledger")
rng = np.random.default_rng(11)


def main():
    T = pd.read_csv(os.path.join(LED, "attack_techniques.csv"), dtype=str, keep_default_na=False)
    A = pd.read_csv(os.path.join(LED, "attacks.csv"), dtype=str, keep_default_na=False)
    S = pd.read_csv(os.path.join(LED, "schemes.csv"), dtype=str, keep_default_na=False)[["scheme_id", "family", "structure", "type", "competition"]]
    T["row_index"] = T["row_index"].astype(int)
    T = T.merge(S, on="scheme_id", how="left", suffixes=("", "_s"))
    T = T[T["type"].isin(["KEM", "SIG"])]
    T = T[~T["note"].str.startswith(("DUP-OF", "DERIV"))]   # independent discoveries only
    T["date"] = pd.to_datetime(T["event_date"], errors="coerce")
    import sys
    if "--nist-era" in sys.argv:   # exclude the NGCC campaign rows (attacker clustering tied to one review process)
        T = T[T["competition"] != "NGCC"]
    # Assumption-level techniques attack the underlying hard problem or algebraic structure; design-level techniques exploit a
    # scheme-specific mistake (proof gap, missing check, undersized parameter, leaky signing) and are idiosyncratic by nature.
    ASSUMPTION = {"lattice-reduction", "dual-attack", "meet-in-the-middle", "subfield-subring-structure", "quantum-algorithm",
                  "algebraic-groebner-xl", "minrank", "rank-decoding", "isd-decoding", "uov-oil-space", "equivalence-problem-solver",
                  "torsion-point-isogeny", "decryption-failure-reaction", "statistical-distinguisher", "weak-key-class",
                  "parameter-estimate-refinement", "symmetric-primitive-structure", "braid-conjugacy-cloaking"}
    if "--no-refinement" in sys.argv:   # sensitivity: re-estimation without a new algorithm is not a shared *technique*
        ASSUMPTION = ASSUMPTION - {"parameter-estimate-refinement"}
    T["level"] = np.where(T["technique"].isin(ASSUMPTION), "assumption", "design")
    md = [f"# Diversity / common-mode analysis (severe events: {len(T)}, schemes: {T['scheme_id'].nunique()})\n",
          "Events by level: " + T["level"].value_counts().to_dict().__str__() + "; by family x level:\n" +
          pd.crosstab(T["family"], T["level"]).to_markdown() + "\n"]

    # 1. technique x family
    tf = T.groupby(["technique", "family"])["scheme_id"].nunique().unstack(fill_value=0)
    tf["families_hit"] = (tf > 0).sum(axis=1)
    md.append("## 1. Technique x family (distinct schemes hit)\n" + tf.sort_values("families_hit", ascending=False).to_markdown() + "\n")
    agn = T.groupby("family")["technique_family_agnostic"].apply(lambda s: (s.str.lower() == "yes").mean()).round(2)
    md.append("Share of severe events whose technique is family-agnostic, by family:\n" + agn.to_markdown() + "\n")
    cross = tf[tf["families_hit"] >= 2].index.tolist()
    md.append(f"Techniques that broke schemes in >= 2 families: {len(cross)} of {len(tf)}: {', '.join(cross)}\n")

    # 2. pairwise family co-failure
    fam_tech = T.groupby("family")["technique"].apply(set)
    fam_n = T.groupby("family")["scheme_id"].nunique()
    rows = []
    for a, b in itertools.combinations(sorted(fam_tech.index), 2):
        shared = fam_tech[a] & fam_tech[b]
        # rho_hat(A|B): share of B's severe events whose technique also broke something in A
        tb = T[T["family"] == b]; ta = T[T["family"] == a]
        rho_ab = (tb["technique"].isin(fam_tech[a])).mean() if len(tb) else np.nan
        rho_ba = (ta["technique"].isin(fam_tech[b])).mean() if len(ta) else np.nan
        rows.append([a, b, int(fam_n[a]), int(fam_n[b]), len(shared), ", ".join(sorted(shared))[:60], round(rho_ab, 2), round(rho_ba, 2)])
    P = pd.DataFrame(rows, columns=["family A", "family B", "schemes broken A", "schemes broken B", "shared techniques", "which", "P(B's technique also hit A)", "P(A's technique also hit B)"])
    md.append("## 2. Pairwise family co-failure via shared techniques\n" + P.to_markdown(index=False) + "\n")

    # 3. attacker clustering
    ag = T.groupby("attacker_group")["scheme_id"].nunique().sort_values(ascending=False)
    n_eff = (ag.sum() ** 2) / (ag ** 2).sum()
    md.append(f"## 3. Attacker clustering\nDistinct attacker groups: {len(ag)}; schemes broken: {ag.sum()} scheme-attacker pairs; "
              f"effective number of independent attackers (1/sum p_i^2) = {n_eff:.1f}. Top groups:\n" + ag.head(12).to_markdown() + "\n")
    # cluster-robust 78-day cohort rates: resample attacker groups (and unattacked schemes) rather than schemes
    SV = pd.read_csv(os.path.join(OUT, "survival_table_all.csv"))
    SV = SV[SV["type"].isin(["KEM", "SIG"])]
    first = T.sort_values("date", kind="stable").groupby("scheme_id").first()[["attacker_group"]]
    SV = SV.merge(first, left_on="scheme_id", right_index=True, how="left")
    SV["cluster"] = np.where(SV["event"] & (SV["T_days"] <= 78), SV["attacker_group"].fillna("unk"), "scheme:" + SV["scheme_id"])
    def rates(d):
        out = {}
        for comp, g in d.groupby("competition"):
            ev = ((g["event"]) & (g["T_days"] <= 78)).sum(); exp = np.minimum(g["T_days"], 78).sum() / 365.25
            out[comp] = ev / exp if exp else np.nan
        return out
    base = rates(SV)
    clusters = SV["cluster"].unique()
    boots = {k: [] for k in ["NGCC/NIST-PQC", "NGCC/NIST-ADDSIG"]}
    for _ in range(500):
        pick = rng.choice(clusters, len(clusters), replace=True)
        d = pd.concat([SV[SV["cluster"] == c] for c in pick])
        r = rates(d)
        if r.get("NIST-PQC") and r.get("NGCC"):
            boots["NGCC/NIST-PQC"].append(r["NGCC"] / r["NIST-PQC"])
        if r.get("NIST-ADDSIG") and r.get("NGCC"):
            boots["NGCC/NIST-ADDSIG"].append(r["NGCC"] / r["NIST-ADDSIG"])
    md.append("Cluster-robust (attacker-group bootstrap) 78-day rate ratios:\n")
    for k, v in boots.items():
        a, b = k.split("/")
        md.append(f"- {k}: point {base[a]/base[b]:.2f}, 95% CI [{np.percentile(v, 2.5):.2f}, {np.percentile(v, 97.5):.2f}] (scheme-level CI in rate_ratios_78d.md)")
    md.append("")

    # 4. technique diffusion across families
    rows = []
    for tech in cross:
        d = T[T["technique"] == tech].sort_values("date", kind="stable")
        firsts = d.groupby("family")["date"].min().sort_values()
        lags = (firsts - firsts.iloc[0]).dt.days.tolist()
        rows.append([tech, ", ".join(f"{f} ({l} d)" for f, l in zip(firsts.index, lags))])
    md.append("## 4. Technique diffusion: first use per family (days after first appearance in the ledger)\n" +
              pd.DataFrame(rows, columns=["technique", "families in order of first hit (lag)"]).to_markdown(index=False) + "\n")

    # 5. rho per hybrid pairing: P(the technique that breaks the first leg also applies to the second) estimated as the
    # share of first-leg severe events whose technique has broken at least one scheme in the second family, with
    # bootstrap over events.
    TA = T[T["level"] == "assumption"]
    fam_tech_a = TA.groupby("family")["technique"].apply(set)
    def rho(a, b, n=500, level="assumption"):
        src = TA if level == "assumption" else T
        ft = fam_tech_a if level == "assumption" else fam_tech
        ta = src[src["family"] == a]
        if len(ta) == 0:
            return np.nan, (np.nan, np.nan)
        hits = ta["technique"].isin(ft.get(b, set())).values.astype(float)
        bs = [rng.choice(hits, len(hits)).mean() for _ in range(n)]
        return hits.mean(), (np.percentile(bs, 2.5), np.percentile(bs, 97.5))
    rows = []
    pairs = [("lattice", "code"), ("lattice", "multivariate"), ("lattice", "hash"), ("lattice", "isogeny"), ("lattice", "symmetric"), ("code", "multivariate"), ("code", "hash"), ("code", "symmetric")]
    for a, b in pairs:
        r1, c1 = rho(a, b); r2, c2 = rho(b, a); q1, _ = rho(a, b, level="all"); q2, _ = rho(b, a, level="all")
        na = int((TA["family"] == a).sum()); nb = int((TA["family"] == b).sum())
        rows.append([f"{a}+{b}", na, nb, f"{r1:.2f} [{c1[0]:.2f}, {c1[1]:.2f}]", f"{r2:.2f} [{c2[0]:.2f}, {c2[1]:.2f}]", f"{q1:.2f} / {q2:.2f}"])
    md.append("## 5. Empirical common-mode parameter for hybrid pairings\n"
              "rho(A->B) = share of A's ASSUMPTION-LEVEL severe events whose technique has also broken a scheme in B at the assumption "
              "level (bootstrap 95% CI over events). Design-level events (proof gaps, missing checks, undersized parameters, leaky "
              "signing) are scheme-specific and excluded; the last column repeats the statistic over all events for comparison. "
              "Use the larger direction as a conservative rho in the Monte Carlo.\n" +
              pd.DataFrame(rows, columns=["pairing", "n_A (assumption-level events)", "n_B", "rho(A->B)", "rho(B->A)", "all-events rho A->B / B->A"]).to_markdown(index=False) + "\n")
    # sensitivity: drop the single FuLeeca row (leaked-sublattice BKZ on a code-based signature) that carries the
    # lattice-reduction link into the code family
    TA2 = TA[TA["scheme_id"] != "addsig-fuleeca"]; ft2 = TA2.groupby("family")["technique"].apply(set)
    for a, b in [("lattice", "code"), ("code", "lattice")]:
        ta = TA2[TA2["family"] == a]; hits = ta["technique"].isin(ft2.get(b, set())).values.astype(float)
        bs = [rng.choice(hits, len(hits)).mean() for _ in range(500)]
        md.append(f"- sensitivity, FuLeeca excluded: rho({a}->{b}) = {hits.mean():.2f} [{np.percentile(bs, 2.5):.2f}, {np.percentile(bs, 97.5):.2f}] (n={len(ta)})")
    # which assumption-level techniques are shared between lattice and each other family
    for b in ["code", "multivariate", "hash", "symmetric"]:
        sh = sorted(fam_tech_a.get("lattice", set()) & fam_tech_a.get(b, set()))
        md.append(f"- lattice & {b} shared assumption-level techniques: {', '.join(sh) if sh else 'none'}")
    md.append("")
    import sys
    fn = ("diversity_nist_era" if "--nist-era" in sys.argv else "diversity") + ("_norefine" if "--no-refinement" in sys.argv else "") + ".md"
    open(os.path.join(OUT, fn), "w").write("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
