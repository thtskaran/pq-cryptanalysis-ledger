#!/usr/bin/env python3
"""Apply the recall census and the practical-break re-read to the ledger (added in v2.3).

Census: notes/recall-audit-2026-12-25/CENSUS_RESULTS.md (every no-event candidate the sample audit did not draw).
Re-read: every NGCC row classed break-practical was read again in the tracker's full report text; a row whose
report says the attack was not run at a submitted parameter set becomes break-theoretical.
Existing rows are changed in place (row positions do not move); new rows go to *_update_attacks.csv slices.
Idempotent. Run after recall_audit_apply.py and before ledger_merge.py.
"""
import os

import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LED = os.path.join(ROOT, "data", "ledger")
COLS = ["scheme_id", "event_date", "source", "authors", "event_class", "scope", "sec_before_bits", "sec_after_bits",
        "practical", "model", "discoverer", "outcome", "days_after_submission", "notes"]
CENSUS = "v2.3 (recall census, notes/recall-audit-2026-12-25/CENSUS_RESULTS.md)"
REREAD = "v2.3 (practical-break re-read)"

# (file, scheme_id, event_date, note fragment that identifies the row, new field values, text appended to the note)
CHANGES = [
    ("nist1_sig_attacks.csv", "nist1-qtesla", "2019-04-14", "Complete break of the round-2 'hint' variants",
     {"scope": "some-params", "outcome": "params-tweaked"},
     " Scope changed from variant to some-params in " + CENSUS + ": NIST IR 8309 sec. 3.26 says the round-2 submission "
     "'specified 12 different parameter sets (q-TESLA-*, q-TESLA-*-s, and q-TESLA-p-*)', so the five broken -s sets were "
     "submitted parameter sets; the team removed them from the package on 2019-04-26."),
    ("nist1_sig_attacks.csv", "nist1-qtesla", "2019-04-14", "Heuristic round-2 sets (qTESLA-I/II/III/V/V-size)",
     {"event_class": "category-drop", "event_date": "2019-08-20", "sec_before_bits": "95", "sec_after_bits": "50"},
     " Reclassified from structural-flaw and dated at the team's confirmation in " + CENSUS + ": a bit count was "
     "published. The team's slides at the second NIST conference (2019-08-23) say 'R-SIS hardness was too low for round 2 "
     "heuristic parameters' and give SIS hardness 50 / 71 / 95 for qTESLA-I / II / III against targets of 95 / 128 / 160. "
     "Not run."),
    ("ngcc_attacks.csv", "ngcc-ops", "2026-09-30", "[sign-17-1]",
     {"event_class": "break-theoretical", "practical": "no"},
     " Class changed from break-practical in " + REREAD + ": the tracker report says a reduced-tau witness forges and that "
     "'at the real parameters, direct enumeration gives the bounds above without requiring the full searches to be run'; "
     "the submitted implementations are unaffected."),
    ("ngcc_attacks.csv", "ngcc-champ", "2026-11-05", "[hash-04-7]",
     {"event_class": "break-theoretical", "practical": "no"},
     " Class changed from break-practical in " + REREAD + ": the tracker record gives an expected O(sqrt(p)) search and says "
     "'no full-size collision was computed by this method'."),
    ("ngcc_attacks.csv", "ngcc-uhash", "2026-11-25", "MechCrypto principal result",
     {"event_class": "break-theoretical", "practical": "no", "sec_before_bits": "512", "sec_after_bits": "464"},
     " Class changed from break-practical in " + REREAD + ": the stated cost is about 2^464 ideal-cipher calls, so nothing "
     "was run."),
]

NEW = {
    "nist1_kem_update_census_attacks.csv": [{
        "scheme_id": "nist1-ntruencrypt", "event_date": "2019-01-18", "source": "eprint:2019/043",
        "authors": "Qian Guo, Thomas Johansson, Alexander Nilsson", "event_class": "break-theoretical", "scope": "one-param",
        "sec_before_bits": "256", "sec_after_bits": "217", "practical": "no", "model": "classical", "discoverer": "human",
        "outcome": "no-change", "days_after_submission": "",
        "notes": "Decryption-failure key recovery on ss-ntru-pke (N = 1024, the category-5 set): about 2^63 chosen ciphertexts to "
                 "each of up to 2^64 public keys expose a weak key (probability about 2^-64), then a 2^216 precomputation and "
                 "lattice reduction recover it; overall about 2^217 against the claimed 256 bits, 'below the claimed security "
                 "level'. Not run in full. Read in the merged PKC 2019 text (Nilsson's thesis, Lund 2023, Paper II, section 7). "
                 "Falls 49 days after the unit merged into NTRU, which had dropped the ss-ntru sets, so it lies outside the "
                 "unit's observation window. Improved by eprint:2019/1399 (not re-read). Added in " + CENSUS + "."}],
    "addsig_update_census_attacks.csv": [{
        "scheme_id": "addsig-less", "event_date": "2023-07-21",
        "source": "https://csrc.nist.gov/csrc/media/Projects/pqc-dig-sig/documents/round-1/official-comments/LESS-sign-round1-dig-sig-official-comment.pdf",
        "authors": "LESS team (Edoardo Persichetti), with Tung Chou; after Markku-Juhani O. Saarinen and Ward Beullens on ALTEQ and MEDS",
        "event_class": "structural-flaw", "scope": "some-params", "sec_before_bits": "128", "sec_after_bits": "unknown",
        "practical": "no", "model": "classical", "discoverer": "human", "outcome": "fixed", "days_after_submission": "",
        "notes": "The forgery used on ALTEQ and MEDS applies to LESS when the transmitted matrices are not checked to be monomial; "
                 "the team's official comment says the check 'is not currently enforced in the specification document', that 'the "
                 "cost of the attack is non-trivial' and that it does not work for s = 2. Fixed in specification v1.1 "
                 "(2023-08-18). Weaker class chosen: no source states a cost, so no parameter set is shown below its category "
                 "(the same attack is a category-drop for MEDS, where 2^89.1 and 2^105.9 were stated). Added in " + CENSUS + "."}],
}
TECH = [  # match, scheme_id, event_date, event_class, technique, family-agnostic, attacker_group, confidence
    ("Decryption-failure key recovery on ss-ntru-pke", "nist1-ntruencrypt", "2019-01-18", "break-theoretical",
     "decryption-failure-reaction", "yes", "Guo2019", "high"),
    ("Heuristic round-2 sets (qTESLA-I/II/III/V/V-size)", "nist1-qtesla", "2019-08-20", "category-drop",
     "lattice-reduction", "yes", "Lyubashevsky2019", "medium"),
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
        print(f"{name}: {sid} {date} -> {fields}")
    for name, rows in NEW.items():
        pd.DataFrame(rows, columns=COLS).to_csv(os.path.join(LED, name), index=False)
        print(f"{name}: {len(rows)} row(s)")
    if TECH:
        T = pd.DataFrame([{"match": m, "scheme_id": s, "event_date": d, "event_class": c, "technique": t,
                           "technique_family_agnostic": a, "attacker_group": g, "confidence": conf,
                           "note": "coded in v2.2 style for a row added or reclassified by the recall census of v2.3 (single pass, no second coder)"}
                          for m, s, d, c, t, a, g, conf in TECH])
        T.to_csv(os.path.join(LED, "census_update_techniques.csv"), index=False)
        print(f"census_update_techniques.csv: {len(T)} rows")


if __name__ == "__main__":
    main()
