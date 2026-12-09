#!/usr/bin/env python3
"""Summarize a pqscan JSONL file: PQ support by country x category, and by hosting provider."""
import json, sys
from collections import Counter, defaultdict

CDN_RULES = [  # (substring in AS name or header value, label)
    ("CLOUDFLARE", "Cloudflare"), ("AKAMAI", "Akamai"), ("GOOGLE", "Google"),
    ("AMAZON", "AWS"), ("MICROSOFT", "Azure/Microsoft"), ("FASTLY", "Fastly"),
    ("INCAPSULA", "Imperva"), ("IMPERVA", "Imperva"), ("EDGECAST", "Edgio"),
    ("LIMELIGHT", "Edgio"), ("TATA COMMUNICATIONS", "Tata Comm"), ("CDNETWORKS", "CDNetworks"),
    ("NIC-", "NIC (Govt of India)"), ("NATIONAL INFORMATICS", "NIC (Govt of India)"),
    ("RELIANCE", "Jio/Reliance"), ("BHARTI", "Airtel"), ("SIFY", "Sify"),
    ("CTRLS", "CtrlS"), ("YOTTA", "Yotta"), ("APPLE", "Apple"), ("GITHUB", "GitHub"),
    ("WIKIMEDIA", "Wikimedia"), ("ORACLE", "Oracle"), ("DIGITALOCEAN", "DigitalOcean"),
]


def provider(r):
    name = ((r.get("asn") or {}).get("as_name") or "").upper()
    for k, lab in CDN_RULES:
        if k in name:
            return lab
    h = (r.get("http") or {}).get("headers", {})
    if "cf-ray" in h:
        return "Cloudflare"
    if "x-amz-cf-id" in h:
        return "AWS"
    if "x-iinfo" in h:
        return "Imperva"
    if "akamai" in json.dumps(h).lower():
        return "Akamai"
    return "Other/self: " + (name[:30] if name else "?")


def status(r):
    if r.get("dns_error"):
        return "dns_fail"
    p = r.get("probes", {})
    bl = p.get("browser_like", {})
    if not bl.get("ok") and not p.get("tls13", {}).get("ok"):
        return "unreachable"
    if p.get("pq_only", {}).get("ok") or "MLKEM" in str(bl.get("group", "")):
        return "PQ"
    if p.get("tls13", {}).get("ok") or bl.get("version") == "TLSv1.3":
        return "TLS1.3_classical"
    return "TLS1.2_only"


def main(path):
    rows = [json.loads(l) for l in open(path)]
    by = defaultdict(Counter)
    prov = defaultdict(Counter)
    certs = Counter()
    for r in rows:
        s = status(r)
        by[(r.get("country"), r.get("category"))][s] += 1
        by[(r.get("country"), "ALL")][s] += 1
        if s not in ("dns_fail", "unreachable"):
            prov[provider(r)][s] += 1
        c = r.get("cert") or {}
        if c:
            certs[f"{c.get('pubkey_alg')} {c.get('pubkey_bits')} / {c.get('sig_alg')}"] += 1
    cols = ["PQ", "TLS1.3_classical", "TLS1.2_only", "unreachable", "dns_fail"]
    print(f"{'country/category':32s}" + "".join(f"{c:>18s}" for c in cols) + "   PQ% (reachable)")
    for k in sorted(by, key=lambda x: (x[0] or "", x[1] != "ALL", x[1])):
        c = by[k]
        reach = c["PQ"] + c["TLS1.3_classical"] + c["TLS1.2_only"]
        pct = f"{100*c['PQ']/reach:5.1f}%" if reach else "  n/a"
        print(f"{str(k[0])+' / '+k[1]:32s}" + "".join(f"{c[x]:>18d}" for x in cols) + f"   {pct}")
    print("\nBy hosting provider (reachable hosts):")
    for p, c in sorted(prov.items(), key=lambda x: -sum(x[1].values())):
        n = sum(c.values())
        print(f"  {p:45s} n={n:3d}  PQ={c['PQ']:3d}  TLS1.3={c['TLS1.3_classical']:3d}  TLS1.2only={c['TLS1.2_only']:3d}")
    print("\nLeaf certificate algorithms:")
    for k, v in certs.most_common():
        print(f"  {v:3d}  {k}")
    print("\nPer-host:")
    for r in sorted(rows, key=lambda r: (r.get("country", ""), r.get("category", ""), r["host"])):
        bl = r.get("probes", {}).get("browser_like", {})
        print(f"  {r.get('country','?')} {r.get('category','?'):12s} {r['host']:38s} {status(r):17s} "
              f"{str(bl.get('group') or bl.get('error') or r.get('dns_error','')):22s} {provider(r)}")


if __name__ == "__main__":
    main(sys.argv[1])
