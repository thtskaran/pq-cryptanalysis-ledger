#!/usr/bin/env python3
"""Coding sheet for pre-registration 09: the first severe event of every candidate that has one.

One line per severe row dated on the candidate's first-severe-event day (a candidate can have several). Written
from the merged ledger only; deterministic. Output: data/ledger/known_technique/units.csv
"""
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from second_strike import load, LED  # noqa: E402


def main():
    S, a = load()
    rows = []
    for sid, s in S.iterrows():
        d = a[a["scheme_id"] == sid]
        if d.empty:
            continue
        first = d["date"].min()
        f = d[d["date"] == first]
        for idx, r in f.iterrows():
            rows.append({"scheme_id": sid, "name": s.get("name", sid), "competition": s["competition"], "family_group": s["group"],
                         "public_release": s["t0"].strftime("%Y-%m-%d"), "event_date": first.strftime("%Y-%m-%d"), "ledger_row": idx,
                         "event_class": r["event_class"], "scope": r["scope"], "authors": r["authors"], "source": r["source"], "ledger_note": r["notes"]})
    U = pd.DataFrame(rows).sort_values(["competition", "scheme_id", "ledger_row"]).reset_index(drop=True)
    order = U.drop_duplicates("scheme_id")[["scheme_id", "competition"]]
    chunk = {}
    for comp, g in order.groupby("competition", sort=False):
        ids = g["scheme_id"].tolist()
        k = max(1, round(len(ids) / 27))
        for i, sid in enumerate(ids):
            tag = {"NIST-PQC": "nist", "NIST-ADDSIG": "addsig", "KpqC": "kpqc", "NGCC": "ngcc"}[comp]
            chunk[sid] = f"{tag}{1 + i * k // len(ids)}" if k > 1 else tag
    U["chunk"] = U["scheme_id"].map(chunk)
    U.loc[U["chunk"] == "kpqc", "chunk"] = "addsig"   # the few KpqC candidates ride with the additional signatures
    U.to_csv(os.path.join(LED, "known_technique", "units.csv"), index=False)
    n = U["scheme_id"].nunique()
    print(f"{n} candidates with a first severe event, {len(U)} rows; candidates with more than one first-day row: "
          f"{int((U.groupby('scheme_id').size() > 1).sum())}")
    print(U.drop_duplicates("scheme_id").groupby("chunk").size().to_string())


if __name__ == "__main__":
    main()
