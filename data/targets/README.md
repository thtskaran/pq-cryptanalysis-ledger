# India PQC-TLS readiness: target host lists

Generated 2026-12-07. Hostnames only; nothing here has been connected to yet. Built from
public entity lists + Certificate Transparency (crt.sh) + DNS, for a post-quantum TLS
readiness measurement of India's financial and government infrastructure.

## Files

| file | rows | what |
|---|---|---|
| `india_banks.csv` | 954 | RBI scheduled commercial banks (PSB, private, foreign, SFB, payments banks, RRBs, LABs) |
| `india_fintech_aa.csv` | 1216 | RBI-authorised Payment Aggregators / PSOs (PPI, TReDS, BBPS, WLA, card networks), UPI TPAPs, Account Aggregators and Sahamati FIP/FIU members |
| `india_gov.csv` | 758 | Central citizen-facing portals, ministries, MeitY/NIC/CERT-In, 28 state + 8 UT portals |
| `india_fininfra.csv` | 427 | RBI, NPCI, SEBI, IRDAI, PFRDA, exchanges, depositories, CCPs, credit bureaus, DFIs, LIC + top private insurers |
| `india_mx.csv` | 638 | MX hosts (`dig MX`) for every entity domain in the four lists above |

Total non-MX hosts: **3355**. Columns everywhere: `host,category,entity,country,source,host_role`.

* `category` is `<file-category>/<sub-category>` (e.g. `banks/public_sector`, `gov/state_ut`).
* `host_role` is one of `homepage` (apex or `www.`), `netbanking` (login / portal / retail / corporate /
  self-service / e-filing style hosts), `api`, `upi` (upi / bhim / imps / rupay / aeps / netc / bbps),
  `mobile-backend` (m. / mobile / app), `mail`, `other` (payment / kyc / wallet hosts that match
  no dedicated role). Role is assigned from hostname labels, so it is a heuristic, not ground truth.
* `country` is `IN` for every row, including the Indian branches of foreign banks.
* `source` names the entity list the entity came from (and the fetch date). The hostnames
  themselves all come from crt.sh + DNS, except apex/`www.` which come from the entity's domain.

## Entity lists: authoritative vs secondary

| list | status | source |
|---|---|---|
| Scheduled commercial banks (12 PSB, 21 private, 2 LAB, 43 foreign incl. 2 WOS, 11 SFB, 5 payments banks, 28 RRBs) | **authoritative** | RBI "Banks in India" page, fetched 2026-12-07: `rbi.org.in/commonperson/English/Scripts/banksinindia.aspx`. Note: RBI now lists 28 RRBs (post 1-May-2025 "One State One RRB" amalgamation), not ~43; 5 payments banks (Paytm Payments Bank no longer listed). |
| RRB web domains | secondary | New `.bank.in` RRB domains from `en.wikipedia.org/wiki/Regional_rural_bank` (verified by DNS; `rgb.bank.in` also confirmed via search). Predecessor-bank domains kept as fallbacks where still live. |
| Payment Aggregators (67 PA-O), PPI issuers (52), card networks, TReDS, BBPS, white-label ATM operators | **authoritative** | RBI "Certificates of Authorisation issued" page, fetched 2026-12-07: `rbi.org.in/Scripts/PublicationsView.aspx?id=12043`. PA-CB-only entities and cancelled/surrendered authorisations excluded. Company -> domain mapping is ours. |
| UPI TPAPs / PSP list | **secondary** | NPCI's `npci.org.in/what-we-do/upi/3rd-party-apps` is bot-blocked (Akamai 403) and JS-rendered, and could not be fetched. The TPAP list was compiled from NPCI press releases, bank-published TPAP lists and Wikipedia "List of UPI Apps"; it is marked `NPCI_SEC` in `source`. PSP banks are already covered by the RBI bank list. |
| Account Aggregators (16 operating NBFC-AAs + Tally AA) | **authoritative** | `sahamati.org.in/account-aggregators-in-india/`, fetched 2026-12-07. |
| FIPs / FIUs | **authoritative (membership list)** | `sahamati.org.in/current-re-members/` (111 members), fetched 2026-12-07. Sahamati's full FIP table (`fip-aa-mapping`) is JS-rendered and did not load; the member list was used instead. Banks in it are deduplicated into `india_banks.csv`; the non-bank members (NBFCs, AMCs, brokers, insurers) are in `india_fintech_aa.csv` as `fip_fiu_member`. |
| Central government portals, state/UT portals, MeitY/NIC/CERT-In | secondary | Curated list (igod.gov.in could not be fetched: TLS error). 114 central entities, 36 state/UT entities. |
| Financial infrastructure (regulators, FMIs, bureaus, insurers) | secondary | Curated. Insurers: LIC + top private life/general/health insurers by premium. |

## Method

1. Entity -> domain mapping (`entities.py`, 581 entities, kept in the build scratch dir). Where a bank has
   both a legacy domain and a new RBI-mandated `.bank.in` domain, both are included.
2. Each candidate domain was checked for existence (NS/SOA, else A/CNAME on `www.`). Non-existent guesses were dropped.
3. Certificate Transparency: one `https://crt.sh/?q=%25.<domain>&output=json` request per domain
   (User-Agent identifies the research purpose), 2 s pause between domains, one retry after 5 s on failure.
   Global domains of foreign banks and multinational PAs (e.g. `americanexpress.com`, `stripe.com`,
   `pay.google.com`) were **not** CT-enumerated (homepage only) to avoid pulling in non-Indian infrastructure.
4. Filtering of CT names: wildcards dropped; names containing non-production markers
   (uat, sit, dev, test, qa, stg/staging, preprod, sandbox, demo, poc, internal, vpn, dr, ...) dropped;
   kept only names whose labels indicate user- or API-facing services (netbanking/login/portal/online/retail/
   corporate/ib/secure/api/gateway/auth/upi/bhim/m./mobile/app/mail/mx/pay/kyc...).
5. DNS: every kept name was resolved (A, AAAA or CNAME) against public resolvers; unresolvable names dropped.
6. Cap of 25 hosts per entity, prioritising homepage > netbanking/upi > api/mobile-backend/other > mail.
7. MX: `dig MX` on every live entity domain; each distinct MX exchange host written once to `india_mx.csv`
   with `host_role=mail` (many are shared Google/Microsoft/NIC/mgovcloud exchanges).

Only DNS lookups and crt.sh queries were made; no target host was contacted.

## Counts

### Banks
| sub-category | entities | hosts |
|---|---|---|
| public_sector | 12 | 140 |
| private_sector | 21 | 323 |
| local_area | 2 | 11 |
| small_finance | 11 | 103 |
| payments_bank | 5 | 57 |
| foreign | 44 | 144 |
| regional_rural | 28 | 176 |

| host_role | hosts |
|---|---|
| api | 118 |
| homepage | 412 |
| mail | 72 |
| mobile-backend | 48 |
| netbanking | 216 |
| other | 50 |
| upi | 38 |

### Fintech / AA
| sub-category | entities | hosts |
|---|---|---|
| account_aggregator | 17 | 70 |
| fip_fiu_member | 70 | 388 |
| payment_aggregator | 66 | 426 |
| ppi_issuer | 37 | 84 |
| card_network | 4 | 34 |
| treds | 4 | 11 |
| bbps | 1 | 2 |
| white_label_atm | 5 | 16 |
| upi_tpap | 40 | 185 |

| host_role | hosts |
|---|---|
| api | 279 |
| homepage | 476 |
| mail | 56 |
| mobile-backend | 72 |
| netbanking | 205 |
| other | 83 |
| upi | 45 |

### Government
| sub-category | entities | hosts |
|---|---|---|
| central | 114 | 472 |
| state_ut | 36 | 286 |

| host_role | hosts |
|---|---|
| api | 72 |
| homepage | 427 |
| mail | 77 |
| mobile-backend | 29 |
| netbanking | 139 |
| other | 14 |

### Financial infrastructure
| sub-category | entities | hosts |
|---|---|---|
| regulator | 11 | 43 |
| fmi | 3 | 20 |
| exchange | 6 | 33 |
| ccp | 3 | 9 |
| depository | 2 | 14 |
| credit_bureau | 4 | 36 |
| registry | 2 | 10 |
| rta | 3 | 12 |
| industry_body | 1 | 4 |
| dfi | 5 | 17 |
| insurer_life | 10 | 105 |
| insurer_general | 10 | 95 |
| insurer_health | 3 | 24 |
| reinsurer | 1 | 5 |

| host_role | hosts |
|---|---|
| api | 96 |
| homepage | 161 |
| mail | 40 |
| mobile-backend | 24 |
| netbanking | 78 |
| other | 16 |
| upi | 12 |

## Gaps and caveats

* crt.sh was slow (30-40 s per query) and returned HTTP 502 for some domains even after retry; those
  domains contribute only apex/`www.` hosts. Domains without a usable CT dump (48):
  `apgvbank.in`, `axisbank.co.in`, `bankofbaroda.co.in`, `bimabharosa.irdai.gov.in`, `bsesme.com`, `canarabank.in`, `cbic-gst.gov.in`, `cggb.in`, `dbsbank.in`, `digibank.co.in`, `digitalgujarat.gov.in`, `ecisveep.nic.in`, `edistrict.cgstate.gov.in`, `edistrict.hp.gov.in`, `emitra.rajasthan.gov.in`, `enquiry.indianrail.gov.in`, `fednetbank.com`, `financialservices.gov.in`, `hindustanpetroleum.com`, `idbibank.co.in`, `indianbank.net.in`, `kvgbank.com`, `licindia.co.in`, `mahaconnect.in`, `mahaonline.gov.in`, `mizoramruralbank.in`, `mohua.gov.in`, `morth.gov.in`, `mponline.gov.in`, `nesfb.com`, `netc.npci.org.in`, `netpnb.com`, `niti.gov.in`, `nseclearing.com`, `nseindia.co.in`, `payglocal.in`, `pbgbank.com`, `prathamaupbank.com`, `rmgb.in`, `serviceonline.bihar.gov.in`, `siportal.sebi.gov.in`, `tmbnet.in`, `tngb.in`, `ubgb.in`, `ubkgb.org`, `up.nic.in`, `vkgb.co.in`, `yonobusiness.sbi`.
* Entities with **no resolvable host at all** (10; usually a wrong/unknown domain guess or an
  entity with no public web presence):
  * banks/local_area: Krishna Bhima Samruddhi Local Area Bank (kbsbank.in, kbslab.bank.in)
  * fintech_aa/payment_aggregator: Nehat Tech Solutions (nehat.in)
  * fintech_aa/payment_aggregator: Toucan Payments India (toucanpayments.com)
  * fintech_aa/ppi_issuer: Appnit Technologies (appnit.in)
  * fintech_aa/ppi_issuer: Hindon Mercantile (hindonmercantile.com)
  * fintech_aa/ppi_issuer: iDisha Info Labs (idisha.in)
  * fintech_aa/ppi_issuer: Premium eBusiness Ventures (premiumebusiness.com)
  * fintech_aa/ppi_issuer: Smart Payment Solutions (smartpaymentsolutions.in)
  * gov/central: Aadhaar-enabled payments / NPCI AePS (aeps.npci.org.in)
  * fininfra/fmi: NPCI International (npci.international)
* Entities whose domain(s) are the same as another entity's and were therefore folded into that entity's rows
  (one row per host per file; `fininfra` > `banks` > `gov` > `fintech_aa` wins) (24):
  * fintech_aa/fip_fiu_member: KFin Technologies (kfintech.com) -> same domain(s) already listed under: KFin Technologies
  * fintech_aa/fip_fiu_member: Bajaj Life Insurance (bajajlifeinsurance.com, bajajallianzlife.com) -> same domain(s) already listed under: Bajaj Allianz Life
  * fintech_aa/fip_fiu_member: NABARD (nabard.org) -> same domain(s) already listed under: NABARD
  * fintech_aa/fip_fiu_member: Protean eGov Technologies (proteantech.in) -> same domain(s) already listed under: Protean eGov (NSDL e-Gov: PAN/NPS)
  * fintech_aa/fip_fiu_member: SIDBI (sidbi.in) -> same domain(s) already listed under: SIDBI
  * fintech_aa/payment_aggregator: Khatabook Technologies (khatabook.com) -> same domain(s) already listed under: ADJ Utility Apps (Khatabook)
  * fintech_aa/ppi_issuer: Navi Payment Technologies (navi.com) -> same domain(s) already listed under: Navi Finserv
  * fintech_aa/ppi_issuer: One Mobikwik Systems (mobikwik.com) -> same domain(s) already listed under: MobiKwik Investment Adviser
  * fintech_aa/ppi_issuer: Razorpay Technologies (razorpay.com) -> same domain(s) already listed under: Razorpay Payments
  * fintech_aa/card_network: RuPay (NPCI) (rupay.co.in) -> same domain(s) already listed under: NPCI
  * fintech_aa/upi_tpap: Google Pay (TPAP) (pay.google.com) -> same domain(s) already listed under: Google India Digital Services (Google Pay)
  * fintech_aa/upi_tpap: PhonePe (TPAP) (phonepe.com) -> same domain(s) already listed under: PhonePe
  * fintech_aa/upi_tpap: Amazon Pay (TPAP) (amazonpay.in) -> same domain(s) already listed under: Amazon Pay (India)
  * fintech_aa/upi_tpap: CRED (TPAP) (cred.club) -> same domain(s) already listed under: Dreamplug Paytech (CRED)
  * fintech_aa/upi_tpap: MobiKwik (TPAP) (mobikwik.com) -> same domain(s) already listed under: MobiKwik Investment Adviser
  * fintech_aa/upi_tpap: Bajaj Finserv (TPAP) (bajajfinserv.in) -> same domain(s) already listed under: Bajaj Finance
  * fintech_aa/upi_tpap: Navi (TPAP) (navi.com) -> same domain(s) already listed under: Navi Finserv
  * fintech_aa/upi_tpap: slice (TPAP) (sliceit.com) -> same domain(s) already listed under: slice Small Finance Bank
  * fintech_aa/upi_tpap: Airtel Thanks (TPAP) (airtel.in) -> same domain(s) already listed under: Airtel Payments Bank
  * fintech_aa/upi_tpap: BharatPe (TPAP) (bharatpe.com) -> same domain(s) already listed under: Resilient Payments (BharatPe)
  * fintech_aa/upi_tpap: Fi Money / Epifi (TPAP) (fi.money) -> same domain(s) already listed under: Epifi Wealth (Fi)
  * fintech_aa/upi_tpap: Zerodha (TPAP) (zerodha.com) -> same domain(s) already listed under: Zerodha Broking
  * fintech_aa/upi_tpap: BHIM (NPCI BHIM Services) (bhimupi.org.in, npci.org.in) -> same domain(s) already listed under: NPCI
  * gov/central: NPS Trust / PFRDA e-NPS (npstrust.org.in) -> same domain(s) already listed under: PFRDA
* Domain guesses for small PAs/PPIs/NBFCs may be wrong; `source` tells you which list the entity came from,
  but the domain mapping itself is ours and should be spot-checked before publishing results.
* Role labels are hostname heuristics. A host labelled `netbanking` is a login/portal-style name, not a
  verified internet-banking endpoint.
* CT shows names that had a publicly-trusted certificate at some point; some resolvable hosts may be
  parked or redirect-only.
