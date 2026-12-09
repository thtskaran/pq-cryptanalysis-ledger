#!/usr/bin/env python3
"""Descriptive statistics of the PQ Cryptanalysis Ledger for Section 3.3 of the paper.

Reads data/ledger/{schemes,attacks}.csv and analysis/out/survival_table.csv (main run of survival.py).
Output: analysis/out/ledger_descriptives.md
"""
import os, sys
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "analysis"))
from survival import drop_refuted, SEVERE  # noqa: E402

OUT = os.path.join(ROOT, "analysis", "out")
L = os.path.join(ROOT, "data", "ledger")


def main():
    A = pd.read_csv(os.path.join(L, "attacks.csv"), dtype=str, keep_default_na=False)
    Sc = pd.read_csv(os.path.join(L, "schemes.csv"), dtype=str, keep_default_na=False)
    T = pd.read_csv(os.path.join(OUT, "survival_table.csv"))
    T = T[T.type != "HASH"]
    comp = Sc.set_index("scheme_id")["competition"]
    typ = Sc.set_index("scheme_id")["type"]
    A["competition"] = A["scheme_id"].map(comp)
    A["type"] = A["scheme_id"].map(typ)
    A["year"] = pd.to_datetime(A["event_date"], errors="coerce").dt.year
    A["ai"] = A["discoverer"].isin(["llm-assisted", "ml-assisted"])
    lines = ["# Ledger descriptives (Section 3.3)", "",
             f"schemes: {len(Sc)} (KEM/SIG {int((Sc.type != 'HASH').sum())}, hash {int((Sc.type == 'HASH').sum())}); "
             f"event rows: {len(A)}; AI-credited rows: {int(A.ai.sum())}", ""]

    lines += ["## Event rows by competition x class (all rows, incl. NGCC hash functions)", "",
              pd.crosstab(A["competition"], A["event_class"], margins=True).to_markdown(), ""]

    sev = drop_refuted(A)
    sev = sev[sev["event_class"].isin(SEVERE) & (sev["scope"] != "variant") & (sev["type"] != "HASH")]
    lines += [f"## Severe rows (severe class, scope != variant, retractions removed, KEM/SIG only): {len(sev)}", "",
              "### by year x discoverer", "",
              pd.crosstab(sev["year"], sev["discoverer"], margins=True).to_markdown(), "",
              "### by competition x discoverer", "",
              pd.crosstab(sev["competition"], sev["discoverer"], margins=True).to_markdown(), ""]

    ev = T[T.event]
    q = ev.groupby("competition")["T_days"].describe(percentiles=[.25, .5, .75])[["count", "25%", "50%", "75%"]]
    q["share_within_7d"] = ev.groupby("competition")["T_days"].apply(lambda x: (x <= 7).mean())
    q["share_within_78d"] = ev.groupby("competition")["T_days"].apply(lambda x: (x <= 78).mean())
    lines += ["## Time to first severe event (days after public release), schemes with an event", "",
              q.round(2).to_markdown(), "",
              f"pooled: n={len(ev)}, median {ev.T_days.median():.0f} d, share within 365 d {(ev.T_days <= 365).mean():.2f}", ""]

    # discoverer of the first severe event: AI-credited if any row on the first-event date credits AI,
    # 'AI only' if all rows on that date do.
    sev2 = sev.copy()
    sev2["d"] = pd.to_datetime(sev2["event_date"], errors="coerce")
    first = sev2.loc[sev2.groupby("scheme_id")["d"].transform("min") == sev2["d"]]
    fe = first.groupby("scheme_id")["ai"].agg(any_ai="any", all_ai="all")
    fe = fe.join(T.set_index("scheme_id")[["competition", "event"]], how="inner")
    fe = fe[fe.event]
    tab = fe.groupby("competition").agg(first_events=("any_ai", "size"), any_ai_credit=("any_ai", "sum"),
                                         ai_credit_only=("all_ai", "sum"))
    lines += ["## Discoverer of the first severe event (schemes with an event in the main analysis)", "",
              tab.to_markdown(), ""]
    open(os.path.join(OUT, "ledger_descriptives.md"), "w").write("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
