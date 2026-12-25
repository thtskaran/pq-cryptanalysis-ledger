#!/usr/bin/env python3
"""Write the coded post-attack costs of NGCC severe findings into the ledger slices (added in v2.2).

v2.1 left `sec_after_bits` unknown for every NGCC tracker row (the tracker's report gave no cost field), so the
strong definition, which needs a cost below 2^128, could not register most NGCC findings. The tracker now states an
"Exploitation" cost for most severe findings. Two independent passes coded all 119 severe tracker findings from the
tracker's own text (data/ledger/ngcc_costs/CODEBOOK.md, coder_a.csv, coder_b.csv); final.csv holds the agreed values.

Run after ngcc_tracker_update.py (which rewrites the update slices) and before ledger_merge.py. Idempotent.
"""
import os
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LED = os.path.join(ROOT, "data", "ledger")


def main():
    F = pd.read_csv(os.path.join(LED, "ngcc_costs", "final.csv"), dtype=str, keep_default_na=False).set_index("finding_id")
    total = 0
    for name in ("ngcc_attacks.csv", "ngcc_update_attacks.csv", "ngcc_tracker_after_cutoff.csv"):
        path = os.path.join(LED, name)
        D = pd.read_csv(path, dtype=str, keep_default_na=False)
        fid = D["notes"].str.extract(r"^\[([a-z]+-\d+-\d+)\]")[0]
        hit = fid.isin(F.index)
        D.loc[hit, "sec_after_bits"] = fid[hit].map(F["sec_after_bits"]).values
        D.loc[hit, "sec_before_bits"] = fid[hit].map(F["sec_before_bits"]).values
        D.to_csv(path, index=False)
        total += int(hit.sum())
        print(f"{name}: {int(hit.sum())} severe tracker rows, {int((D.loc[hit, 'sec_after_bits'] != 'unknown').sum())} with a cost")
    assert total == len(F), (total, len(F))


if __name__ == "__main__":
    main()
