#!/usr/bin/env python3
"""Ledger corrections that came out of the adversarial reviews of the pre-registered search (added in v2.7).

One so far. GCKSign (KpqC): the ledger dated its first severe event at the TU/e round-1 report of 2023-12-02
(a placeholder row; the report could not be opened). The result behind it is a kpqc-bulletin post of 2022-12-26,
which gives costs and which the designers accepted on 2023-01-14. Read at the source on 2026-12-27
(https://groups.google.com/g/kpqc-bulletin/c/kFNAPdxg_QQ). The post gets a row of its own; the placeholder stays,
with a pointer. Existing rows keep their positions; the new row is an update slice.
Idempotent. Run after census_apply.py and before ledger_merge.py.
"""
import os

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LED = os.path.join(ROOT, "data", "ledger")
COLS = ["scheme_id", "event_date", "source", "authors", "event_class", "scope", "sec_before_bits", "sec_after_bits",
        "practical", "model", "discoverer", "outcome", "days_after_submission", "notes"]
TAG = "v2.7 (adversarial review of pre-registration 09, notes/breakthrough-search/ADVERSARY_09_report.md)"

CHANGES = [
    ("kpqc_attacks.csv", "kpqc-gcksign", "2023-12-02", "TU/e round-1 report lists GCKSign among the broken lattice schemes", {},
     " One of the two concerns is the key-recovery estimate posted on kpqc-bulletin on 2022-12-26, which now has a row of "
     "its own and is GCKSign's first severe event (" + TAG + "); the other is the proof gap of 2023-02-23."),
]
NEW = {
    "kpqc_update_review_attacks.csv": [{
        "scheme_id": "kpqc-gcksign", "event_date": "2022-12-26", "source": "https://groups.google.com/g/kpqc-bulletin/c/kFNAPdxg_QQ",
        "authors": "Minkyu Kim, Han Sol Ryu, Ho Chang Lee", "event_class": "category-drop", "scope": "all-params",
        "sec_before_bits": "125", "sec_after_bits": "65", "practical": "no", "model": "classical", "discoverer": "human",
        "outcome": "params-tweaked", "days_after_submission": "",
        "notes": "'Analysis of GCKSign': the submission estimated key recovery as a (Module) SIS problem, but the GCK function is a "
                 "low-density problem whose cost is measured in the unique-SVP setting; in the core-SVP model the cost for Parameter "
                 "II / III / V is 2^65.12 / 2^55.77 / 2^120.60 against claimed 2^125 / 2^183 / 2^267 (methodology of Alkim, Ducas, "
                 "Poppelmann, Schwabe 2016). Not run. The designers replied on 2023-01-14 that the proposal 'does not provide the "
                 "hardness we claimed' and that they were changing the parameter sets. sec_before / sec_after are for Parameter II. "
                 "Added in " + TAG + "; thread read in full."}],
}
TECH = [  # match, scheme_id, event_date, event_class, technique, family-agnostic, attacker_group, confidence
    ("'Analysis of GCKSign': the submission estimated key recovery", "kpqc-gcksign", "2022-12-26", "category-drop",
     "lattice-reduction", "yes", "KimM2022", "high"),
]


def main():
    for name, sid, date, frag, fields, note in CHANGES:
        path = os.path.join(LED, name)
        D = pd.read_csv(path, dtype=str, keep_default_na=False)
        hit = (D["scheme_id"] == sid) & D["notes"].str.contains(frag, regex=False)
        assert hit.sum() == 1, (sid, frag, int(hit.sum()))
        i = D.index[hit][0]
        if note.strip() in D.loc[i, "notes"]:
            print(f"{name}: {sid} '{frag[:40]}' already applied")
            continue
        assert D.loc[i, "event_date"] == date, (sid, D.loc[i, "event_date"])
        for k, v in fields.items():
            D.loc[i, k] = v
        D.loc[i, "notes"] = D.loc[i, "notes"].rstrip() + note
        D.to_csv(path, index=False)
        print(f"{name}: {sid} {date} note extended")
    for name, rows in NEW.items():
        pd.DataFrame(rows, columns=COLS).to_csv(os.path.join(LED, name), index=False)
        print(f"{name}: {len(rows)} row(s)")
    T = pd.DataFrame([{"match": m, "scheme_id": s, "event_date": d, "event_class": c, "technique": t,
                       "technique_family_agnostic": a, "attacker_group": g, "confidence": conf,
                       "note": "coded in v2.2 style for a row added after the adversarial reviews of v2.7 (single pass, no second coder)"}
                      for m, s, d, c, t, a, g, conf in TECH])
    T.to_csv(os.path.join(LED, "review_update_techniques.csv"), index=False)
    print(f"review_update_techniques.csv: {len(T)} rows")


if __name__ == "__main__":
    main()
