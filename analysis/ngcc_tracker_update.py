#!/usr/bin/env python3
"""Bring the NGCC slice up to date from the ngcc.dev tracker (added in v2.2).

v2.1 took its tracker rows from the tracker's report TR2 (ePrint 2026/3132), whose reporting period ends on
2026-11-20, while the analysis ran every cohort to 2026-12-07. The last 17 days of the 78-day NGCC window were
therefore under-recorded (kpqc_ngcc_SOURCES.md, "coverage gaps"). This script adds the tracker findings published
since, from a snapshot of https://ngcc.dev/reports/ taken on 2026-12-25 (site footer: "Updated 2026-12-24").

    python analysis/ngcc_tracker_update.py --parse DIR   # rebuild the snapshot CSV from saved report pages
    python analysis/ngcc_tracker_update.py               # build the update slices from the snapshot CSV

Outputs
  data/ledger/ngcc_tracker_snapshot_2026-12-24.csv   every finding record on the tracker (963: 956 active, 7 withdrawn)
  data/ledger/ngcc_update_attacks.csv                new findings dated up to the analysis cut-off (merged last by
                                                     ledger_merge.py, so existing row positions do not move)
  data/ledger/ngcc_tracker_after_cutoff.csv          new findings dated after the cut-off: classified, NOT merged
  data/ledger/NGCC_UPDATE.md                         what was added, how it was classified, what changed upstream

Classification is the rule of kpqc_ngcc_SOURCES.md ("how the attack rows were built"), re-implemented here and
checked against the 569 rows v2.1 already holds (it reproduces 566; the other three were judgement calls):
  withdrawn -> claim-refuted;  side-channel layer -> side-channel;  implementation / evaluation -> implementation;
  design + Critical + Lead/Probable -> break-theoretical;  design + Critical + Proof gap -> structural-flaw;
  design + High/Medium with "below" in the title -> estimate-drop;  other design -> structural-flaw;
  design + Critical + Confirmed -> break-practical, category-drop or break-theoretical ON THE WORDING OF THE
  RECORD. That last step is not mechanical, so every such finding is listed in DECISIONS below with the reason,
  and the script stops if it meets one that is not listed.
"""
import argparse
import csv
import glob
import html
import os
import re
import sys

import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LED = os.path.join(ROOT, "data", "ledger")
SNAPSHOT = os.path.join(LED, "ngcc_tracker_snapshot_2026-12-24.csv")
CUTOFF = "2026-12-07"           # the analysis cut-off of survival.py (TODAY)
SOURCE = "ngcc.dev tracker, snapshot 2026-12-24 (continues eprint:2026/3132)"
SEVERE = {"break-practical", "break-theoretical", "category-drop"}

# Design-layer findings rated Critical and Confirmed, read one by one (title, "Exploitation" line and description).
# Precedents in v2.1: demonstrated forgery / key recovery / collision -> break-practical; a cost or bound shown to
# fall below the claimed level ("below", "caps", "puts ... below target") -> category-drop; a flaw stated without
# either (e.g. "omits its encoding checks", "reveals the signing witness") -> break-theoretical.
# value: (event_class, technique code, attacker_group, reason)
DECISIONS = {
    "kem-03-6": ("category-drop", "rank-decoding", "WangT2026",
                 "maximal-minors cost from the specification's own formula falls below all four targets; no attack run"),
    "kem-04-3": ("category-drop", "rank-decoding", "WangT2026",
                 "maximal-minors key recovery estimated at 2^118.4 against the 128-bit target; no attack run"),
    "kem-06-8": ("category-drop", "rank-decoding", "WangT2026",
                 "maximal-minors key recovery estimated below the BRA targets in the specification's cost model; no attack run"),
    "hash-21-6": ("break-practical", "hash-construction-flaw", "Louiso2026",
                  "second preimages in 2^17 work, run in about 50 ms per word"),
    "sign-03-5": ("break-theoretical", "missing-validation", "Louiso2026",
                  "the specified verifier omits two checks (the submitted verifier is unaffected); same wording class as "
                  "the v2.1 row 'The specified OTS verifier omits its encoding checks'"),
    "sign-24-8": ("category-drop", "proof-soundness-forgery", "Das2026",
                  "key-free forgery costs 2^253.4 / 2^509.4, below the 256- and 512-bit targets"),
    "sign-05-9": ("category-drop", "proof-soundness-forgery", "Saarinen2026",
                  "key-free forgery at 2^(lambda - log2 d) hash calls, below target; not run at full size"),
    "sign-12-8": ("category-drop", "generic-bound-cap", "Das2026",
                  "two fixed key bits leave exhaustive search at 2^(lambda-2)"),
    "sign-12-9": ("category-drop", "proof-soundness-forgery", "Saarinen2026",
                  "key-free forgery at 2^(lambda-1.58) hash calls, below target; full-size search not run"),
    "sign-13-9": ("category-drop", "proof-soundness-forgery", "Saarinen2026",
                  "key-free forgery at 2^(lambda-1) hash calls, below target; full-size search not run"),
    "sign-14-9": ("category-drop", "proof-soundness-forgery", "Saarinen2026",
                  "key-free forgery at 2^(lambda-1) hash calls, below target; full-size search not run"),
    "sign-14-10": ("break-practical", "proof-soundness-forgery", "Das2026",
                   "fresh-message forgery from the public key for 61% of keys; 100 of 100 accepted by the reference verifier"),
    "sign-21-9": ("category-drop", "proof-soundness-forgery", "Das2026",
                  "key-free forgery at 2^(lambda-1) hash calls, below target; full-size search not run"),
    "sign-24-9": ("break-theoretical", "signature-leakage-learning", "Das2026",
                  "a few signatures reveal the witness when the encoder is the specified single code, not the submitted "
                  "one; same wording class as the v2.1 row 'One signature reveals the complete signing witness'"),
    "kex-09-11": ("category-drop", "isd-decoding", "Das2026",
                  "same-key multi-instance decoding puts all four sets below target (conditional estimates)"),
    "sign-19-13": ("category-drop", "missing-validation", "Xiong2026",
                   "a verifier written from Algorithm 19 accepts forgeries below the level; the submitted verifiers do not"),
}
# Critical design findings with status Lead or Probable are break-theoretical by rule; technique coded on the claimed mechanism.
LEAD_TECHNIQUES = {
    "kem-41-6": ("lattice-reduction", "Louiso2026"), "kem-11-6": ("dual-attack", "Louiso2026"),
    "kex-03-19": ("signature-leakage-learning", "Das2026"), "kex-03-20": ("lattice-reduction", "Das2026"),
    "kex-05-14": ("signature-leakage-learning", "Das2026"),
}
AGNOSTIC = {"rank-decoding": "no", "isd-decoding": "no", "hash-construction-flaw": "yes", "missing-validation": "yes",
            "proof-soundness-forgery": "yes", "generic-bound-cap": "yes", "signature-leakage-learning": "yes",
            "lattice-reduction": "yes", "dual-attack": "yes"}
AI = re.compile(r"\bAI\b|GLM|Doubao|Codex|GPT|Claude|Gemini|DeepSeek|Kimi|Qwen|LLM|Large Model|Operator|\bassistance\b", re.I)


# ------------------------------------------------------------------ snapshot
def _text(s):
    s = re.sub(r'<a href="(?:&#109;&#97;&#105;&#108;&#116;&#111;|mailto)[^"]*">.*?</a>', "", s, flags=re.S)  # e-mail links
    s = html.unescape(re.sub(r"<[^>]+>", " ", s))
    s = re.sub(r"\S+@\S+\.\S+", "", s)                    # any remaining e-mail address: not copied into the ledger
    return re.sub(r"\s+", " ", s).replace(" ,", ",").replace(" ;", ";").replace("( ", "(").replace(" )", ")").strip()


def parse_pages(directory):
    """One row per finding record on the saved per-candidate pages (sign-01.html ... hash-35.html)."""
    rows = []
    for f in sorted(glob.glob(os.path.join(directory, "*-[0-9][0-9].html"))):
        h = open(f, encoding="utf-8", errors="replace").read()
        report = os.path.basename(f)[:-5]
        name = re.search(r"<h1[^>]*>(.*?)</h1>", h, flags=re.S)
        for part in re.split(r'<h2 class="issue-heading[^"]*" id="[^"]*">', h)[1:]:
            head, _, rest = part.partition("</h2>")
            m = re.match(r"\s*([a-z]+-\d+-\d+):\s*(.*)", _text(head), flags=re.S)
            if not m:
                continue
            meta_html = rest.partition("</table>")[0]
            meta = {_text(k): _text(v) for k, v in re.findall(r"<tr><th>(.*?)</th><td>(.*?)</td></tr>", meta_html, flags=re.S)}
            rows.append({"finding_id": m.group(1), "report": report, "candidate_page_title": _text(name.group(1)) if name else "",
                         "date": meta.get("Date", ""), "severity": meta.get("Severity", ""), "layer": meta.get("Scope", ""),
                         "status": meta.get("Status", ""), "title": m.group(2).strip(), "affected": meta.get("Affected", ""),
                         "exploitation": meta.get("Exploitation", ""), "credit": meta.get("Credit", "")})
    return pd.DataFrame(rows)


# ------------------------------------------------------------------ rule
def classify(r):
    if r["status"] == "Withdrawn":
        return "claim-refuted"
    if r["layer"] == "side-channel":
        return "side-channel"
    if r["layer"] in ("implementation", "evaluation"):
        return "implementation"
    if r["severity"] == "Critical":
        if r["status"] == "Confirmed":
            if r["finding_id"] not in DECISIONS:
                sys.exit(f"{r['finding_id']} is a Critical, Confirmed design finding with no entry in DECISIONS: "
                         f"read the record and add one ({r['title']})")
            return DECISIONS[r["finding_id"]][0]
        return "break-theoretical" if r["status"] in ("Lead", "Probable") else "structural-flaw"
    if r["severity"] in ("High", "Medium") and re.search(r"\bbelow\b", r["title"], re.I):
        return "estimate-drop"
    return "structural-flaw"


def to_row(r, scheme_id):
    cls = classify(r)
    status = ("human-confirmed (tracker status Confirmed, per the ngcc.dev verification process)" if r["status"] == "Confirmed"
              else "withdrawn by the tracker" if r["status"] == "Withdrawn"
              else f"status {r['status']} = not fully verified")
    note = (f"[{r['finding_id']}] {r['title']}. Severity={r['severity']}; layer={r['layer'].capitalize()}; {status}. "
            f"Exploitation per tracker: {r['exploitation'][:300]}. Added in v2.2 from the tracker (after TR2's 2026-11-20 cut-off)"
            + (f"; classified by reading the record: {DECISIONS[r['finding_id']][3]}" if r["finding_id"] in DECISIONS else "") + ".")
    primary = r["credit"].split(";")[0]
    return {"scheme_id": scheme_id, "event_date": r["date"], "source": SOURCE, "authors": r["credit"], "event_class": cls,
            # parameter scope is a heuristic on the tracker's "Affected" line; no analysis reads it
            "scope": "all-params" if re.search(r"\ball\b|\bevery\b|\beach\b", r["affected"], re.I) else "some-params",
            "sec_before_bits": "unknown", "sec_after_bits": "unknown", "practical": "yes" if cls == "break-practical" else "no",
            "model": "quantum" if re.search(r"\bquantum\b", r["title"], re.I) else "classical",
            "discoverer": "llm-assisted" if AI.search(primary) else "human", "outcome": "unknown",
            "days_after_submission": "", "notes": note}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--parse", metavar="DIR", help="directory of saved ngcc.dev/reports/<id>.html pages")
    args = ap.parse_args()
    if args.parse:
        snap = parse_pages(args.parse)
        snap.to_csv(SNAPSHOT, index=False, quoting=csv.QUOTE_MINIMAL)
        print(f"snapshot: {len(snap)} records from {snap['report'].nunique()} reports -> {os.path.relpath(SNAPSHOT, ROOT)}")
    snap = pd.read_csv(SNAPSHOT, dtype=str, keep_default_na=False)
    old = pd.read_csv(os.path.join(LED, "ngcc_attacks.csv"), dtype=str, keep_default_na=False)
    old["fid"] = old["notes"].str.extract(r"\[([a-z]+-\d+-\d+)\]")[0]
    schemes = pd.read_csv(os.path.join(LED, "ngcc_schemes.csv"), dtype=str, keep_default_na=False)
    schemes["report"] = schemes["notes"].str.extract(r"tracker id ([a-z]+-\d+)")[0]
    report_to_scheme = dict(zip(schemes["report"], schemes["scheme_id"]))
    missing = sorted(set(snap["report"]) - set(report_to_scheme))
    if missing:
        sys.exit(f"no scheme for tracker reports {missing}")

    md = ["# NGCC tracker update (v2.2)", "",
          f"Snapshot of https://ngcc.dev/reports/ taken 2026-12-25 (site footer: updated 2026-12-24 09:17 UTC): "
          f"**{len(snap)} finding records** in {snap['report'].nunique()} reports "
          f"({int((snap['status'] != 'Withdrawn').sum())} active, {int((snap['status'] == 'Withdrawn').sum())} withdrawn). "
          "E-mail addresses in credit lines are not copied.", ""]

    # ---- what v2.1 already holds: nothing may have moved
    have = old.dropna(subset=["fid"]).merge(snap, left_on="fid", right_on="finding_id", suffixes=("_ledger", ""))
    gone = sorted(set(old["fid"].dropna()) - set(snap["finding_id"]))
    redated = have[have["event_date"] != have["date"]]
    have["severity_ledger"] = have["notes"].str.extract(r"Severity=(\w+)")[0]
    resev = have[(have["severity_ledger"] != have["severity"]) & (have["status"] != "Withdrawn")]
    pred = have.apply(lambda r: classify(r) if not (r["layer"] == "design" and r["severity_ledger"] == "Critical" and r["status"] == "Confirmed")
                      else "SEVERE", axis=1)
    agree = ((pred == have["event_class"]) | ((pred == "SEVERE") & have["event_class"].isin(SEVERE))).sum()
    md += ["## Check against the rows v2.1 already holds", "",
           f"- {len(have)} of the {old['fid'].notna().sum()} tracker rows in `ngcc_attacks.csv` are still on the tracker "
           f"({len(gone)} are not); {len(redated)} have a different date.",
           f"- The classification rule as re-implemented here reproduces the v2.1 `event_class` of {int(agree)} of {len(have)} "
           "(Critical, Confirmed design findings are checked only for being one of the three severe classes).",
           f"- The tracker has since changed the severity of {len(resev)} of them: "
           + ", ".join(f"{a} {b}→{c}" for a, b, c in resev[["fid", "severity_ledger", "severity"]].values) + ". "
           + ("All are implementation- or side-channel-layer rows, which no survival analysis counts; the v2.1 rows are left as they were."
              if not (resev["layer"] == "design").any() else
              "Design-layer rows among them: " + ", ".join(resev[resev["layer"] == "design"]["fid"]) + " (review these)."), ""]

    # ---- new findings
    new = snap[~snap["finding_id"].isin(set(old["fid"].dropna()))].copy()
    rows = pd.DataFrame([to_row(r, report_to_scheme[r["report"]]) for r in new.to_dict("records")])
    rows["finding_id"] = new["finding_id"].values
    cols = [c for c in old.columns if c != "fid"]
    inwin, after = rows[rows["event_date"] <= CUTOFF], rows[rows["event_date"] > CUTOFF]
    inwin[cols].to_csv(os.path.join(LED, "ngcc_update_attacks.csv"), index=False)
    after[cols].to_csv(os.path.join(LED, "ngcc_tracker_after_cutoff.csv"), index=False)

    def breakdown(df):
        return ", ".join(f"{k} {v}" for k, v in df["event_class"].value_counts().items())
    md += ["## New findings", "",
           f"{len(rows)} findings are on the tracker and not in v2.1; none is dated before TR2's cut-off (earliest "
           f"{rows['event_date'].min()}).", "",
           f"- **{len(inwin)} dated {inwin['event_date'].min()} to {CUTOFF}**, inside the window v2.1 analysed: added to the ledger as "
           f"`ngcc_update_attacks.csv` ({breakdown(inwin)}).",
           f"- **{len(after)} dated after {CUTOFF}** (to {after['event_date'].max()}): classified and kept in "
           f"`ngcc_tracker_after_cutoff.csv`, not merged, because the other three cohorts have not been re-searched past {CUTOFF} "
           f"({breakdown(after)}).", ""]
    sev = rows[rows["event_class"].isin(SEVERE)].sort_values("event_date", kind="stable")
    md += ["## New severe rows, and how each was classified", "",
           "| finding | date | scheme | status | class | merged | basis |", "|---|---|---|---|---|---|---|"]
    for r in sev.to_dict("records"):
        s = snap[snap["finding_id"] == r["finding_id"]].iloc[0]
        basis = DECISIONS[r["finding_id"]][3] if r["finding_id"] in DECISIONS else f"rule: Critical design finding with status {s['status']}"
        md.append(f"| {r['finding_id']} | {r['event_date']} | {r['scheme_id']} | {s['status']} | {r['event_class']} | "
                  f"{'yes' if r['event_date'] <= CUTOFF else 'no'} | {basis} |")
    md += ["", "Costs: the tracker's \"Exploitation\" line now states a cost for many findings; it is quoted in each new row's note. "
           "`sec_after_bits` is left `unknown`, as for every v2.1 tracker row, so the strong definition treats old and new rows alike.", ""]

    # ---- technique rows for the merged severe rows (row_index is assigned by ledger_merge order: update slice is last)
    tech_rows = []
    for r in inwin[inwin["event_class"].isin(SEVERE)].to_dict("records"):
        fid = r["finding_id"]
        tech, grp = (DECISIONS[fid][1], DECISIONS[fid][2]) if fid in DECISIONS else LEAD_TECHNIQUES[fid]
        tech_rows.append({"finding_id": fid, "scheme_id": r["scheme_id"], "event_date": r["event_date"], "event_class": r["event_class"],
                          "technique": tech, "technique_family_agnostic": AGNOSTIC[tech], "attacker_group": grp, "confidence": "medium",
                          "note": f"[{fid}] coded in v2.2 from the tracker record (single pass, no second coder)"})
    pd.DataFrame(tech_rows).to_csv(os.path.join(LED, "ngcc_update_techniques.csv"), index=False)
    md += [f"Technique and attacker-group codes for the {len(tech_rows)} merged severe rows are in `ngcc_update_techniques.csv` "
           "(one coder, no second pass); `ledger_merge.py` appends them to `attack_techniques.csv` with their row positions.", ""]
    with open(os.path.join(LED, "NGCC_UPDATE.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
