#!/usr/bin/env python3
"""Survival analysis of post-quantum candidate schemes.

Unit: a scheme entering a public competition. Time origin: the date the candidate specifications became public
(PUBLIC_DATE per competition); events dated earlier are kept at T = 0.5 day.
Event: first SEVERE cryptanalytic event (break-practical, break-theoretical, category-drop).
Censoring: a scheme is censored at its elimination/withdrawal date for NON-security reasons
(scrutiny largely stops), or at today's date if still standing.

Outputs (analysis/out/):
  km_family.png, km_structure.png      Kaplan-Meier curves
  survival_tables.md                   KM estimates at 0.5/1/2/5 years, log-rank tests, Cox fits
  (in survival_tables*.md)             same-window cohort comparison (first 78 days = NGCC follow-up), early-life
                                       windows where follow-up allows, Cox (NIST-PQC / structured-lattice baselines),
                                       Cox stratified by cohort, PH check, conditional survival, sensitivity variants
"""
import os, sys, json, warnings
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from lifelines import KaplanMeierFitter, CoxPHFitter, NelsonAalenFitter
from lifelines.statistics import logrank_test, multivariate_logrank_test
from lifelines.utils import restricted_mean_survival_time

warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "analysis", "out")
os.makedirs(OUT, exist_ok=True)
TODAY = pd.Timestamp("2026-12-07")


# Date the candidate specifications became PUBLIC (start of the scrutiny clock), per competition.
PUBLIC_DATE = {"NIST-PQC": "2017-12-21", "NIST-ADDSIG": "2023-07-17", "KpqC": "2022-12-01", "NGCC": "2026-09-20"}
SEVERE = {"break-practical", "break-theoretical", "category-drop"}


def drop_refuted(A):
    """Remove severe rows that a later claim-refuted row of the same scheme RETRACTS. A refutation row counts as a
    retraction only if its notes use retraction language (retract / withdrawn / in error / does not hold / refutation
    of / not apply) AND it references the original by source id, finding id ('[kem-02-5]'), event date, or shares
    the original's source id (an author's own update). Partial refutations that leave the attack standing (e.g.
    'estimates were too optimistic') do not remove the original."""
    import re
    retract_re = re.compile(r"(retract|withdraw|in error|does not hold|refutation of|not apply|cannot be viewed|omits|retired)", re.I)
    keep = np.ones(len(A), dtype=bool)
    refs = A[A["event_class"] == "claim-refuted"]
    for idx, r in A.iterrows():
        if r["event_class"] not in SEVERE:
            continue
        rr = refs[refs["scheme_id"] == r["scheme_id"]]
        if rr.empty:
            continue
        src = re.sub(r"^(eprint|arxiv):", "", str(r["source"])).strip()
        fid = re.search(r"\[[a-z]+-\d+-\d+\]", str(r["notes"]))
        for _, x in rr.iterrows():
            n = str(x["notes"])
            if not retract_re.search(n):
                continue
            # A tracker record that was withdrawn carries its own finding id ('[kem-06-11] ...'): it retracts that
            # finding only, never another finding of the same scheme that happens to share the tracker as source
            # (fixed in v2.2: with later tracker rows merged, an unrelated withdrawn note removed a severe row).
            xfid = re.match(r"\[[a-z]+-\d+-\d+\]", n)
            if xfid and not (fid and fid.group(0) == xfid.group(0)):
                continue
            xsrc = re.sub(r"^(eprint|arxiv):", "", str(x["source"])).strip()
            same_src = (len(src) > 5 and src == xsrc and pd.to_datetime(x["event_date"]) > pd.to_datetime(r["event_date"]))
            if (len(src) > 5 and src in n) or (r["event_date"] in n) or (fid and fid.group(0) in n) or same_src:
                keep[A.index.get_loc(idx)] = False
                break
    return A[keep]


def first_severe(A, strict=False, include_variant=False, human_only=False, strong=False, harmonised=False, practical=False):
    """First severe event per scheme. strict: additionally require a human-confirmed / human-found event
    (drops AI-claimed-only NGCC findings). strong: Bernstein-like criterion — practical breaks, or theoretical
    breaks/category drops whose post-attack cost is numerically below 2^128 (category-drops with unknown
    magnitude do not count). Theoretical breaks of UNKNOWN cost are not counted either (fixed 2026-12-07 after review: the
    earlier code counted them, contrary to the stated definition). harmonised: drops severe rows whose known post-attack
    cost is at or above 2^256 (NGCC claims above NIST category 5 capped at 256 bits; no NIST-era scheme could register
    such an event)."""
    A = drop_refuted(A)
    a = A[A["event_class"].isin(SEVERE)]
    if strong:
        bits = pd.to_numeric(a["sec_after_bits"], errors="coerce")
        a = a[(a["event_class"] == "break-practical") | ((a["event_class"] == "break-theoretical") & (bits < 128))
              | ((a["event_class"] == "category-drop") & (bits < 128))]
    if practical:   # demonstrated breaks only: a definition every slice's instrument can register
        a = a[a["event_class"] == "break-practical"]
    if harmonised:
        b2 = pd.to_numeric(a["sec_after_bits"], errors="coerce")
        cap = (a["event_class"] == "category-drop") & a["notes"].str.contains(
            r"256[- ]bit|at most 256|at 256 bits|to about 2256|2\^256|caps? .{0,40}256", case=False, regex=True, na=False)
        a = a[~((b2 >= 256) | cap)]
    if not include_variant:
        a = a[a["scope"] != "variant"]
    if strict:
        conf = a["notes"].str.contains("human-confirmed", case=False, na=False) | (a["discoverer"] == "human")
        a = a[conf]
    if human_only:  # counterfactual: drop every AI-found event (lower bound on the "no-AI" hazard)
        a = a[a["discoverer"] == "human"]
    return pd.to_datetime(a.groupby("scheme_id")["event_date"].min(), errors="coerce")


def build_table(S, A=None, strict=False, include_variant=False, origin="public", human_only=False, strong=False, harmonised=False, practical=False):
    S = S.copy()
    S["t0"] = pd.to_datetime(S["submission_date"], errors="coerce")
    if origin == "public":
        pub = pd.to_datetime(S["competition"].map(PUBLIC_DATE))
        # merged/late entrants keep their own (later) submission date
        S["t0"] = np.where(S["t0"] < pub, pub, S["t0"])
        S["t0"] = pd.to_datetime(S["t0"])
    if A is not None:
        fs = first_severe(A, strict=strict, include_variant=include_variant, human_only=human_only, strong=strong, harmonised=harmonised, practical=practical)
        S["first_severe_dt"] = S["scheme_id"].map(fs)
    S["sev"] = pd.to_datetime(S["first_severe_dt"], errors="coerce")
    S["end"] = pd.to_datetime(S["status_date"], errors="coerce")
    # censor time: for schemes with a severe event -> event time; else min(status_date if eliminated/withdrawn/merged, today)
    stop_status = S["final_status"].isin(["eliminated", "withdrawn", "merged"])
    cens = S["end"].where(stop_status, TODAY).fillna(TODAY)
    S["event"] = S["sev"].notna() & (S["sev"] <= cens)
    S["T_days"] = np.where(S["event"], (S["sev"] - S["t0"]).dt.days, (cens - S["t0"]).dt.days).astype(float)
    S = S[S["t0"].notna()]
    # An event dated before the nominal public-release date means the spec was public earlier (e.g. posted on
    # ePrint). Such schemes are broken "at release": T = half a day, never dropped. Same-day breaks likewise.
    S.loc[S["T_days"] <= 0, "T_days"] = 0.5
    S["T_years"] = S["T_days"] / 365.25
    S["structured_lattice"] = (S["family"] == "lattice") & S["structure"].isin(["module", "ring", "ntru"])
    S["group"] = np.where(S["family"] == "lattice",
                          np.where(S["structured_lattice"], "lattice-structured", "lattice-unstructured"),
                          S["family"])
    return S


def km_plot(S, col, fname, title):
    fig, ax = plt.subplots(figsize=(8, 5))
    kmf = KaplanMeierFitter()
    for g, d in S.groupby(col):
        if len(d) < 4:
            continue
        kmf.fit(d["T_years"], d["event"], label=f"{g} (n={len(d)}, events={int(d['event'].sum())})")
        kmf.plot_survival_function(ax=ax, ci_show=len(d) >= 8)
    ax.set_xlabel("years since submission")
    ax.set_ylabel("P(no severe attack yet)")
    ax.set_title(title)
    ax.set_ylim(0, 1.02)
    ax.grid(alpha=.3)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, fname), dpi=150)
    plt.close(fig)


def km_table(S, col):
    rows = []
    for g, d in S.groupby(col):
        kmf = KaplanMeierFitter().fit(d["T_years"], d["event"])
        sf = kmf.survival_function_at_times([0.25, 0.5, 1, 2, 5, 8]).values
        rows.append([g, len(d), int(d["event"].sum())] + [f"{1-s:.2f}" for s in sf])
    return pd.DataFrame(rows, columns=[col, "n", "events", "P(break)@3mo", "@6mo", "@1y", "@2y", "@5y", "@8y"])


def early_hazard(S):
    """Events per scheme-year in the first 180 / 365 days, by competition cohort."""
    rows = []
    for comp, d in S.groupby("competition"):
        follow = int(d["T_days"].max())
        for win in (90, 180, 365):
            if win > follow + 1:
                rows.append([comp, win, len(d), None, None, None])
                continue
            exposure = np.minimum(d["T_days"], win).sum() / 365.25
            ev = ((d["event"]) & (d["T_days"] <= win)).sum()
            rows.append([comp, win, len(d), int(ev), round(exposure, 1), round(ev / exposure, 2) if exposure else np.nan])
    return pd.DataFrame(rows, columns=["competition", "window_days", "n", "events", "scheme_years", "hazard_per_scheme_year"])


def main():
    strict = "--strict" in sys.argv
    human_only = "--human-only" in sys.argv
    strong = "--strong" in sys.argv
    origin = "submission" if "--origin-submission" in sys.argv else "public"
    include_variant = "--include-variant" in sys.argv
    harmonised = "--harmonised" in sys.argv
    practical = "--practical" in sys.argv
    S0 = pd.read_csv(os.path.join(ROOT, "data", "ledger", "schemes.csv"), dtype=str, keep_default_na=False)
    A = pd.read_csv(os.path.join(ROOT, "data", "ledger", "attacks.csv"), dtype=str, keep_default_na=False)
    S_all = build_table(S0, A, strict=strict, human_only=human_only, strong=strong, origin=origin, include_variant=include_variant, harmonised=harmonised, practical=practical)
    variant = "practical" if practical else "strong" if strong else "humanonly" if human_only else "strict" if strict else "all"
    if origin == "submission":
        variant += "_originsub"
    if include_variant:
        variant += "_inclvariant"
    if harmonised:
        variant += "_harmonised"
    S_all.to_csv(os.path.join(OUT, f"survival_table_{variant}.csv"), index=False)
    if variant == "all":
        S_all.to_csv(os.path.join(OUT, "survival_table.csv"), index=False)
    # Main population: KEM and SIG candidates (NGCC's 35 hash functions have no counterpart in the other processes)
    S = S_all[S_all["type"].isin(["KEM", "SIG"])].copy()
    tag = ("STRONG breaks only (practical, or cost < 2^128)" if strong else
           "HUMAN-FOUND severe events only (AI-found events removed)" if human_only else
           "strict (human-confirmed severe events only)" if strict else "all severe events")
    md = [f"# Survival analysis: {tag}\n(n={len(S)} KEM/SIG candidates, events={int(S['event'].sum())}, "
          f"time origin = {'submission deadline' if origin == 'submission' else 'public release of specs'}, cutoff {TODAY.date()}; hash functions excluded: n={len(S_all)-len(S)})\n"]

    md.append("## Kaplan-Meier: cumulative probability of a severe event\n")
    for col in ["family", "group", "competition", "type"]:
        md.append(f"### by {col}\n" + km_table(S, col).to_markdown(index=False) + "\n")
        try:
            r = multivariate_logrank_test(S["T_years"], S[col], S["event"])
            md.append(f"log-rank p = {r.p_value:.4f}\n")
        except Exception as e:
            md.append(f"log-rank: {e}\n")
    km_plot(S, "group", "km_family.png", "Time to first severe cryptanalytic event, by family")
    km_plot(S, "competition", "km_competition.png", "Time to first severe event, by competition cohort")

    md.append("## Early-life hazard by competition cohort\n" + early_hazard(S).to_markdown(index=False) + "\n")

    md.append("## Cox proportional hazards\n")
    Xraw = S[["T_years", "event", "group", "type", "competition"]].copy()
    Xraw["competition"] = pd.Categorical(Xraw["competition"], categories=["NIST-PQC", "KpqC", "NIST-ADDSIG", "NGCC"])
    Xraw["group"] = pd.Categorical(Xraw["group"], categories=["lattice-structured"] + sorted(set(Xraw["group"]) - {"lattice-structured"}))
    X = pd.get_dummies(Xraw, columns=["group", "type", "competition"], drop_first=True).astype(float)
    try:
        cph = CoxPHFitter(penalizer=0.05).fit(X, "T_years", "event")
        md.append("```\n" + cph.summary[["coef", "exp(coef)", "exp(coef) lower 95%", "exp(coef) upper 95%", "p"]].round(3).to_string() + "\n```\n")
        try:
            from lifelines.statistics import proportional_hazard_test
            ph = proportional_hazard_test(cph, X, time_transform="rank")
            md.append("Proportional-hazards check (scaled Schoenfeld residuals, rank transform): p-values per covariate\n```\n"
                      + ph.summary[["test_statistic", "p"]].round(3).to_string() + "\n```\n")
        except Exception as e:
            md.append(f"PH test failed: {e}\n")
    except Exception as e:
        md.append(f"Cox fit failed: {e}\n")

    # Stratified Cox (family/type effects within cohorts) and same-window cohort comparison
    try:
        Xs = S[["T_years", "event", "group", "type", "competition"]].copy()
        Xs["group"] = pd.Categorical(Xs["group"], categories=["lattice-structured"] + sorted(set(Xs["group"]) - {"lattice-structured"}))
        Xs = pd.get_dummies(Xs, columns=["group", "type"], drop_first=True)
        Xs = Xs.astype({c: float for c in Xs.columns if c != "competition"})
        cphs = CoxPHFitter(penalizer=0.05).fit(Xs, "T_years", "event", strata=["competition"])
        md.append("## Cox stratified by competition cohort\n```\n" + cphs.summary[["exp(coef)", "exp(coef) lower 95%", "exp(coef) upper 95%", "p"]].round(3).to_string() + "\n```\n")
    except Exception as e:
        md.append(f"stratified Cox failed: {e}\n")
    rows = []
    win = int((TODAY - pd.Timestamp(PUBLIC_DATE["NGCC"])).days)
    for comp, d in S.groupby("competition"):
        ev = int(((d["event"]) & (d["T_days"] <= win)).sum())
        exp = np.minimum(d["T_days"], win).sum() / 365.25
        rows.append([comp, len(d), ev, round(ev / len(d), 2), round(ev / exp, 2)])
    md.append(f"## Same-window comparison: first {win} days after release (NGCC follow-up length)\n" +
              pd.DataFrame(rows, columns=["competition", "n", f"severe<={win}d", "share", "hazard_per_scheme_year"]).to_markdown(index=False) + "\n")
    md.append("## Conditional survival (Lindy check)\n")
    md.append("P(severe event in the next k years | survived s years), pooled KM:\n")
    kmf = KaplanMeierFitter().fit(S["T_years"], S["event"])
    rows = []
    for s in [0, 1, 2, 5, 8]:
        Ss = kmf.survival_function_at_times([s]).values[0]
        row = [s]
        for k in [1, 2, 5]:
            Sk = kmf.survival_function_at_times([s + k]).values[0]
            row.append(f"{1 - Sk / Ss:.3f}" if Ss > 0 else "n/a")
        rows.append(row)
    md.append(pd.DataFrame(rows, columns=["survived_years", "P(break in 1y)", "P(break in 2y)", "P(break in 5y)"]).to_markdown(index=False) + "\n")

    # Export cumulative hazard tables for the Monte Carlo (Nelson-Aalen), pooled and per group.
    fit = {}
    for label, d in [("pooled", S), ("lattice-structured", S[S["group"] == "lattice-structured"]),
                     ("lattice-unstructured", S[S["group"] == "lattice-unstructured"]),
                     ("code", S[S["family"] == "code"]), ("nist-pqc", S[S["competition"] == "NIST-PQC"])]:
        if len(d) < 5:
            continue
        naf = NelsonAalenFitter().fit(d["T_years"], d["event"])
        ages = np.round(np.arange(0, float(d["T_years"].max()) + 0.25, 0.25), 3)
        ch = naf.cumulative_hazard_at_times(ages).values
        fit[label] = {"ages": ages.tolist(), "cumhaz": [float(v) for v in ch], "n": int(len(d)), "events": int(d["event"].sum())}
    json.dump(fit, open(os.path.join(OUT, "cumhaz_tables.json"), "w"), indent=1)
    # default for the MC: structured lattices if enough events, else pooled
    key = "lattice-structured" if fit.get("lattice-structured", {}).get("events", 0) >= 3 else "pooled"
    if variant == "all":
        json.dump({"zc_cumhaz": fit[key], "zc_cumhaz_source": key}, open(os.path.join(OUT, "survival_fit.json"), "w"), indent=1)
    md.append(f"\nMC hazard table exported from group: {key}\n")
    fname = f"survival_tables_{variant}.md" if variant != "all" else "survival_tables.md"
    open(os.path.join(OUT, fname), "w").write("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
# NOTE on PUBLIC_DATE: NIST round-1 packages were posted 2017-12-21 (NIST news); additional-signature round-1
# candidates posted 2023-07-17; KpqC round-1 results were announced "end of 2022" (secondary sources differ between
# Nov and Dec 2022; we use 2022-12-01); NGCC first-round list
# published by ICCS 2026-09-20. The NGCC-date -30 d sensitivity is reported in the results (5.76 -> 3.91 per scheme-year);
# a shift for the other cohorts has not been re-run.
