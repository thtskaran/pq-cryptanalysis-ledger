#!/usr/bin/env python3
"""Apply the four confirmed misses of the recall audit to the ledger (added in v2.2).

See notes/recall-audit-2026-12-25/RESULTS.md for the audit and the passages read. Three missing rows are added as
update slices (merged last, so existing row positions do not move); two existing rows are reclassified in place.
Idempotent. Run before ledger_merge.py.
"""
import os
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LED = os.path.join(ROOT, "data", "ledger")
TAG = "Added in v2.2 by the recall audit (notes/recall-audit-2026-12-25/RESULTS.md)"
COLS = ["scheme_id", "event_date", "source", "authors", "event_class", "scope", "sec_before_bits", "sec_after_bits",
        "practical", "model", "discoverer", "outcome", "days_after_submission", "notes"]

NEW = {
    "nist1_sig_update_attacks.csv": [{
        "scheme_id": "nist1-dilithium", "event_date": "2021-02-08",
        "source": "pqc-forum:https://groups.google.com/a/list.nist.gov/g/pqc-forum/c/BjfjRMIdnhM/m/W7kkVOFDBAAJ",
        "authors": "NIST PQC team (reported); Vadim Lyubashevsky for the Dilithium team (disclosed)",
        "event_class": "category-drop", "scope": "one-param", "sec_before_bits": "256", "sec_after_bits": "192",
        "practical": "no", "model": "classical", "discoverer": "human", "outcome": "fixed", "days_after_submission": "",
        "notes": "Round-3 specification hashed the message to a 384-bit digest mu: a SHAKE256 collision at about 2^192 gives a "
                 "forgery, so the level-5 set met only category 4 (FIPS 204 Appendix D.1 says so in these words). Fixed in "
                 "specification v3.1 (512 bits). " + TAG + "."}],
    "addsig_update_attacks.csv": [{
        "scheme_id": "addsig-mqom", "event_date": "2026-07-28", "source": "eprint:2026/1542", "authors": "José Luis Delgado",
        "event_class": "break-theoretical", "scope": "some-params", "sec_before_bits": "128", "sec_after_bits": "unknown",
        "practical": "no", "model": "classical", "discoverer": "human", "outcome": "fixed", "days_after_submission": "",
        "notes": "Passive signing-key recovery on MQOM v2.0/v2.1: the per-signature master seed is expanded with a zero salt, so two "
                 "signatures that repeat it reveal the first lambda bits of the secret and then the key; success probability about "
                 "0.39 at the category-1 limit of 2^64 signing queries (abstract). Fixed in MQOM v3.0, which cites the paper. No "
                 "work figure stated, so sec_after_bits is unknown. " + TAG + "."}],
    "kpqc_update_attacks.csv": [{
        "scheme_id": "kpqc-haetae", "event_date": "2024-02-29",
        "source": "https://groups.google.com/g/kpqc-bulletin/c/N3PJvnFMPb8", "authors": "Seongkwang Kim",
        "event_class": "category-drop", "scope": "some-params", "sec_before_bits": "192", "sec_after_bits": "128",
        "practical": "no", "model": "classical", "discoverer": "human", "outcome": "fixed", "days_after_submission": "",
        "notes": "The message hash mu is 256 bits at every level (reference code; the specification did not state its length), so a "
                 "mu-collision at about 2^128 forges at levels 3 and 5. The HAETAE team agreed (2024-03-04) and moved to a 512-bit "
                 "mu. " + TAG + "."}],
}
# existing rows reclassified in place: (file, scheme_id, event_date, old class) -> new fields
RECLASS = [
    ("addsig_attacks.csv", "addsig-sqisign", "2026-07-20", "estimate-drop",
     {"event_class": "category-drop", "scope": "all-params", "outcome": "params-tweaked"},
     " Reclassified from estimate-drop in v2.2 (recall audit): SQIsign specification v3.0 (2026-09-01) says its parameters 'need to "
     "be revised' and lists 'increased parameter sizes in reaction to the recently discovered attack'; the round-2 level-V prime is "
     "now the level-III prime. No cost is recorded for the round-2 sets."),
    ("addsig_attacks.csv", "addsig-haetae", "2024-02-28", "structural-flaw",
     {"event_class": "category-drop", "scope": "some-params", "sec_before_bits": "192", "sec_after_bits": "128", "outcome": "fixed"},
     " Reclassified from structural-flaw in v2.2 (recall audit), now read at the primary source "
     "(https://groups.google.com/g/kpqc-bulletin/c/N3PJvnFMPb8): a mu-collision at about 2^128 forges at levels 3 and 5; the team "
     "agreed and moved to a 512-bit mu."),
]
TECH = [  # match, scheme_id, event_date, event_class, technique, family-agnostic, attacker_group, confidence
    ("Round-3 specification hashed the message", "nist1-dilithium", "2021-02-08", "category-drop", "generic-bound-cap", "yes", "NIST2021", "high"),
    ("Passive signing-key recovery on MQOM", "addsig-mqom", "2026-07-28", "break-theoretical", "multi-target-attack", "yes", "Delgado2026", "medium"),
    ("The message hash mu is 256 bits at every level", "kpqc-haetae", "2024-02-29", "category-drop", "generic-bound-cap", "yes", "KimS2024", "high"),
    ("Reclassified from structural-flaw in v2.2", "addsig-haetae", "2024-02-28", "category-drop", "generic-bound-cap", "yes", "KimS2024", "high"),
    ("Reclassified from estimate-drop in v2.2", "addsig-sqisign", "2026-07-20", "category-drop", "other", "no", "Wesolowski2026", "low"),
]


def main():
    for name, rows in NEW.items():
        pd.DataFrame(rows, columns=COLS).to_csv(os.path.join(LED, name), index=False)
        print(f"{name}: {len(rows)} row(s)")
    for name, sid, date, old, fields, note in RECLASS:
        path = os.path.join(LED, name)
        D = pd.read_csv(path, dtype=str, keep_default_na=False)
        hit = (D["scheme_id"] == sid) & (D["event_date"] == date)
        todo = hit & (D["event_class"] == old)
        if todo.sum() == 1:
            for k, v in fields.items():
                D.loc[todo, k] = v
            D.loc[todo, "notes"] = D.loc[todo, "notes"] + note
            D.to_csv(path, index=False)
            print(f"{name}: {sid} {date} {old} -> {fields['event_class']}")
        else:
            assert (hit & (D["event_class"] == fields["event_class"])).sum() == 1, (sid, date)
            print(f"{name}: {sid} {date} already {fields['event_class']}")
    T = pd.DataFrame([{"match": m, "scheme_id": s, "event_date": d, "event_class": c, "technique": t, "technique_family_agnostic": a,
                       "attacker_group": g, "confidence": conf,
                       "note": "coded in v2.2 for a row added or reclassified by the recall audit (single pass, no second coder)"}
                      for m, s, d, c, t, a, g, conf in TECH])
    T.to_csv(os.path.join(LED, "audit_update_techniques.csv"), index=False)
    print(f"audit_update_techniques.csv: {len(T)} rows")


if __name__ == "__main__":
    main()
