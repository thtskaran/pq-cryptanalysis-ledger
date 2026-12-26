#!/usr/bin/env python3
"""Revised common-mode analysis (2026-12-07, after review). Supersedes the rho estimates of diversity.py, which are kept
for provenance.

Changes relative to diversity.py:
  * retracted claims are removed first (same rule as survival.py), so e.g. the retracted Round2 and LAC claims and the
    retracted HAWK claim no longer count;
  * every coding choice is reported side by side instead of one "primary" run:
      C1  assumption/design split as in diversity.py (re-estimation design-level, decryption failures assumption-level)
      C2  C1 with decryption-failure / reaction attacks moved to design level (a decryption-failure rate set too high
          is an undersized parameter, the codebook's own definition of design-level)
      C3  C2 with Giophantus (an indeterminate-equation scheme filed as multivariate) moved to "other"
  * scheme-level counting (each scheme counts once per technique);
  * a technique links A to B only if it broke at least MIN_B (=2) distinct schemes in B at assumption level;
  * two estimands:
      rho_any(A->B)    share of A's assumption-level breaks whose technique also broke >= MIN_B schemes in B (any time);
      rho_win(A->B)    same, but the B break must fall within +/-365 days of the A break (a co-failure, closer to the
                       Monte Carlo's "both legs fail together");
  * a joint scheme-cluster bootstrap: schemes are resampled across ALL families at once, so the uncertainty about B's
    technique set is included.
Output: analysis/out/diversity_robust.md and diversity_robust.json
"""
import os, sys, json
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import survival as sv  # noqa: E402

ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "analysis", "out")
LED = os.path.join(ROOT, "data", "ledger")
MIN_B = 2
WIN = 365
B = 2000
BASE_ASSUMPTION = {"lattice-reduction", "dual-attack", "meet-in-the-middle", "subfield-subring-structure", "quantum-algorithm",
                   "algebraic-groebner-xl", "minrank", "rank-decoding", "isd-decoding", "uov-oil-space", "equivalence-problem-solver",
                   "torsion-point-isogeny", "decryption-failure-reaction", "statistical-distinguisher", "weak-key-class",
                   "symmetric-primitive-structure", "braid-conjugacy-cloaking"}
PAIRS = [("lattice", "code"), ("lattice", "multivariate"), ("lattice", "hash"), ("lattice", "isogeny"), ("lattice", "symmetric"),
         ("code", "multivariate")]


def load():
    T = pd.read_csv(os.path.join(LED, "attack_techniques.csv"), dtype=str, keep_default_na=False)
    A = pd.read_csv(os.path.join(LED, "attacks.csv"), dtype=str, keep_default_na=False)
    S = pd.read_csv(os.path.join(LED, "schemes.csv"), dtype=str, keep_default_na=False)[["scheme_id", "name", "family", "type"]]
    kept = sv.drop_refuted(A)
    T["row_index"] = T["row_index"].astype(int)
    n0 = len(T)
    T = T[T["row_index"].isin(kept.index)]
    retracted = n0 - len(T)
    T = T[~T["note"].str.startswith(("DUP-OF", "DERIV"))]
    T = T.merge(S, on="scheme_id", how="left")
    T = T[T["type"].isin(["KEM", "SIG"])].copy()
    T["date"] = pd.to_datetime(T["event_date"], errors="coerce")
    return T, retracted


def coded(T, coding):
    T = T.copy()
    assum = set(BASE_ASSUMPTION)
    if coding in ("C2", "C3"):
        assum -= {"decryption-failure-reaction"}
    if coding == "C3":
        T.loc[T["name"].str.contains("Giophantus", case=False, na=False), "family"] = "other"
    T = T[T["technique"].isin(assum)]
    # scheme-level: one row per (scheme, technique), earliest date
    return T.sort_values("date", kind="stable").groupby(["scheme_id", "technique"], as_index=False).first()


def prep(U):
    """Arrays for fast evaluation: scheme index, family, technique code, day number."""
    sch = {s: i for i, s in enumerate(U["scheme_id"].unique())}
    tech = {t: i for i, t in enumerate(U["technique"].unique())}
    return dict(s=U["scheme_id"].map(sch).values, f=U["family"].values, t=U["technique"].map(tech).values,
                d=(U["date"] - pd.Timestamp("2017-01-01")).dt.days.values, n_s=len(sch), n_t=len(tech))


def rho_arr(X, w, a, b):
    """w: multiplicity of each scheme in this (bootstrap) sample. Returns rho_any, rho_win, n_A (weighted)."""
    ma, mb = (X["f"] == a), (X["f"] == b)
    wa = w[X["s"][ma]]; wb = w[X["s"][mb]]
    if wa.sum() == 0:
        return np.nan, np.nan, 0
    cnt = np.bincount(X["t"][mb], weights=(wb > 0).astype(float), minlength=X["n_t"])  # distinct B schemes per technique
    link = cnt >= MIN_B
    ta, da = X["t"][ma], X["d"][ma]
    hit = link[ta]
    tb, db = X["t"][mb], X["d"][mb]
    win = np.zeros(len(ta), bool)
    for i in np.where(hit)[0]:
        sel = (tb == ta[i]) & (wb > 0) & (np.abs(db - da[i]) <= WIN)
        win[i] = sel.any()
    return np.average(hit, weights=wa), np.average(win, weights=wa), int(wa.sum())


def rho(U, a, b):
    X = prep(U)
    return rho_arr(X, np.ones(X["n_s"]), a, b)


def boot(U, a, b, rng):
    X = prep(U)
    out = []
    for _ in range(B):
        w = np.bincount(rng.integers(0, X["n_s"], X["n_s"]), minlength=X["n_s"]).astype(float)
        r1, r2, n = rho_arr(X, w, a, b)
        if n:
            out.append((r1, r2))
    return np.array(out)


def main():
    T, retracted = load()
    rng = np.random.default_rng(2026)
    md = [f"# Revised common-mode analysis (after review)\n",
          f"Severe technique rows after removing {retracted} retracted claims and duplicate/derivative rows: {len(T)} on "
          f"{T['scheme_id'].nunique()} KEM/SIG schemes. Link threshold: technique broke >= {MIN_B} distinct schemes in B at "
          f"assumption level. Window for co-failure: +/-{WIN} days. Joint scheme-cluster bootstrap, {B} replicates.\n"]
    res = {}
    for coding, desc in [("C1", "decryption failures assumption-level (as in diversity.py)"),
                         ("C2", "decryption failures design-level"),
                         ("C3", "C2 + Giophantus moved to 'other'")]:
        U = coded(T, coding)
        md.append(f"## {coding}: {desc}\n")
        md.append("Assumption-level scheme-technique pairs by family: " + str(U["family"].value_counts().to_dict()) + "\n")
        md.append("| pairing | n_A | rho_any(A->B) [95% CI] | rho_win(A->B) [95% CI] | n_B | rho_any(B->A) [95% CI] | rho_win(B->A) [95% CI] | linking techniques |")
        md.append("|---|---:|---|---|---:|---|---|---|")
        for a, b in PAIRS:
            ra, wa, na = rho(U, a, b); rb, wb, nb = rho(U, b, a)
            ba, bb = boot(U, a, b, rng), boot(U, b, a, rng)
            ci = lambda arr, j: f"[{np.nanpercentile(arr[:, j], 2.5):.2f}, {np.nanpercentile(arr[:, j], 97.5):.2f}]" if len(arr) else "n/a"
            cnt_b = U[U["family"] == b].groupby("technique")["scheme_id"].nunique()
            cnt_a = U[U["family"] == a].groupby("technique")["scheme_id"].nunique()
            links = sorted(set(U[U["family"] == a]["technique"]) & set(cnt_b[cnt_b >= MIN_B].index) |
                           set(U[U["family"] == b]["technique"]) & set(cnt_a[cnt_a >= MIN_B].index))
            md.append(f"| {a}+{b} | {na} | {ra:.2f} {ci(ba, 0)} | {wa:.2f} {ci(ba, 1)} | {nb} | {rb:.2f} {ci(bb, 0)} | {wb:.2f} {ci(bb, 1)} | {', '.join(links) or 'none'} |")
            res[f"{coding}|{a}+{b}"] = {"n_A": na, "n_B": nb, "rho_any_AB": round(ra, 3), "rho_win_AB": round(wa, 3),
                                        "rho_any_BA": round(rb, 3) if nb else None, "rho_win_BA": round(wb, 3) if nb else None,
                                        "ci_any_AB": [round(float(np.nanpercentile(ba[:, 0], q)), 3) for q in (2.5, 97.5)] if len(ba) else None,
                                        "ci_any_BA": [round(float(np.nanpercentile(bb[:, 0], q)), 3) for q in (2.5, 97.5)] if len(bb) else None,
                                        "links": links}
        md.append("")
    # which lattice-side rows carry the lattice->multivariate link under C2
    U = coded(T, "C2")
    cnt = U[U["family"] == "multivariate"].groupby("technique")["scheme_id"].nunique()
    lk = U[(U["family"] == "lattice") & U["technique"].isin(cnt[cnt >= MIN_B].index)][["scheme_id", "technique", "event_date"]]
    md.append("Lattice-side scheme-technique pairs that link to multivariate under C2:\n" + lk.to_markdown(index=False) + "\n")
    lk2 = U[(U["family"] == "multivariate") & U["technique"].isin(lk["technique"])][["scheme_id", "name", "technique", "event_date"]]
    md.append("Multivariate-side schemes carrying those techniques:\n" + lk2.to_markdown(index=False) + "\n")
    open(os.path.join(OUT, "diversity_robust.md"), "w").write("\n".join(md))
    json.dump(res, open(os.path.join(OUT, "diversity_robust.json"), "w"), indent=1)
    print("\n".join(md))


if __name__ == "__main__":
    main()
