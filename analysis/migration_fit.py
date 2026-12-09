#!/usr/bin/env python3
"""Fit logistic adoption curves to published + our own PQ adoption time series, and turn them into
Y_sector distributions (years from 2027-01-01 until a sector's deployment reaches the data-recording
endpoint) for the Monte Carlo.

Interpretation of Y for a *sector*: the time at which a randomly chosen endpoint in the sector gets PQ.
If adoption fraction is A(t) (logistic), then Y has CDF A(t) (shifted to t=0 at 2027-01-01, truncated).
We fit the logistic rate k from series with >= 3 points, and set each sector's midpoint from its
measured level at the latest observation, assuming the fitted k (sensitivity: k/2 and 2k).

Outputs analysis/out/migration_fit.json with Y_sector as (median_years, sigma) lognormal approximations
plus the raw logistic parameters, and migration_fit.md.
"""
import os, json
import numpy as np, pandas as pd
from scipy.optimize import curve_fit

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "analysis", "out")
os.makedirs(OUT, exist_ok=True)
T0 = pd.Timestamp("2027-01-01")


def logistic(t, k, t_mid, L=1.0):
    return L / (1 + np.exp(-k * (t - t_mid)))


def years(d):
    return (pd.to_datetime(d) - T0).dt.days / 365.25


# Current PQ share per sector = MEASURED host-level share of reachable hosts in the FINAL 2026-12-07 India scan
# (analysis/out/india_summary.md, 3,399 targets / 2,405 reachable), except global_bank (top-100-banks report).
# Rates: provider-driven (CDN/cloud) hosts move at the web's logistic rate k; banks/fintech at k/div_mid; sectors whose
# hosts need an operator stack upgrade (government, PSU banks, own-AS / Indian-DC hosting) at k/div_slow. The divisors
# are ASSUMPTIONS (no data here measures them); the sensitivity table varies div_slow over 2, 3, 5.
LEVELS = {
    "cdn_fronted_web": (0.706, "fast"),      # CDN/cloud hosting class, 1,076 / 1,525
    "india_fintech_pa": (0.583, "mid"),      # payment aggregators
    "india_private_bank": (0.472, "mid"),
    "global_bank": (0.61, "mid"),            # external: top-100 banks report
    "india_gov_central": (0.222, "slow"),
    "india_psu_bank": (0.148, "slow"),       # 16 / 108
    "india_self_hosted": (0.072, "slow"),    # own AS + Indian DC: (41 + 8) / (355 + 328)
    "india_gov_state": (0.062, "slow"),      # 7 / 112
}


def sector_levels(k_web, div_mid=2.0, div_slow=3.0):
    kk = {"fast": k_web, "mid": k_web / div_mid, "slow": k_web / div_slow}
    return {s: (lv, kk[c]) for s, (lv, c) in LEVELS.items()}


def sector_Y(sectors):
    Y = {}
    t_now = years(pd.Series(["2026-12-07"]))[0]
    for s, (A0, k) in sectors.items():
        tm = t_now - np.log(A0 / (1 - A0)) / k          # logistic midpoint
        # Y: time (>=0) until a random not-yet-migrated endpoint migrates. CDF = (A(t)-A0)/(1-A0).
        ts = np.linspace(0, 40, 4001)
        cdf = np.clip((logistic(ts, k, tm) - A0) / (1 - A0), 0, 1)
        med = float(np.interp(0.5, cdf, ts))
        q25, q75 = float(np.interp(0.25, cdf, ts)), float(np.interp(0.75, cdf, ts))
        sigma = float(max((np.log(max(q75, 1e-3)) - np.log(max(q25, 1e-3))) / 1.349, 0.1))
        Y[s] = (round(max(med, 0.05), 2), round(sigma, 2))
    return Y


def main():
    df = pd.read_csv(os.path.join(ROOT, "data", "adoption", "published_adoption.csv"))
    df["t"] = years(df["date"])
    md = ["# Migration-curve fits\n"]
    ks = {}
    for pop, d in df.groupby("population"):
        if len(d) < 3:
            continue
        try:
            (k, tm), _ = curve_fit(lambda t, k, tm: logistic(t, k, tm), d["t"], d["value_pct"] / 100, p0=[1.0, 0.0],
                                   bounds=([0.05, -10], [10, 20]))
            ks[pop] = (k, tm)
            md.append(f"- {pop}: k={k:.2f}/yr, midpoint={T0.year + tm:.1f}, n={len(d)}")
        except Exception as e:
            md.append(f"- {pop}: fit failed ({e})")
    # pooled rate: median k of fitted series (the web adopts at this pace when a provider flips a default)
    k_web = float(np.median([v[0] for v in ks.values()])) if ks else 1.0
    md.append(f"\nPooled logistic rate k = {k_web:.2f}/yr (median of fitted series)\n")

    # sector levels (latest observation) -> implied midpoint under rate k_sector.
    # Self-hosted / regulated sectors move slower than CDN-fronted web: we use k_web for CDN-fronted,
    # and k_web/3 for sectors where PQ requires an operator stack upgrade (our scan shows 0% on own networks).
    # Current PQ share per sector = MEASURED host-level share from our 2026-12-07 India scan (analysis/out/india_summary.md),
    # except cdn_fronted_web (our CDN/cloud-hosted hosts) and global_bank (top-100-banks report, >=1 PQ host).
    # Rate k: provider-driven (CDN-fronted) sectors move at the web's logistic rate; sectors whose hosts sit in Indian
    # data centres or own ASes need an operator stack upgrade and are assumed to move at k/3 (sensitivity: k/2, k/5).
    sectors = sector_levels(k_web)
    Y = sector_Y(sectors)
    md.append("| sector | level now | k | Y median (yrs, from 2027) | sigma |")
    md.append("|---|---|---|---|---|")
    for s, (A0, k) in sectors.items():
        md.append(f"| {s} | {A0:.3f} | {k:.2f} | {Y[s][0]:.1f} | {Y[s][1]:.2f} |")
    md.append("\nSensitivity of median Y to the assumed slow-sector rate (k/2 for mid sectors kept):\n")
    md.append("| sector | k/2 | k/3 (main) | k/5 |\n|---|---|---|---|")
    alt = {d: sector_Y(sector_levels(k_web, div_slow=d)) for d in (2, 3, 5)}
    for s in sectors:
        md.append(f"| {s} | {alt[2][s][0]:.1f} | {alt[3][s][0]:.1f} | {alt[5][s][0]:.1f} |")
    json.dump({"Y_sector": Y, "logistic_fits": ks, "k_web": k_web}, open(os.path.join(OUT, "migration_fit.json"), "w"), indent=1)
    open(os.path.join(OUT, "migration_fit.md"), "w").write("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
