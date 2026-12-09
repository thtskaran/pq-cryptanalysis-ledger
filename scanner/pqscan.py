#!/usr/bin/env python3
"""pqscan: measure post-quantum TLS readiness of HTTPS endpoints.

For each hostname this script runs several TLS probes with the system OpenSSL
(3.5+ is needed for ML-KEM hybrids) and records:

  * dns           - resolved IPv4/IPv6 addresses
  * asn           - origin ASN and AS name for the first IPv4 (Team Cymru DNS)
  * browser_like  - handshake offering X25519MLKEM768, X25519, P-256 and P-384
                    (roughly what Chrome/Firefox send in 2026); the negotiated
                    group is what a modern browser actually gets
  * pq_only       - handshake offering ONLY X25519MLKEM768; success means the
                    server supports it
  * pq_p256       - offering ONLY SecP256r1MLKEM768 (the FIPS-friendly hybrid)
  * mlkem_pure    - offering ONLY pure ML-KEM-768 (no classical component)
  * tls13         - TLS 1.3 with classical groups only
  * cert          - leaf key type and size, signature algorithm, issuer, expiry
  * http          - Server header plus CDN/WAF fingerprint headers

Output: one JSON object per host (JSONL).

Usage: python3 pqscan.py targets.csv out.jsonl [--workers 8]
  targets.csv needs the columns: host,category,entity  (extra columns are kept)

Etiquette: every probe is one ordinary TLS handshake, like a browser visit.
Hosts are scanned at low concurrency and no host is ever retried in a loop.
"""
import argparse, csv, json, re, socket, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

TIMEOUT = 12
BROWSER_GROUPS = "X25519MLKEM768:X25519:secp256r1:secp384r1"
PROBES = {
    "browser_like": ["-groups", BROWSER_GROUPS],
    "pq_only": ["-tls1_3", "-groups", "X25519MLKEM768"],
    "pq_p256": ["-tls1_3", "-groups", "SecP256r1MLKEM768"],
    "mlkem_pure": ["-tls1_3", "-groups", "MLKEM768"],
    "tls13": ["-tls1_3", "-groups", "X25519:secp256r1:secp384r1"],
}
CDN_HEADERS = ["server", "cf-ray", "x-akamai-transformed", "akamai-grn", "x-amz-cf-id",
               "x-azure-ref", "x-fastly-request-id", "x-served-by", "x-cache", "via",
               "x-cdn", "x-iinfo", "x-sucuri-id", "x-edge-location", "x-msedge-ref",
               "x-goog-hash", "alt-svc", "strict-transport-security"]


def run(cmd, stdin="", timeout=TIMEOUT):
    try:
        p = subprocess.run(cmd, input=stdin, capture_output=True, text=True, timeout=timeout)
        return p.returncode, p.stdout + p.stderr
    except subprocess.TimeoutExpired:
        return -1, "TIMEOUT"
    except Exception as e:  # noqa
        return -2, f"ERR {e}"


def s_client(host, extra, port=443, showcerts=False):
    cmd = ["openssl", "s_client", "-connect", f"{host}:{port}", "-servername", host] + extra
    if showcerts:
        cmd.append("-showcerts")
    return run(cmd, stdin="")


def parse_handshake(out):
    r = {"ok": False}
    if out == "TIMEOUT":
        r["error"] = "timeout"
        return r
    m = re.search(r"New, (TLSv[\d.]+|SSLv3), Cipher is (\S+)", out)
    if m and m.group(2) != "(NONE)":
        r["ok"] = True
        r["version"], r["cipher"] = m.group(1), m.group(2)
    m = re.search(r"Protocol\s*:\s*(TLSv[\d.]+)", out)
    if m:
        r["version"] = m.group(1)
    m = re.search(r"Negotiated TLS1\.3 group: (\S+)", out)
    if m and m.group(1) != "<NULL>":
        r["group"] = m.group(1)
    m = re.search(r"(?:Server|Peer) Temp Key: ([^\n]+)", out)
    if m:
        r["temp_key"] = m.group(1).strip()
        r.setdefault("group", r["temp_key"].split(",")[0])
    m = re.search(r"Peer signature type: (\S+)", out)
    if m:
        r["peer_sig_type"] = m.group(1)
    m = re.search(r"Peer signing digest: (\S+)", out)
    if m:
        r["peer_sig_digest"] = m.group(1)
    if not r["ok"]:
        m = re.search(r"(alert [a-z ]+|handshake failure|Connection refused|"
                      r"Name or service not known|no peer certificate|wrong version number|"
                      r"errno=\d+|unexpected eof)", out)
        r["error"] = m.group(1) if m else "unknown"
    return r


def cert_info(out):
    m = re.search(r"(-----BEGIN CERTIFICATE-----.+?-----END CERTIFICATE-----)", out, re.S)
    if not m:
        return None
    _, txt = run(["openssl", "x509", "-noout", "-text", "-nameopt", "oneline"], stdin=m.group(1))
    info = {}
    for key, pat in [("sig_alg", r"Signature Algorithm: (\S+)"),
                     ("pubkey_alg", r"Public Key Algorithm: (\S+)"),
                     ("pubkey_bits", r"Public-Key: \((\d+) bit\)"),
                     ("curve", r"NIST CURVE: (\S+)"),
                     ("issuer", r"Issuer: ([^\n]+)"),
                     ("not_after", r"Not After : ([^\n]+)")]:
        mm = re.search(pat, txt)
        if mm:
            info[key] = mm.group(1).strip()
    # count certs in chain
    info["chain_len"] = out.count("-----BEGIN CERTIFICATE-----")
    return info


def asn_lookup(ip):
    if ":" in ip:
        return None
    rev = ".".join(reversed(ip.split(".")))
    _, o = run(["dig", "+short", "TXT", f"{rev}.origin.asn.cymru.com"], timeout=8)
    m = re.search(r'"(\d+)[^|]*\|\s*([^|]+)\|\s*(\w*)', o)
    if not m:
        return None
    asn = m.group(1)
    _, n = run(["dig", "+short", "TXT", f"AS{asn}.asn.cymru.com"], timeout=8)
    nm = re.search(r'\|\s*([^|"]+)"\s*$', n.strip())
    return {"asn": int(asn), "prefix": m.group(2).strip(), "cc": m.group(3),
            "as_name": nm.group(1).strip() if nm else None}


def http_headers(host):
    code, out = run(["curl", "-sS", "-I", "-m", str(TIMEOUT), "--max-redirs", "0",
                     "-A", "Mozilla/5.0 (research scan; pq-tls readiness)", f"https://{host}/"])
    h = {}
    status = None
    for line in out.splitlines():
        if line.startswith("HTTP/"):
            status = line.split(" ", 2)[1] if len(line.split()) > 1 else None
        elif ":" in line:
            k, v = line.split(":", 1)
            k = k.strip().lower()
            if k in CDN_HEADERS or k == "location":
                h[k] = v.strip()[:200]
    return {"status": status, "headers": h}


def http3_probe(host):
    """HTTP/3 (QUIC) support, and whether QUIC accepts the PQ hybrid group. curl with ngtcp2 + OpenSSL 3.5."""
    r = {}
    for name, curves in [("h3_pq_only", "X25519MLKEM768"), ("h3_classical", "X25519:secp256r1")]:
        code, out = run(["curl", "-sS", "--http3-only", "--curves", curves, "-o", "/dev/null", "-m", "10",
                         "-A", "Mozilla/5.0 (research scan; pq-tls readiness)",
                         "-w", "%{http_version} %{exitcode}", f"https://{host}/"], timeout=15)
        last = out.strip().splitlines()[-1] if out.strip() else ""
        r[name] = last.startswith("3 0")
    return r


def smtp_probe(host, port=25):
    """STARTTLS on an MX host: PQ-only, then classical."""
    r = {}
    for name, groups in [("smtp_pq_only", "X25519MLKEM768"), ("smtp_classical", "X25519:secp256r1:secp384r1")]:
        code, out = run(["openssl", "s_client", "-starttls", "smtp", "-connect", f"{host}:{port}",
                         "-groups", groups], stdin="QUIT\n", timeout=20)
        r[name] = parse_handshake(out)
        time.sleep(0.3)
    return r


def scan(row):
    host = row["host"].strip().lower()
    rec = dict(row)
    rec["host"] = host
    rec["ts"] = datetime.now(timezone.utc).isoformat(timespec="seconds")
    if row.get("host_role") == "mail":
        try:
            rec["dns"] = sorted({a[4][0] for a in socket.getaddrinfo(host, 25, proto=socket.IPPROTO_TCP)})
        except Exception as e:
            rec["dns_error"] = str(e)
            return rec
        v4 = [a for a in rec["dns"] if ":" not in a]
        rec["asn"] = asn_lookup(v4[0]) if v4 else None
        rec["probes"] = smtp_probe(host)
        return rec
    try:
        addrs = sorted({a[4][0] for a in socket.getaddrinfo(host, 443, proto=socket.IPPROTO_TCP)})
    except Exception as e:
        rec["dns_error"] = str(e)
        return rec
    rec["dns"] = addrs
    v4 = [a for a in addrs if ":" not in a]
    rec["asn"] = asn_lookup(v4[0]) if v4 else None
    rec["probes"] = {}
    for name, extra in PROBES.items():
        code, out = s_client(host, extra, showcerts=(name == "browser_like"))
        if out == "TIMEOUT":  # one slower retry: some bank/gov frontends are slow, not absent
            time.sleep(2)
            code, out = run(["openssl", "s_client", "-connect", f"{host}:443", "-servername", host]
                            + extra + (["-showcerts"] if name == "browser_like" else []), timeout=30)
        rec["probes"][name] = parse_handshake(out)
        if name == "browser_like" and rec["probes"][name]["ok"]:
            rec["cert"] = cert_info(out)
        time.sleep(0.3)
    rec["http"] = http_headers(host)
    if not a_no_h3:
        rec["http3"] = http3_probe(host)
    return rec


a_no_h3 = False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("targets")
    ap.add_argument("out")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--no-h3", action="store_true")
    a = ap.parse_args()
    global a_no_h3
    a_no_h3 = a.no_h3
    with open(a.targets) as f:
        rows = [r for r in csv.DictReader(f) if r.get("host") and not r["host"].startswith("#")]
    done = 0
    with open(a.out, "w") as fo, ThreadPoolExecutor(a.workers) as ex:
        futs = {ex.submit(scan, r): r["host"] for r in rows}
        for fu in as_completed(futs):
            try:
                rec = fu.result()
            except Exception as e:
                rec = {"host": futs[fu], "fatal": str(e)}
            fo.write(json.dumps(rec) + "\n")
            fo.flush()
            done += 1
            bl = rec.get("probes", {}).get("browser_like", {})
            print(f"[{done}/{len(rows)}] {rec['host']:40s} {bl.get('group', bl.get('error', rec.get('dns_error', '?')))}",
                  file=sys.stderr)


if __name__ == "__main__":
    main()
