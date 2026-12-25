#!/usr/bin/env python3
"""Merge the per-competition ledger CSVs into one schemes table and one attacks table,
validate them against SCHEMA.md, and compute derived columns used by the survival analysis.

Usage:  python3 analysis/ledger_merge.py  -> writes data/ledger/schemes.csv, attacks.csv, and a validation report
"""
import glob, os, sys
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LED = os.path.join(ROOT, "data", "ledger")

FAMILIES = {"lattice", "code", "multivariate", "isogeny", "hash", "symmetric", "braid", "other"}
EVENT_CLASSES = {"break-practical", "break-theoretical", "estimate-drop", "category-drop",
                 "structural-flaw", "side-channel", "implementation", "claim-refuted"}
STATUS = {"standardized", "selected", "alternate", "eliminated", "withdrawn", "merged", "active"}
SEVERE = {"break-practical", "break-theoretical", "category-drop"}


SLICES = ["nist1_kem", "nist1_sig", "addsig", "kpqc", "ngcc"]


def load(pattern):
    frames = []
    # Update slices (*_update_*, added in v2.2) load last, so the row positions that attack_techniques.csv
    # refers to (row_index) do not move when a slice is brought up to date.
    for f in sorted(glob.glob(os.path.join(LED, pattern)), key=lambda p: ("_update_" in os.path.basename(p), p)):
        if not any(os.path.basename(f).startswith(sl + "_") for sl in SLICES):
            continue
        df = pd.read_csv(f, dtype=str, keep_default_na=False)
        df["_file"] = os.path.basename(f)
        frames.append(df)
    return pd.concat(frames, ignore_index=True) if frames else pd.DataFrame()


def append_update_techniques(A, rep):
    """Technique codes for severe rows added or reclassified in v2.2 (*_update_techniques.csv, written by
    ngcc_tracker_update.py and recall_audit_apply.py) are appended to attack_techniques.csv with the row position
    the row has after this merge. A row is found by scheme, date and a note fragment (`match`, or `[finding_id]`)."""
    tech_path = os.path.join(LED, "attack_techniques.csv")
    files = sorted(glob.glob(os.path.join(LED, "*_update_techniques.csv")))
    if not files:
        return
    T = pd.read_csv(tech_path, dtype=str, keep_default_na=False)
    T = T[~T["note"].str.contains("coded in v2.2", regex=False)]   # idempotent
    add = []
    for f in files:
        U = pd.read_csv(f, dtype=str, keep_default_na=False)
        for r in U.to_dict("records"):
            frag = r.get("match") or f"[{r['finding_id']}]"
            hit = A.index[(A["scheme_id"] == r["scheme_id"]) & (A["event_date"] == r["event_date"])
                          & A["notes"].str.contains(frag, regex=False)]
            if len(hit) != 1:
                rep.append(f"update technique row {r['scheme_id']} {r['event_date']}: {len(hit)} matching attack rows")
                continue
            add.append({"row_index": str(hit[0]), **{c: r[c] for c in T.columns if c != "row_index"}})
    T = pd.concat([T, pd.DataFrame(add, columns=T.columns)], ignore_index=True)
    T["event_class"] = [A.loc[int(i), "event_class"] for i in T["row_index"]]   # the class column mirrors attacks.csv
    T.to_csv(tech_path, index=False)


def main():
    S = load("*_schemes.csv")
    A = load("*_attacks.csv")
    S = S[S["scheme_id"] != "schemes.csv"] if "scheme_id" in S else S
    S = S[~S["_file"].isin(["schemes.csv"])]
    A = A[~A["_file"].isin(["attacks.csv"])]
    rep = []
    for col in ["scheme_id", "name", "competition", "type", "family", "structure", "submission_date",
                "max_round", "final_status", "status_date", "claimed_category"]:
        if col not in S.columns:
            rep.append(f"schemes: missing column {col}")
    for col in ["scheme_id", "event_date", "source", "event_class", "scope", "practical", "model",
                "discoverer", "outcome"]:
        if col not in A.columns:
            rep.append(f"attacks: missing column {col}")
    S["scheme_id"] = S["scheme_id"].str.strip()
    A["scheme_id"] = A["scheme_id"].str.strip()
    dup = S[S.duplicated("scheme_id", keep=False)]
    if len(dup):
        rep.append(f"duplicate scheme_ids: {sorted(dup['scheme_id'].unique())}")
    bad = S[~S["family"].isin(FAMILIES)]
    if len(bad):
        rep.append(f"bad family values: {bad[['scheme_id','family']].values.tolist()}")
    bad = S[~S["final_status"].isin(STATUS)]
    if len(bad):
        rep.append(f"bad final_status values: {bad[['scheme_id','final_status']].values.tolist()}")
    bad = A[~A["event_class"].isin(EVENT_CLASSES)]
    if len(bad):
        rep.append(f"bad event_class values: {bad[['scheme_id','event_class']].values.tolist()}")
    orphan = A[~A["scheme_id"].isin(S["scheme_id"])]
    if len(orphan):
        rep.append(f"attack rows with unknown scheme_id: {sorted(orphan['scheme_id'].unique())}")
    for df, col in [(S, "submission_date"), (S, "status_date"), (A, "event_date")]:
        d = pd.to_datetime(df[col], errors="coerce")
        n = df[col].ne("unknown").sum() - d.notna().sum()
        if n:
            rep.append(f"{col}: {n} unparseable non-'unknown' dates: {df.loc[d.isna() & df[col].ne('unknown'), col].unique()[:10]}")
        df[col + "_dt"] = d

    # derived
    A = A.merge(S[["scheme_id", "submission_date_dt", "competition", "family", "structure", "type"]],
                on="scheme_id", how="left", suffixes=("", "_s"))
    A["days_after_submission"] = (A["event_date_dt"] - A["submission_date_dt"]).dt.days
    A["severe"] = A["event_class"].isin(SEVERE)

    first_sev = A[A["severe"]].groupby("scheme_id")["event_date_dt"].min().rename("first_severe_dt")
    first_any = A[A["event_class"] != "claim-refuted"].groupby("scheme_id")["event_date_dt"].min().rename("first_event_dt")
    S = S.merge(first_sev, on="scheme_id", how="left").merge(first_any, on="scheme_id", how="left")
    S["n_events"] = S["scheme_id"].map(A.groupby("scheme_id").size()).fillna(0).astype(int)
    S["n_severe"] = S["scheme_id"].map(A[A["severe"]].groupby("scheme_id").size()).fillna(0).astype(int)

    S.to_csv(os.path.join(LED, "schemes.csv"), index=False)
    A.to_csv(os.path.join(LED, "attacks.csv"), index=False)
    append_update_techniques(A, rep)
    with open(os.path.join(LED, "VALIDATION.md"), "w") as f:
        f.write(f"# Ledger validation ({pd.Timestamp.today().date()})\n\n")
        f.write(f"schemes: {len(S)}  attacks: {len(A)}\n\n")
        f.write("## by competition\n")
        f.write(S.groupby(["competition", "type"]).size().to_string() + "\n\n")
        f.write("## schemes by family x severe-event\n")
        f.write(pd.crosstab(S["family"], S["n_severe"] > 0).to_string() + "\n\n")
        f.write("## attacks by event_class x discoverer\n")
        f.write(pd.crosstab(A["event_class"], A["discoverer"]).to_string() + "\n\n")
        f.write("## problems\n" + ("\n".join("- " + r for r in rep) if rep else "- none") + "\n")
    print(open(os.path.join(LED, "VALIDATION.md")).read())


if __name__ == "__main__":
    main()
