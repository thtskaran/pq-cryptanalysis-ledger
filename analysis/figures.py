#!/usr/bin/env python3
"""Paper figures. Reads analysis/out/* and data/*; writes paper/figures/*.png (and .pdf)."""
import os, json
import numpy as np, pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from lifelines import KaplanMeierFitter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "analysis", "out")
FIG = os.path.join(ROOT, "paper", "figures")
os.makedirs(FIG, exist_ok=True)
plt.rcParams.update({"font.size": 10, "axes.spines.top": False, "axes.spines.right": False})
COH = {"NIST-PQC": ("NIST PQC 2017", "#1f77b4"), "KpqC": ("KpqC 2022", "#2ca02c"),
       "NIST-ADDSIG": ("NIST add. sigs 2023", "#ff7f0e"), "NGCC": ("China NGCC 2026 (AI era)", "#d62728")}


def save(fig, name):
    fig.tight_layout()
    fig.savefig(os.path.join(FIG, name + ".png"), dpi=200)
    fig.savefig(os.path.join(FIG, name + ".pdf"))
    plt.close(fig)


def fig_km_cohort():
    S = pd.read_csv(os.path.join(OUT, "survival_table.csv"))
    S = S[S["type"].isin(["KEM", "SIG"])]
    fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
    for ax, xmax, title in [(axes[0], 1.0, "first year after public release"), (axes[1], 9, "full window")]:
        for comp, (label, col) in COH.items():
            d = S[S["competition"] == comp]
            if len(d) < 5:
                continue
            kmf = KaplanMeierFitter().fit(d["T_years"], d["event"], label=f"{label} (n={len(d)})")
            kmf.plot_cumulative_density(ax=ax, color=col, ci_alpha=0.12)
        ax.set_xlim(0, xmax)
        ax.set_xlabel("years since specifications became public")
        ax.set_title(title)
        ax.grid(alpha=.3)
    axes[0].set_ylabel("cumulative P(first severe cryptanalytic event)")
    axes[0].legend(loc="lower right", fontsize=8)
    axes[1].get_legend().remove()
    save(fig, "fig2_km_cohorts")


def fig_km_family():
    S = pd.read_csv(os.path.join(OUT, "survival_table.csv"))
    S = S[S["type"].isin(["KEM", "SIG"])]
    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    for g, d in S.groupby("group"):
        if len(d) < 8:
            continue
        kmf = KaplanMeierFitter().fit(d["T_years"], d["event"], label=f"{g} (n={len(d)}, ev={int(d['event'].sum())})")
        kmf.plot_cumulative_density(ax=ax, ci_show=False)
    ax.set_xlim(0, 9)
    ax.set_xlabel("years since public release")
    ax.set_ylabel("cumulative P(first severe event)")
    ax.grid(alpha=.3)
    ax.legend(fontsize=7.5)
    save(fig, "fig3_km_family")


def fig_hazard_bars():
    rows = []
    for tag, f in [("all severe", "survival_tables.md"), ("human-confirmed", "survival_tables_strict.md"),
                   ("AI-found removed", "survival_tables_humanonly.md")]:
        p = os.path.join(OUT, f)
        if not os.path.exists(p):
            continue
        txt = open(p).read()
        sec = txt.split("## Same-window comparison")[1].split("## ")[0]
        for line in sec.splitlines():
            if line.startswith("| ") and not line.startswith("| competition") and not line.startswith("|:"):
                parts = [x.strip() for x in line.strip("|\n").split("|")]
                rows.append([tag, parts[0], float(parts[-1])])
    df = pd.DataFrame(rows, columns=["variant", "competition", "hazard"])
    if df.empty:
        return
    piv = df.pivot(index="competition", columns="variant", values="hazard").reindex(list(COH))
    fig, ax = plt.subplots(figsize=(6.5, 3.8))
    piv.plot.bar(ax=ax, color=["#444", "#888", "#bbb"], width=0.8)
    ax.set_ylabel("severe events per scheme-year\n(first 78 days after public release)")
    ax.set_xticklabels([COH[c][0] for c in piv.index], rotation=0, fontsize=8)
    ax.set_xlabel("")
    ax.grid(axis="y", alpha=.3)
    ax.legend(title="event set", fontsize=8)
    save(fig, "fig4_early_hazard")


def fig_quantum_frontier():
    R = pd.read_csv(os.path.join(ROOT, "data", "quantum", "rsa2048_frontier.csv"))
    R["year"] = pd.to_datetime(R["date"]).dt.year + pd.to_datetime(R["date"]).dt.dayofyear / 365.25
    fig, ax = plt.subplots(figsize=(6.5, 4))
    c = R[R["comparable"] == "yes"]
    o = R[R["comparable"] != "yes"]
    ax.scatter(c["year"], c["physical_qubits"], c="#1f77b4", label="comparable (surface/QLDPC, p=1e-3, 1 µs)")
    ax.scatter(o["year"], o["physical_qubits"], c="#aaa", marker="s", label="other hardware models / runtimes")
    a, b = np.polyfit(c["year"], np.log10(c["physical_qubits"]), 1)
    xs = np.linspace(2012, 2027, 50)
    ax.plot(xs, 10 ** (a * xs + b), "--", c="#1f77b4", lw=1, label=f"fit: {10**(-a):.2f}x fewer qubits / year")
    for _, r in R.iterrows():
        ax.annotate(r["authors"].split("(")[0].split(",")[0][:18], (r["year"], r["physical_qubits"]), fontsize=6,
                    xytext=(3, 3), textcoords="offset points")
    ax.set_yscale("log")
    ax.set_ylabel("physical qubits to factor RSA-2048")
    ax.set_xlabel("year")
    ax.grid(alpha=.3, which="both")
    ax.legend(fontsize=7.5)
    save(fig, "fig5_rsa2048_frontier")


def fig_mosca():
    """Column-width summary of the hazard-aware Mosca model (revised 2026-12-07): for four sectors and five
    configurations, a bar from the exposure at the late-life point estimate to the exposure at its two-sided 95% upper
    limit, with a dot at the posterior-predictive exposure (Jeffreys posterior shared by both PQ legs, robustness.json).
    Dashed line: classical-only exposure."""
    cfgs = ["pq_only", "hybrid_classical_pq", "hybrid_pq_pq", "hybrid_classical_pq_pq"]
    labels = {"pq_only": "PQ only", "hybrid_classical_pq": "classical+PQ", "hybrid_pq_pq": "PQ+PQ", "hybrid_classical_pq_pq": "classical+PQ+PQ"}
    cols = {"pq_only": "#ff7f0e", "hybrid_classical_pq": "#2ca02c", "hybrid_pq_pq": "#d62728", "hybrid_classical_pq_pq": "#9467bd"}
    sectors = [("cdn_fronted_web", "CDN/cloud-hosted"), ("india_private_bank", "India private banks"),
               ("india_psu_bank", "India public-sector banks"), ("india_gov_state", "India state governments")]
    hz = json.load(open(os.path.join(OUT, "late_life_hazard.json")))
    pt = pd.read_csv(os.path.join(OUT, "mosca_mc_strong_point.csv")); up = pd.read_csv(os.path.join(OUT, "mosca_mc_strong_upper95.csv"))
    sel = lambda d: d[(d.ai == "none") & (~d.agile) & (d.x_years == 10)].set_index(["sector", "config"])["P_exposed"]
    pt, up = sel(pt), sel(up)
    rob = json.load(open(os.path.join(OUT, "robustness.json")))
    post = {r["sector"]: r for r in rob["posterior_mc"] if r["posterior"].startswith("structured lattice (1")}
    fig, ax = plt.subplots(figsize=(5.2, 5.2))
    y, ticks, tl = 0, [], []
    for sk, sn in sectors:
        for c in cfgs:
            lo, hi = pt[(sk, c)], up[(sk, c)]
            ax.plot([lo, hi], [y, y], color=cols[c], lw=5, alpha=0.35, solid_capstyle="butt")
            ax.plot([post[sk][c]], [y], "o", color=cols[c], ms=5, label=labels[c] if sk == sectors[0][0] else None)
            y += 1
        ticks.append(y - 2.5); tl.append(sn); y += 1.2
    ax.axvline(pt[(sectors[0][0], "classical")], color="#1f77b4", ls="--", lw=1, label="classical only")
    ax.set_yticks(ticks); ax.set_yticklabels(tl, fontsize=8); ax.invert_yaxis()
    ax.set_xlim(0, 0.85)
    ax.set_xlabel("P(exposure), 10-year secrets recorded 2027–37")
    ax.set_title(f"Bar: late-life hazard {hz['strong_point']:.3f} → {hz['strong_upper95']:.3f}/yr; dot: posterior predictive", fontsize=8)
    ax.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.42, -0.13), ncol=3, frameon=False)
    ax.grid(axis="x", alpha=.3)
    save(fig, "fig7_mosca_sectors")


def fig_estimator():
    p = os.path.join(ROOT, "data", "estimator", "estimator_history.csv")
    if not os.path.exists(p):
        return
    E = pd.read_csv(p)
    E = E[(E["cost_model"].astype(str).str.contains("ADPS16_classical|ADPS16-classical|ADPS16", regex=True)) &
          E["log2_rop"].notna()]
    if E.empty:
        return
    E["date"] = pd.to_datetime(E["commit_date"], errors="coerce")
    fig, ax = plt.subplots(figsize=(7, 4))
    for ps, d in E.groupby("param_set"):
        if not str(ps).lower().startswith(("kyber", "mlkem", "ml-kem")):
            continue
        m = d.groupby("date")["log2_rop"].min().sort_index()
        ax.step(m.index, m.values, where="post", label=ps)
    ax.set_ylabel("min log2(cost), ADPS16 core-SVP (classical)")
    ax.set_xlabel("estimator commit date")
    ax.grid(alpha=.3)
    ax.legend(fontsize=8)
    save(fig, "fig6_estimator_history")


def fig_timeline():
    A = pd.read_csv(os.path.join(ROOT, "data", "ledger", "attacks.csv"), dtype=str, keep_default_na=False)
    import survival as sv   # same event set as Table 1: retractions removed, KEM/SIG only, no variant scope
    A = sv.drop_refuted(A)
    A = A[A["event_class"].isin(["break-practical", "break-theoretical", "category-drop"]) & (A["scope"] != "variant")
          & A["type"].isin(["KEM", "SIG"])]
    A["date"] = pd.to_datetime(A["event_date"], errors="coerce")
    A = A[A["date"].notna()]
    fams = ["lattice", "code", "multivariate", "isogeny", "hash", "symmetric", "other", "braid"]
    fig, ax = plt.subplots(figsize=(10, 3.6))
    for i, fam in enumerate(fams):
        d = A[A["family"] == fam]
        h = d[d["discoverer"] == "human"]
        m = d[d["discoverer"] != "human"]
        ax.scatter(h["date"], np.full(len(h), i), s=14, c="#333", alpha=.6, marker="|")
        ax.scatter(m["date"], np.full(len(m), i) + 0.25, s=14, c="#d62728", alpha=.6, marker="|")
    for x, lab in [("2017-12-21", "NIST R1"), ("2022-12-01", "KpqC"), ("2023-07-17", "NIST add. sigs"), ("2026-09-20", "NGCC")]:
        ax.axvline(pd.Timestamp(x), color="#999", lw=.8, ls=":")
        ax.text(pd.Timestamp(x), len(fams) - 0.4, lab, fontsize=7, rotation=90, va="top", ha="right", color="#666")
    ax.set_yticks(range(len(fams)))
    ax.set_yticklabels(fams)
    ax.set_xlim(pd.Timestamp("2017-10-01"), pd.Timestamp("2027-01-01"))
    ax.set_title("Severe cryptanalytic events against PQ candidates, 2017–2026 (black: human-found; red: AI-assisted)", fontsize=9)
    ax.grid(axis="x", alpha=.3)
    save(fig, "fig1_timeline")


def fig_india():
    p = os.path.join(OUT, "india_hosts.csv")
    if not os.path.exists(p):
        return
    H = pd.read_csv(p)
    R = H[H["status"].isin(["PQ", "TLS1.3_classical", "TLS1.2_only"])].copy()
    R["pq"] = (R["status"] == "PQ").astype(float)
    order_cls = ["CDN/cloud", "unknown", "self (own AS)", "Indian DC/hosting"]
    fig, axes = plt.subplots(2, 1, figsize=(5.4, 8.2), gridspec_kw={"height_ratios": [1, 1.45]})
    # top: sector x hosting class (stacked vertically so the figure fits one column)
    g = R.groupby(["sector", "provider_class"])["pq"].agg(["mean", "size"]).reset_index()
    piv = g.pivot(index="sector", columns="provider_class", values="mean").reindex(columns=order_cls)
    piv.plot.bar(ax=axes[0], width=0.8, color=["#1f77b4", "#aaa", "#ff7f0e", "#d62728"])
    axes[0].set_ylabel("share of reachable hosts with PQ key exchange")
    axes[0].set_xlabel("")
    axes[0].set_title("India, 2026-12-07: by sector and hosting class", fontsize=9)
    axes[0].legend(fontsize=6.5, title="hosting", title_fontsize=7)
    axes[0].tick_params(axis="x", rotation=0, labelsize=8)
    axes[0].grid(axis="y", alpha=.3)
    # right: sub-category ranking
    g2 = R.groupby("category")["pq"].agg(["mean", "size"])
    g2 = g2[g2["size"] >= 20].sort_values("mean", kind="stable")
    axes[1].barh(g2.index, g2["mean"], color="#444")
    for i, (m, n) in enumerate(zip(g2["mean"], g2["size"])):
        axes[1].text(m + 0.01, i, f"n={n}", va="center", fontsize=6.5)
    axes[1].set_xlabel("share of reachable hosts with PQ key exchange")
    axes[1].set_title("by sub-category (n >= 20)", fontsize=9)
    axes[1].set_xlim(0, 1.12)
    axes[1].tick_params(axis="y", labelsize=7)
    axes[1].grid(axis="x", alpha=.3)
    save(fig, "fig8_india")


def fig_diversity():
    """Revised common-mode figure (2026-12-07): reads diversity_robust.json. For each directed pairing, the share of A's
    assumption-level breaks whose technique also broke >= 2 schemes in B, under coding C1 (decryption failures
    assumption-level) and C2 (decryption failures design-level), with joint scheme-cluster bootstrap CIs; diamonds mark
    the +/-1-year co-failure version."""
    p = os.path.join(OUT, "diversity_robust.json")
    if not os.path.exists(p):
        return
    R = json.load(open(p))
    dirs = [("lattice", "code", "AB"), ("lattice", "code", "BA"), ("lattice", "multivariate", "AB"), ("lattice", "multivariate", "BA"),
            ("lattice", "hash", "AB"), ("lattice", "isogeny", "AB"), ("lattice", "symmetric", "AB"), ("code", "multivariate", "AB")]
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    labels = []
    for i, (a_, b_, d) in enumerate(dirs):
        src, dst = (a_, b_) if d == "AB" else (b_, a_)
        labels.append(f"{src}→{dst}")
        for j, (cod, col) in enumerate([("C1", "#9e9e9e"), ("C2", "#1f4e9e")]):
            r = R[f"{cod}|{a_}+{b_}"]
            v = r["rho_any_AB"] if d == "AB" else r["rho_any_BA"]
            ci = r["ci_any_AB"] if d == "AB" else r["ci_any_BA"]
            w = r["rho_win_AB"] if d == "AB" else r["rho_win_BA"]
            y = i + (j - 0.5) * 0.36
            ax.barh(y, v, height=0.34, color=col, label=("C1: decryption failures = attack on the math" if cod == "C1" else
                                                         "C2: decryption failures = parameter mistake") if i == 0 else None)
            if ci:
                ax.plot(ci, [y, y], color="#444", lw=0.9)
            ax.plot([w], [y], marker="D", ms=3.5, color="#d62728", label="co-failure within ±1 year" if (i == 0 and j == 0) else None)
    ax.set_yticks(range(len(dirs)))
    ax.set_yticklabels(labels, fontsize=8)
    ax.invert_yaxis()
    ax.set_xlim(0, 1)
    ax.set_xlabel("share of A's assumption-level breaks whose technique\nalso broke ≥ 2 schemes in B (95% scheme-cluster bootstrap)")
    ax.set_title("Known-technique common mode between post-quantum families", fontsize=9)
    ax.legend(fontsize=7, loc="lower right")
    ax.grid(axis="x", alpha=.3)
    save(fig, "fig9_diversity")


def fig_predict():
    import re
    p = os.path.join(OUT, "predict_breaks.md")
    if not os.path.exists(p):
        return
    txt = open(p).read()
    # pull the primary 365d table and the pre-AI 365d table
    def auc(block, model):
        for line in block.splitlines():
            if line.strip().startswith(f"| {model}"):
                c = [x.strip() for x in line.strip("|").split("|")]
                return float(c[3]), float(c[4]), float(c[5])
        return None
    blocks = {
        "2017+KpqC → 2023 sigs\n(365 d, n=39)": txt.split("test 2023+ (ADDSIG+NGCC), outcome = severe within 365 days")[1].split("##")[0],
        "2017 → 2023 sigs\n(365 d, pre-AI, n=39)": txt.split("test ADDSIG 2023 (pre-AI era only), outcome = severe within 365 days")[1].split("##")[0],
        "2017+KpqC → 2023+NGCC\n(78 d, n=125)": txt.split("test 2023+ (ADDSIG+NGCC), outcome = severe within 78 days")[1].split("##")[0],
        "→ NGCC\n(78 d, n=84)": txt.split("test NGCC, outcome = severe within 78 days")[1].split("##")[0],
    }
    models = [("family-only baseline", "#bbb", "family only"), ("family-only", "#bbb", "family only"),
              ("logistic, hard features only", "#1f77b4", "hard features"), ("logistic hard", "#1f77b4", "hard features"),
              ("logistic, all features", "#d62728", "all features")]
    fig, ax = plt.subplots(figsize=(7.5, 4))
    labels = list(blocks)  # test sets: only cohorts fully observed for the window (fixed 2026-12-07)
    x = np.arange(len(labels))
    seen = {}
    bars = {"family only": [], "hard features": [], "all features": []}
    errs = {"family only": [], "hard features": [], "all features": []}
    for lab, block in blocks.items():
        got = {}
        for m, col, disp in models:
            r = auc(block, m)
            if r and disp not in got:
                got[disp] = r
        for disp in ["family only", "hard features", "all features"]:
            r = got.get(disp)
            bars[disp].append(r[0] if r else np.nan)
            errs[disp].append([(r[0] - r[1]) if r else 0, (r[2] - r[0]) if r else 0])
    w = 0.26
    for i, (disp, col) in enumerate([("family only", "#bbb"), ("hard features", "#1f77b4"), ("all features", "#d62728")]):
        e = np.clip(np.array(errs[disp]).T, 0, None) if errs[disp] else None
        ax.bar(x + (i - 1) * w, bars[disp], w, label=disp, color=col,
               yerr=e, capsize=3, error_kw={"ecolor": "#666", "lw": 0.8})
    ax.axhline(0.5, color="#000", lw=0.6, ls=":")
    ax.axhline(0.7, color="#2ca02c", lw=0.8, ls="--")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8)
    ax.set_ylabel("test-set AUC (bootstrap 95% CI)")
    ax.set_ylim(0.4, 1.0)
    ax.set_title("Predicting which candidates get broken, from submission-time features", fontsize=9)
    ax.legend(fontsize=8)
    ax.grid(axis="y", alpha=.3)
    save(fig, "fig10_predict")


if __name__ == "__main__":
    for f in [fig_predict, fig_diversity, fig_india, fig_timeline, fig_km_cohort, fig_km_family, fig_hazard_bars, fig_quantum_frontier, fig_mosca, fig_estimator]:
        try:
            f()
            print("ok", f.__name__)
        except Exception as e:
            print("FAIL", f.__name__, e)
