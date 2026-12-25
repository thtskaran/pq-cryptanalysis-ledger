#!/usr/bin/env python3
"""Merge the two coding passes of the three earlier competitions into data/ledger/competitions/final.csv.

Rules (notes/breakthrough-search/PREREG_06_outside_baseline.md and LOG.md, attempt 6):
- a candidate on which the passes agree keeps pass A's row, with the earlier of the two first-severe dates when
  they differ by 7 days or less;
- a candidate in adjudication.csv or adjudication_session.csv takes the adjudicated row;
- SHA-3's time origin is 2008-12-10 for every candidate (NIST IR 7620; NIST's archived page says 9 December; no
  code depends on the day);
- iSCREAM is part of the SCREAM submission on the organiser's first-round list (57 entries) and is dropped as a
  separate unit.
Deterministic; run before outside_baseline.py.
"""
import glob
import os

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIR = os.path.join(ROOT, "data", "ledger", "competitions")
KEY = ["competition", "candidate"]


def read(pattern):
    fs = sorted(glob.glob(os.path.join(DIR, pattern)))
    D = pd.concat([pd.read_csv(f, dtype=str, keep_default_na=False) for f in fs], ignore_index=True)
    D["candidate"] = D["candidate"].str.strip()
    return D.set_index(KEY)


def main():
    A, B = read("coder_a_*.csv"), read("coder_b_*.csv")
    adj = [pd.read_csv(f, dtype=str, keep_default_na=False) for f in sorted(glob.glob(os.path.join(DIR, "adjudication*.csv")))]
    J = pd.concat(adj, ignore_index=True) if adj else pd.DataFrame(columns=list(A.reset_index().columns) + ["agrees_with"])
    J["candidate"] = J["candidate"].str.strip()
    J = J.set_index(KEY)
    cols = list(A.columns)
    rows = []
    for k in A.index:
        if k == ("CAESAR 2014", "iSCREAM"):
            continue
        if k in J.index:
            r = J.loc[k, cols].to_dict()
            r["decided_by"] = "third reading (agrees with " + str(J.loc[k, "agrees_with"]) + ")"
        else:
            r = A.loc[k, cols].to_dict()
            r["decided_by"] = "both passes agree"
            da, db = pd.to_datetime(A.loc[k, "first_severe_date"], errors="coerce"), pd.to_datetime(B.loc[k, "first_severe_date"], errors="coerce")
            if pd.notna(da) and pd.notna(db) and db < da:
                assert (da - db).days <= 7, k
                for c in ("first_severe_date", "first_severe_class", "first_severe_authors", "attacker_group", "first_severe_source", "basis"):
                    r[c] = B.loc[k, c]
                r["decided_by"] = "both passes agree (earlier date, pass B)"
            else:
                assert A.loc[k, "severe_within_78d"].lower() == B.loc[k, "severe_within_78d"].lower(), k
                if pd.notna(da) != pd.notna(db) or (pd.notna(da) and abs((da - db).days) > 7):
                    raise SystemExit(f"unadjudicated date disagreement: {k}")
        if k[0] == "SHA-3 2008":
            r["t0"] = "2008-12-10"
        if k == ("CAESAR 2014", "SCREAM"):
            r["note"] = (r.get("note", "") + " One submission with iSCREAM on the organiser's first-round list; counted once.").strip()
        rows.append({"competition": k[0], "candidate": k[1], **r})
    F = pd.DataFrame(rows)
    d = (pd.to_datetime(F["first_severe_date"], errors="coerce", format="%Y-%m-%d") - pd.to_datetime(F["t0"], format="%Y-%m-%d")).dt.days
    F["severe_within_78d"] = ["yes" if pd.notna(x) and x <= 78 else "no" for x in d]
    F.to_csv(os.path.join(DIR, "final.csv"), index=False)
    print(F.groupby("competition")["severe_within_78d"].value_counts().unstack(fill_value=0))
    print(F["decided_by"].value_counts().to_dict())


if __name__ == "__main__":
    main()
