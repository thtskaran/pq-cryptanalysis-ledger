#!/usr/bin/env python3
"""Summarise the India scan: PQ key-exchange support by sector x host role x hosting provider, HTTP/3, SMTP,
certificates; writes analysis/out/india_summary.md and india_hosts.csv (per-host flat table)."""
import os, sys, json
import pandas as pd
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scanner"))
from summarize import provider, status  # noqa

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "analysis", "out")
SCAN = os.path.join(ROOT, "data", "scans", "2026-12-07-india")


def load(fn):
    """Prefer the ASN-backfilled copy if present; concatenate the delta scan if present."""
    out = []
    for base in [fn, fn.replace(".jsonl", "_delta.jsonl")]:
        for cand in [base.replace(".jsonl", "_asn.jsonl"), base]:
            pth = os.path.join(SCAN, cand)
            if os.path.exists(pth):
                out += [json.loads(l) for l in open(pth)]
                break
    return out


def prov(r):
    a = r.get("asn") or {}
    return a.get("provider") or provider(r)


def prov_class(r):
    a = r.get("asn") or {}
    return a.get("provider_class") or "unknown"


def main():
    rows = []
    for r in load("https.jsonl"):
        p = r.get("probes", {})
        bl = p.get("browser_like", {})
        c = r.get("cert") or {}
        h3 = r.get("http3") or {}
        rows.append({"host": r["host"], "category": r.get("category", ""), "sector": r.get("category", "").split("/")[0],
                     "entity": r.get("entity", ""), "role": r.get("host_role", ""), "status": status(r),
                     "provider": prov(r), "provider_class": prov_class(r),
                     "group": bl.get("group", ""), "version": bl.get("version", ""),
                     "pq_x25519": p.get("pq_only", {}).get("ok", False), "pq_p256": p.get("pq_p256", {}).get("ok", False),
                     "pq_pure": p.get("mlkem_pure", {}).get("ok", False),
                     "h3": h3.get("h3_classical"), "h3_pq": h3.get("h3_pq_only"),
                     "cert_alg": f"{c.get('pubkey_alg', '')} {c.get('pubkey_bits', '')}".strip(), "cert_sig": c.get("sig_alg", ""),
                     "asn": (r.get("asn") or {}).get("as_name", "")})
    H = pd.DataFrame(rows)
    H.to_csv(os.path.join(OUT, "india_hosts.csv"), index=False)
    R = H[H["status"].isin(["PQ", "TLS1.3_classical", "TLS1.2_only"])].copy()
    R["pq"] = R["status"] == "PQ"
    md = [f"# India scan summary (2026-12-07)\n\nTargets {len(H)}; reachable {len(R)} ({len(R)/max(len(H),1):.0%}); "
          f"dns_fail {int((H['status']=='dns_fail').sum())}; unreachable {int((H['status']=='unreachable').sum())}.\n"]

    def tab(by, title):
        g = R.groupby(by).agg(n=("pq", "size"), pq=("pq", "sum"), tls12_only=("status", lambda s: (s == "TLS1.2_only").sum()))
        g["pq_pct"] = (100 * g["pq"] / g["n"]).round(1)
        g["tls12_pct"] = (100 * g["tls12_only"] / g["n"]).round(1)
        md.append(f"## {title}\n" + g.sort_values("pq_pct").to_markdown() + "\n")
        return g

    tab("sector", "By sector")
    tab("category", "By sub-category")
    tab("role", "By host role (homepage vs transactional)")
    tab(["sector", "role"], "By sector x role")
    tab("provider_class", "By hosting class")
    tab(["sector", "provider_class"], "By sector x hosting class")
    g = tab("provider", "By provider")
    # entity-level: share of entities with >=1 PQ host and with ALL reachable hosts PQ
    E = R.groupby(["sector", "entity"]).agg(n=("pq", "size"), any_pq=("pq", "any"), all_pq=("pq", "all"))
    es = E.groupby("sector").agg(entities=("n", "size"), any_pq=("any_pq", "mean"), all_pq=("all_pq", "mean")).round(3)
    md.append("## Entity level (share of entities with >=1 PQ host / with all hosts PQ)\n" + es.to_markdown() + "\n")
    # unit-of-analysis reconciliation
    md.append("## Unit-of-analysis reconciliation\n")
    md.append(f"- hosts PQ: {R['pq'].mean():.1%}; homepages PQ: {R[R.role=='homepage']['pq'].mean():.1%}; "
              f"transactional (netbanking/api/upi/mobile) PQ: {R[R.role.isin(['netbanking','api','upi','mobile-backend'])]['pq'].mean():.1%}; "
              f"entities with >=1 PQ host: {E['any_pq'].mean():.1%}; entities fully PQ: {E['all_pq'].mean():.1%}\n")
    md.append(f"- HTTP/3 offered: {R['h3'].fillna(False).astype(bool).mean():.1%} of reachable hosts; of those, PQ over QUIC: "
              f"{R[R['h3'].fillna(False).astype(bool)]['h3_pq'].fillna(False).astype(bool).mean():.1%}\n")
    md.append(f"- FIPS-style SecP256r1MLKEM768 accepted: {R['pq_p256'].mean():.1%}; pure ML-KEM-768: {R['pq_pure'].mean():.1%}\n")
    md.append("## Leaf certificates\n" + R["cert_alg"].value_counts().head(8).to_markdown() + "\n")
    # MX
    mx = load("mx.jsonl")
    if mx:
        m = []
        for r in mx:
            p = r.get("probes", {})
            ok_c = p.get("smtp_classical", {}).get("ok", False)
            ok_pq = p.get("smtp_pq_only", {}).get("ok", False)
            m.append({"host": r["host"], "entity": r.get("entity"), "category": r.get("category", ""), "reachable": ok_c or ok_pq, "pq": ok_pq,
                      "provider": prov(r), "provider_class": prov_class(r)})
        M = pd.DataFrame(m)
        Mr = M[M.reachable]
        md.append(f"## Mail (SMTP STARTTLS on MX hosts)\nMX hosts {len(M)}; STARTTLS reachable {len(Mr)}; PQ {Mr['pq'].mean():.1%} of reachable.\n")
        md.append(Mr.groupby("provider").agg(n=("pq", "size"), pq=("pq", "sum")).sort_values("n", ascending=False).head(12).to_markdown() + "\n")
        md.append(Mr.groupby("provider_class").agg(n=("pq", "size"), pq=("pq", "sum")).to_markdown() + "\n")
        M.to_csv(os.path.join(OUT, "india_mx.csv"), index=False)
    open(os.path.join(OUT, "india_summary.md"), "w").write("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
