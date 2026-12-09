# Internet measurement policy for this project

This project measures post-quantum readiness of public HTTPS and SMTP endpoints. If you operate a host that was contacted and want it excluded, contact Obvix Labs (Karan Prasad) and it will be added to the exclusion list within 48 hours.

What a probe is:
- Up to eight connections to port 443 per host: five TLS handshakes, one per key-exchange configuration (browser-like, X25519MLKEM768-only, SecP256r1MLKEM768-only, pure ML-KEM-768, classical TLS 1.3), each retried once after a 2-second pause if it timed out; one `HEAD /` request with the User-Agent `Mozilla/5.0 (research scan; pq-tls readiness)`; and two HTTP/3 (QUIC) attempts, PQ-only and classical. The User-Agent carried no contact URL, so an operator could not find this policy from their logs; future rounds will add one.
- For mail servers: one SMTP connection with `STARTTLS` followed by `QUIT`, twice (PQ-only and classical).
- No authentication attempts, no vulnerability probes, no crawling, no ports other than 443 and 25.
- Concurrency is capped at 12 hosts in parallel from a single residential vantage point; a host is contacted once per scan round, with one slower retry on timeout.
- Scan rounds: a pilot on 2026-12-05 (94 hosts) and a full round on 2026-12-07 (3,399 HTTPS hosts: 3,355 from the final target lists plus 44 from an earlier list version; 638 MX hosts, of which the SMTP probes were blocked by the residential ISP). Further rounds are planned from a server vantage point.

What is published: sector-level aggregates only; raw per-host scan output is not part of the public release. Per-host results are shared with operators and CERT-In on request; named institutions are only mentioned when the fact is already public (e.g. the institution's own announcements).


*Correction, 2026-12-07:* an earlier version of this policy said "at most six" handshakes per host and omitted the second HTTP/3 attempt and the timeout retries; the text above describes what the scanner actually did.
