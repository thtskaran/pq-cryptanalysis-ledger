#!/usr/bin/env python3
"""Quantum clock: turn the resource-estimate dataset + hardware milestones into Z_q scenarios.

Scenario A (expert-anchored): Global Risk Institute 2025 survey style anchors (P(CRQC<10y), P(<20y)).
Scenario B (trend-extrapolated): fit log(physical qubits required for RSA-2048) ~ year (requirement curve)
  and log(largest demonstrated device with <1% 2q error) ~ year (capability curve); crossing year +
  uncertainty from residuals gives Z_q. Both curves are crude; we report them as scenarios, not forecasts.

Writes analysis/out/quantum_fit.json (zq_p10, zq_p20 for the chosen scenario) and quantum_fit.md with
all scenarios; the MC's sensitivity table uses all of them.
"""
import os, json
import numpy as np, pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "analysis", "out")
os.makedirs(OUT, exist_ok=True)


def num(x):
    try:
        return float(str(x).replace(",", "").split()[0])
    except Exception:
        return np.nan


def main():
    md = ["# Quantum clock scenarios\n"]
    scen = {"expert_GRI2025_mid": {"zq_p10": 0.35, "zq_p20": 0.75},
            "expert_optimistic": {"zq_p10": 0.15, "zq_p20": 0.50},
            "expert_pessimistic": {"zq_p10": 0.50, "zq_p20": 0.90}}
    p = os.path.join(ROOT, "data", "quantum", "rsa2048_frontier.csv")
    if os.path.exists(p):
        from scipy.stats import norm
        R = pd.read_csv(p)
        R["year"] = pd.to_datetime(R["date"]).dt.year + pd.to_datetime(R["date"]).dt.dayofyear / 365.25
        comp = R[R["comparable"] == "yes"].sort_values("year", kind="stable")
        comp["frontier"] = comp["physical_qubits"].cummin()
        md.append("## RSA-2048 physical-qubit requirement (comparable: surface/QLDPC, p=1e-3, 1 us, <= ~1 week)\n" +
                  comp[["date", "authors", "physical_qubits", "frontier", "runtime"]].to_markdown(index=False) + "\n")
        a1, b1 = np.polyfit(comp["year"], np.log10(comp["frontier"]), 1)
        r1 = np.std(np.log10(comp["frontier"]) - (a1 * comp["year"] + b1))
        md.append(f"\nRequirement frontier slope: {a1:+.3f} log10/yr ({10**(-a1):.2f}x fewer qubits per year; "
                  f"halving every {np.log10(2)/-a1:.1f} yr). Residual sd {r1:.2f} dex.\n")
        # Capability: no clean series exists (devices with sub-1% 2q error: ~50-100 qubits 2019-2025; neutral-atom
        # arrays of thousands of atoms without full gate sets). We use explicit scenarios for the error-corrected
        # qubit count C(t) = C0 * 2^((t - 2026)/T_double), C0 = 100 (Willow/Helios class, 2026), and ask when C(t)
        # reaches the extrapolated requirement, with the requirement frozen at its 2026 value as a conservative
        # alternative (algorithms stop improving).
        for label, C0, Tdbl in [("cap_double_2y", 100, 2.0), ("cap_double_1y", 100, 1.0), ("cap_double_3y", 100, 3.0)]:
            for req_mode in ["req_trend", "req_frozen"]:
                yrs = np.arange(2026, 2080, 0.05)
                cap = np.log10(C0) + (yrs - 2026) / Tdbl * np.log10(2)
                req = (a1 * yrs + b1) if req_mode == "req_trend" else np.full_like(yrs, np.log10(comp["frontier"].iloc[-1]))
                req = np.maximum(req, np.log10(2000))  # floor: can't go below ~2k physical qubits (logical count ~1.4k)
                idx = np.argmax(cap >= req)
                cross = yrs[idx] if cap[idx] >= req[idx] else np.inf
                sd = 3.0  # years; judgmental spread
                key = f"trend_{label}_{req_mode}"
                scen[key] = {"zq_p10": float(norm.cdf((2037 - cross) / sd)), "zq_p20": float(norm.cdf((2047 - cross) / sd)),
                             "crossing_year": float(cross)}
                md.append(f"- {key}: crossing {cross:.1f}")
        md.append("\nCaveat: qubit counts ignore error rates, connectivity and runtime; a crossing is necessary, not "
                  "sufficient. These are scenarios for the sensitivity table, not forecasts.\n")
    md.append("## Scenarios (P(CRQC within 10y of 2027), within 20y)\n")
    for k, v in scen.items():
        md.append(f"- {k}: p10={v['zq_p10']:.2f}, p20={v['zq_p20']:.2f}")
    json.dump({**scen["expert_GRI2025_mid"], "scenarios": scen}, open(os.path.join(OUT, "quantum_fit.json"), "w"), indent=1)
    open(os.path.join(OUT, "quantum_fit.md"), "w").write("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
