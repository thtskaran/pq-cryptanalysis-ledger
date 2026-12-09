#!/usr/bin/env python3
"""Backfill ASN/provider attribution into scan JSONL files from a Team Cymru bulk/DNS map, and classify
providers. Writes <file>_asn.jsonl next to each input. Usage: asn_backfill.py MAP.txt file1.jsonl [file2...]"""
import json, re, sys

CLASSES = [  # (regex on AS name, provider label, class)
    (r"CLOUDFLARE", "Cloudflare", "CDN/cloud"), (r"AKAMAI|LINODE", "Akamai", "CDN/cloud"),
    (r"AMAZON", "AWS", "CDN/cloud"), (r"GOOGLE", "Google", "CDN/cloud"), (r"MICROSOFT", "Azure", "CDN/cloud"),
    (r"FASTLY", "Fastly", "CDN/cloud"), (r"INCAPSULA|IMPERVA", "Imperva", "CDN/cloud"),
    (r"EDGECAST|EDGIO|LIMELIGHT", "Edgio", "CDN/cloud"), (r"CDNETWORKS", "CDNetworks", "CDN/cloud"),
    (r"ORACLE", "Oracle Cloud", "CDN/cloud"), (r"DIGITALOCEAN", "DigitalOcean", "CDN/cloud"),
    (r"OVH", "OVH", "CDN/cloud"), (r"HETZNER", "Hetzner", "CDN/cloud"), (r"ALIBABA|ALIYUN", "Alibaba", "CDN/cloud"),
    (r"SALESFORCE", "Salesforce", "CDN/cloud"), (r"ZSCALER", "Zscaler", "CDN/cloud"), (r"RADWARE", "Radware", "CDN/cloud"),
    (r"F5 ", "F5 Cloud", "CDN/cloud"), (r"GODADDY", "GoDaddy", "CDN/cloud"), (r"SUCURI", "Sucuri", "CDN/cloud"),
    (r"WIX", "Wix", "CDN/cloud"), (r"SQUARESPACE", "Squarespace", "CDN/cloud"), (r"HUBSPOT", "HubSpot", "CDN/cloud"),
    (r"NIC-|NATIONAL INFORMATICS|NICNET", "NIC (Govt of India)", "Indian DC/hosting"),
    (r"SIFY", "Sify", "Indian DC/hosting"), (r"TATA COMM|TATACOMM", "Tata Communications", "Indian DC/hosting"),
    (r"CTRLS", "CtrlS", "Indian DC/hosting"), (r"YOTTA", "Yotta", "Indian DC/hosting"), (r"NXTGEN", "NxtGen", "Indian DC/hosting"),
    (r"RELIANCE|JIO", "Jio/Reliance", "Indian DC/hosting"), (r"BHARTI|AIRTEL", "Airtel", "Indian DC/hosting"),
    (r"NETMAGIC|NTT", "Netmagic/NTT", "Indian DC/hosting"), (r"WEBWERKS|WEB WERKS", "Web Werks", "Indian DC/hosting"),
    (r"CYFUTURE", "Cyfuture", "Indian DC/hosting"), (r"ESDS", "ESDS", "Indian DC/hosting"), (r"ISHAN", "Ishan", "Indian DC/hosting"),
    (r"RAILTEL", "RailTel", "Indian DC/hosting"), (r"BSNL|MTNL", "BSNL/MTNL", "Indian DC/hosting"), (r"VODAFONE|VIL-AS|IDEA", "Vi", "Indian DC/hosting"),
    (r"STPI", "STPI", "Indian DC/hosting"), (r"ERNET", "ERNET", "Indian DC/hosting"), (r"HOSTINGER|BIGROCK|HOSTGATOR|ENDURANCE|BLUEHOST|A2HOSTING|SERVERSPACE", "shared hosting", "CDN/cloud"),
]


def classify(name):
    up = (name or "").upper()
    for pat, lab, cls in CLASSES:
        if re.search(pat, up):
            return lab, cls
    if not up:
        return "unknown", "unknown"
    return f"own AS: {name[:40]}", "self (own AS)"


def main():
    mp = {}
    for line in open(sys.argv[1]):
        if "|" not in line or line.startswith("Bulk"):
            continue
        p = [x.strip() for x in line.split("|")]
        if len(p) >= 7 and p[0] != "NA":
            mp[p[1]] = {"asn": int(p[0]), "prefix": p[2], "cc": p[3], "as_name": p[6]}
    for fn in sys.argv[2:]:
        out = fn.replace(".jsonl", "_asn.jsonl")
        n = hit = 0
        with open(out, "w") as fo:
            for line in open(fn):
                r = json.loads(line)
                n += 1
                v4 = [a for a in r.get("dns", []) if ":" not in a]
                a = mp.get(v4[0]) if v4 else None
                if a:
                    hit += 1
                    r["asn"] = dict(a)
                    r["asn"]["provider"], r["asn"]["provider_class"] = classify(a["as_name"])
                    # header hints override self-hosting if a CDN is clearly in front
                    h = (r.get("http") or {}).get("headers", {})
                    if "cf-ray" in h:
                        r["asn"]["provider"], r["asn"]["provider_class"] = "Cloudflare", "CDN/cloud"
                    elif "x-amz-cf-id" in h:
                        r["asn"]["provider"], r["asn"]["provider_class"] = "AWS", "CDN/cloud"
                    elif "x-iinfo" in h:
                        r["asn"]["provider"], r["asn"]["provider_class"] = "Imperva", "CDN/cloud"
                    elif "akamai" in json.dumps(h).lower():
                        r["asn"]["provider"], r["asn"]["provider_class"] = "Akamai", "CDN/cloud"
                else:
                    r["asn"] = {"provider": "unknown", "provider_class": "unknown"} if v4 else None
                fo.write(json.dumps(r) + "\n")
        print(fn, "records", n, "asn attributed", hit)


if __name__ == "__main__":
    main()
