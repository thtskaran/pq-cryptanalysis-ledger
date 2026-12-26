#!/usr/bin/env python3
"""Can we predict which PQ candidates get broken? Temporal validation of a break-prediction model.

Design (pre-registered here before features were seen):
  * Unit: KEM/SIG candidate; outcome = severe event within W days of public release (W = 365 primary; 180 and
    'ever within follow-up' as secondary). Right-censoring: a scheme with follow-up < W and no event is dropped
    from the W-day outcome (it is neither a success nor a failure yet).
  * Features: only what was knowable at submission (data/ledger/scheme_features.csv) + family/structure/type.
  * Temporal split: TRAIN on cohorts released before 2023-01-01 (NIST 2017, KpqC 2022); TEST on NIST additional
    signatures 2023 and NGCC 2026. A second split trains on everything before NGCC and tests on NGCC alone.
  * Models: (1) family-only baseline (logistic on family dummies), (2) penalised logistic on all features,
    (3) gradient-boosted trees (sklearn HistGradientBoosting) — all with the same inputs; (4) Cox model for
    time-to-event with the same covariates (concordance on the test cohorts).
  * Metrics: AUC, Brier score, calibration (reliability table), precision at top-20% ("which 20% of submissions
    would a selection committee flag"), vs the family-only baseline. Bootstrap CIs (scheme-level resampling).
  * Leakage checks: features must not encode outcomes; NGCC features were coded without outcome access (FEATURES.md).
Outputs analysis/out/predict_breaks.md and predict_breaks_predictions.csv (per-scheme predicted risk on the
test cohorts — the seed of a 'hazard index').
"""
import os, warnings, json
import numpy as np, pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.metrics import roc_auc_score, brier_score_loss, precision_score
from lifelines import CoxPHFitter
from lifelines.utils import concordance_index

warnings.filterwarnings("ignore")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "analysis", "out")
rng = np.random.default_rng(7)

NUM = ["n_authors", "n_institutions", "assumption_age_years", "n_parameter_sets", "spec_pages", "pk_bytes", "sig_or_ct_bytes",
       "lowest_claimed_category"]
CAT = ["family", "structure", "type", "has_industry_author", "has_prior_pq_designer", "assumption_novel", "has_security_proof",
       "proof_model", "has_reference_code", "has_constant_time_impl_claim", "country_lead"]
# "Hard" features: verifiable from the submission documents by rule (author counts, page counts, regexes, a fixed
# assumption->year table). Excludes judgment calls (prior PQ designer, novelty, industry author, country) that a coder with
# memory of outcomes could unconsciously bias.
HARD_NUM = ["n_authors", "n_institutions", "assumption_age_years", "n_parameter_sets", "spec_pages", "lowest_claimed_category"]
HARD_CAT = ["family", "structure", "type", "has_security_proof", "proof_model", "has_reference_code", "has_constant_time_impl_claim"]


def load():
    S = pd.read_csv(os.path.join(OUT, "survival_table_all.csv"))
    S = S[S["type"].isin(["KEM", "SIG"])]
    F = pd.read_csv(os.path.join(ROOT, "data", "ledger", "scheme_features.csv"), dtype=str, keep_default_na=False)
    df = S.merge(F.drop(columns=[c for c in ["family", "structure", "type", "competition", "submission_date"] if c in F.columns]),
                 on="scheme_id", how="inner")   # schemes without coded features (the merged successor units) are left out
    for c in NUM:
        if c in df:
            df[c] = pd.to_numeric(df[c].replace("unknown", np.nan), errors="coerce")
        else:
            df[c] = np.nan
    for c in CAT:
        if c not in df:
            df[c] = "unknown"
        df[c] = df[c].fillna("unknown").replace("", "unknown").astype(str)
    df["lowest_claimed_category"] = pd.to_numeric(df["claimed_category"], errors="coerce")
    return df


CUTOFF = pd.Timestamp("2026-12-07")


def outcome(df, W):
    """1 = severe event within W days; 0 = survived W days; NaN = censored before W without event.
    A scheme is eligible for window W only if its ADMINISTRATIVE follow-up (data cutoff minus public release) is at
    least W days. Without this rule a cohort with short follow-up (NGCC: 78 days) would enter a 365-day test set with
    every early event kept as a positive and every survivor dropped, i.e. a test set selected on the outcome
    (bug found in review, fixed 2026-12-07; the earlier output is superseded)."""
    adm = (CUTOFF - pd.to_datetime(df["t0"])).dt.days
    y = np.where(df["event"] & (df["T_days"] <= W), 1.0, np.where(df["T_days"] >= W, 0.0, np.nan))
    return np.where(adm >= W, y, np.nan)


def gate(cal):
    """Pre-registered calibration gate: every bin with >= 10 schemes within +/-0.1."""
    big = cal[cal["n"] >= 10]
    return (len(big) > 0) and bool(((big["pred"] - big["obs"]).abs() <= 0.1).all()), len(big)


def make_pipe(kind, num, cat):
    pre = ColumnTransformer([("num", Pipeline([("imp", SimpleImputer(strategy="median")), ("sc", StandardScaler())]), num),
                             ("cat", OneHotEncoder(handle_unknown="ignore", min_frequency=3), cat)])
    if kind == "logit":
        return Pipeline([("pre", pre), ("m", LogisticRegression(C=0.5, max_iter=2000, class_weight="balanced"))])
    return Pipeline([("pre", pre), ("m", HistGradientBoostingClassifier(max_depth=3, learning_rate=0.05, max_iter=200,
                                                                        l2_regularization=1.0, min_samples_leaf=8))])


def evaluate(y, p, name):
    y, p = np.asarray(y), np.asarray(p)
    auc = roc_auc_score(y, p) if len(set(y)) > 1 else np.nan
    brier = brier_score_loss(y, p)
    k = max(1, int(0.2 * len(y)))
    top = np.argsort(-p)[:k]
    prec = y[top].mean()
    # bootstrap AUC CI
    aucs = []
    for _ in range(400):
        idx = rng.integers(0, len(y), len(y))
        if len(set(y[idx])) > 1:
            aucs.append(roc_auc_score(y[idx], p[idx]))
    lo, hi = (np.percentile(aucs, [2.5, 97.5]) if aucs else (np.nan, np.nan))
    return {"model": name, "n": len(y), "events": int(y.sum()), "AUC": round(auc, 3), "AUC_lo": round(lo, 3), "AUC_hi": round(hi, 3),
            "Brier": round(brier, 3), "prec@top20%": round(prec, 2), "base_rate": round(y.mean(), 2)}


def calibration(y, p):
    bins = pd.cut(p, [0, 0.2, 0.4, 0.6, 0.8, 1.0], include_lowest=True)
    t = pd.DataFrame({"y": y, "p": p, "bin": bins}).groupby("bin", observed=True).agg(n=("y", "size"), pred=("p", "mean"), obs=("y", "mean")).round(2)
    return t


def main():
    df = load()
    md = ["# Predicting breaks: temporal validation\n", f"Schemes with features: {df['n_authors'].notna().sum()} / {len(df)} have n_authors; "
          f"{df['assumption_age_years'].notna().sum()} have assumption_age.\n"]
    preds_all = []
    for split_name, train_mask, test_mask in [
        ("train<2023 (NIST17+KpqC) -> test 2023+ (ADDSIG+NGCC)", df["competition"].isin(["NIST-PQC", "KpqC"]), df["competition"].isin(["NIST-ADDSIG", "NGCC"])),
        ("train pre-NGCC (NIST17+KpqC+ADDSIG) -> test NGCC", df["competition"].isin(["NIST-PQC", "KpqC", "NIST-ADDSIG"]), df["competition"] == "NGCC"),
        ("train NIST17 -> test ADDSIG 2023 (pre-AI era only)", df["competition"] == "NIST-PQC", df["competition"] == "NIST-ADDSIG")]:
        for W in [78, 180, 365]:
            y = outcome(df, W)
            tr = train_mask & ~np.isnan(y); te = test_mask & ~np.isnan(y)
            if te.sum() < 10 or tr.sum() < 20 or len(set(y[te])) < 2:
                md.append(f"## {split_name}, W={W}: insufficient data (train {tr.sum()}, test {te.sum()})\n")
                continue
            rows = []
            for name, kind, num, cat in [("family-only baseline", "logit", [], ["family", "structure", "type"]),
                                         ("logistic, hard features only", "logit", HARD_NUM, HARD_CAT),
                                         ("logistic, all features", "logit", NUM, CAT),
                                         ("gradient boosting, hard features", "gbt", HARD_NUM, HARD_CAT),
                                         ("gradient boosting, all features", "gbt", NUM, CAT)]:
                pipe = make_pipe(kind, num, cat).fit(df.loc[tr, num + cat], y[tr])
                p = pipe.predict_proba(df.loc[te, num + cat])[:, 1]
                rows.append(evaluate(y[te], p, name))
                if name == "logistic, hard features only":
                    ok, nb = gate(calibration(y[te], p))
                    rows[-1]["calib_gate"] = f"{'pass' if ok else 'fail'} ({nb} bins n>=10)"
                    rows[-1]["test_cohorts"] = "+".join(sorted(df.loc[te, "competition"].unique()))
                if name == "logistic, hard features only" and W == 365:
                    # coefficients (standardised) for interpretation
                    names = pipe.named_steps["pre"].get_feature_names_out()
                    coef = pd.Series(pipe.named_steps["m"].coef_[0], index=names).sort_values()
                    coef_md = "Standardised logistic coefficients (hard features; + = more likely broken):\n```\n" + \
                              pd.concat([coef.head(8), coef.tail(8)]).round(2).to_string() + "\n```\n"
                    cal_hard = calibration(y[te], p)
                if name == "logistic, all features" and W == 365:
                    preds_all.append(pd.DataFrame({"split": split_name, "scheme_id": df.loc[te, "scheme_id"], "competition": df.loc[te, "competition"],
                                                   "family": df.loc[te, "family"], "pred_risk_365d": p.round(3), "observed": y[te]}))
                    cal = calibration(y[te], p)
            md.append(f"## {split_name}, outcome = severe within {W} days\n" + pd.DataFrame(rows).to_markdown(index=False) + "\n")
            if W == 365:
                md.append("Calibration (logistic, all features):\n" + cal.to_markdown() + "\n")
                md.append("Calibration (logistic, hard features):\n" + cal_hard.to_markdown() + "\n" + coef_md)
    # permutation null for the primary pre-registered cell (train NIST17+KpqC, test 2023+ at 365 d, hard features)
    y = outcome(df, 365)
    tr = df["competition"].isin(["NIST-PQC", "KpqC"]).values & ~np.isnan(y)
    te = df["competition"].isin(["NIST-ADDSIG", "NGCC"]).values & ~np.isnan(y)
    pipe = make_pipe("logit", HARD_NUM, HARD_CAT).fit(df.loc[tr, HARD_NUM + HARD_CAT], y[tr])
    obs = roc_auc_score(y[te], pipe.predict_proba(df.loc[te, HARD_NUM + HARD_CAT])[:, 1])
    null = []
    prng = np.random.default_rng(99)
    for _ in range(300):
        yp = y[tr].copy(); prng.shuffle(yp)
        pp = make_pipe("logit", HARD_NUM, HARD_CAT).fit(df.loc[tr, HARD_NUM + HARD_CAT], yp)
        null.append(roc_auc_score(y[te], pp.predict_proba(df.loc[te, HARD_NUM + HARD_CAT])[:, 1]))
    # paired bootstrap of the AUC difference, hard-feature logistic minus family-only, same test schemes
    fam = make_pipe("logit", [], ["family", "structure", "type"]).fit(df.loc[tr, ["family", "structure", "type"]], y[tr])
    p_h = pipe.predict_proba(df.loc[te, HARD_NUM + HARD_CAT])[:, 1]; p_f = fam.predict_proba(df.loc[te, ["family", "structure", "type"]])[:, 1]
    yt = y[te]; diffs = []
    brng = np.random.default_rng(7)
    for _ in range(2000):
        idx = brng.integers(0, len(yt), len(yt))
        if len(set(yt[idx])) > 1:
            diffs.append(roc_auc_score(yt[idx], p_h[idx]) - roc_auc_score(yt[idx], p_f[idx]))
    diffs = np.array(diffs)
    md.append(f"## Paired bootstrap, AUC(hard) - AUC(family-only), primary 365-day cell\n"
              f"difference {roc_auc_score(yt, p_h) - roc_auc_score(yt, p_f):.3f}, 95% CI [{np.percentile(diffs, 2.5):.3f}, {np.percentile(diffs, 97.5):.3f}], "
              f"share of replicates <= 0: {np.mean(diffs <= 0):.4f}\n")
    md.append(f"## Permutation null (training labels shuffled 300x), primary 365-day cell, hard features\n"
              f"observed AUC {obs:.3f}; null 95th percentile {np.percentile(null, 95):.3f}, 99th {np.percentile(null, 99):.3f}; "
              f"permutation p <= {(np.sum(np.array(null) >= obs) + 1) / (len(null) + 1):.4f} (floor 1/301)\n")
    # Cox with features: concordance on test cohorts
    try:
        cols = ["T_years", "event"] + NUM + CAT
        d = df[cols + ["competition"]].copy()
        for c in NUM:
            d[c] = d[c].fillna(d[c].median())
        Xc = pd.get_dummies(d[["T_years", "event"] + HARD_NUM + HARD_CAT], columns=HARD_CAT, drop_first=True, dtype=float)
        tr = df["competition"].isin(["NIST-PQC", "KpqC"]).values; te = ~tr
        keep = [c for c in Xc.columns if c in ("T_years", "event") or Xc.loc[tr, c].std() > 0.05]
        Xc = Xc[keep]
        # drop one of any pair with |corr|>0.95
        cc = Xc.drop(columns=["T_years", "event"]).corr().abs()
        drop = set()
        for i, a in enumerate(cc.columns):
            for b in cc.columns[i+1:]:
                if cc.loc[a, b] > 0.95 and b not in drop:
                    drop.add(b)
        Xc = Xc.drop(columns=list(drop))
        X = Xc
        cph = CoxPHFitter(penalizer=0.5).fit(X[tr], "T_years", "event", fit_options={"step_size": 0.3})
        ci = concordance_index(X.loc[te, "T_years"], -cph.predict_partial_hazard(X[te]), X.loc[te, "event"])
        top = cph.summary.sort_values("p", kind="stable")[["exp(coef)", "p"]].head(12).round(3)
        md.append(f"## Cox with submission-time features: train NIST17+KpqC, test ADDSIG+NGCC concordance = {ci:.3f}\n```\n{top.to_string()}\n```\n")
    except Exception as e:
        md.append(f"Cox step failed: {e}\n")
    # Robustness: restrict to schemes whose features are NOT low-confidence (drops mostly-NGCC guesses)
    hc = df[df.get("feature_confidence", "low").isin(["high", "medium"])]
    md.append(f"\n## Robustness: high/medium-confidence features only ({len(hc)} schemes)\n")
    for split_name, train_mask, test_mask in [("train<2023 -> test 2023+", hc["competition"].isin(["NIST-PQC", "KpqC"]), hc["competition"].isin(["NIST-ADDSIG", "NGCC"])),
                                              ("train NIST17 -> test ADDSIG", hc["competition"] == "NIST-PQC", hc["competition"] == "NIST-ADDSIG")]:
        y = outcome(hc, 365); tr = train_mask & ~np.isnan(y); te = test_mask & ~np.isnan(y)
        if te.sum() < 10 or len(set(y[te.values])) < 2:
            md.append(f"- {split_name}: insufficient\n"); continue
        rows = []
        for name, kind, num, cat in [("family-only", "logit", [], ["family", "structure", "type"]), ("logistic hard", "logit", HARD_NUM, HARD_CAT)]:
            pipe = make_pipe(kind, num, cat).fit(hc.loc[tr, num + cat], y[tr.values]); pr = pipe.predict_proba(hc.loc[te, num + cat])[:, 1]
            rows.append(evaluate(y[te.values], pr, name))
        md.append(f"### {split_name}, W=365\n" + pd.DataFrame(rows).to_markdown(index=False) + "\n")
    if preds_all:
        P2 = pd.concat(preds_all)
        P2.to_csv(os.path.join(OUT, "predict_breaks_predictions.csv"), index=False)
    open(os.path.join(OUT, "predict_breaks.md"), "w").write("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
