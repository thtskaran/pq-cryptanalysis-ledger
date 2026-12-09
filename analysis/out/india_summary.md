# India scan summary (2026-12-07)

Targets 3399; reachable 2405 (71%); dns_fail 350; unreachable 644.

## By sector
| sector     |    n |   pq |   tls12_only |   pq_pct |   tls12_pct |
|:-----------|-----:|-----:|-------------:|---------:|------------:|
| gov        |  274 |   43 |           88 |     15.7 |        32.1 |
| banks      |  759 |  354 |          118 |     46.6 |        15.5 |
| fininfra   |  326 |  179 |           54 |     54.9 |        16.6 |
| fintech_aa | 1046 |  626 |          132 |     59.8 |        12.6 |

## By sub-category
| category                      |   n |   pq |   tls12_only |   pq_pct |   tls12_pct |
|:------------------------------|----:|-----:|-------------:|---------:|------------:|
| banks/local_area              |   7 |    0 |            1 |      0   |        14.3 |
| fininfra/industry_body        |   4 |    0 |            0 |      0   |         0   |
| fininfra/rta                  |   7 |    0 |            2 |      0   |        28.6 |
| fininfra/reinsurer            |   3 |    0 |            0 |      0   |         0   |
| fintech_aa/bbps               |   2 |    0 |            0 |      0   |         0   |
| gov/state_ut                  | 112 |    7 |           28 |      6.2 |        25   |
| banks/public_sector           | 108 |   16 |           14 |     14.8 |        13   |
| fintech_aa/treds              |  10 |    2 |            0 |     20   |         0   |
| gov/central                   | 162 |   36 |           60 |     22.2 |        37   |
| fininfra/fmi                  |  11 |    3 |            0 |     27.3 |         0   |
| fininfra/dfi                  |   7 |    2 |            1 |     28.6 |        14.3 |
| fininfra/depository           |  12 |    4 |            5 |     33.3 |        41.7 |
| fininfra/regulator            |  30 |   11 |            8 |     36.7 |        26.7 |
| fintech_aa/card_network       |  32 |   12 |           12 |     37.5 |        37.5 |
| fininfra/insurer_life         |  85 |   40 |           19 |     47.1 |        22.4 |
| banks/private_sector          | 290 |  137 |           53 |     47.2 |        18.3 |
| banks/payments_bank           |  21 |   10 |            8 |     47.6 |        38.1 |
| fininfra/registry             |   8 |    4 |            0 |     50   |         0   |
| fintech_aa/account_aggregator |  59 |   30 |            7 |     50.8 |        11.9 |
| banks/regional_rural          | 133 |   70 |           10 |     52.6 |         7.5 |
| fintech_aa/ppi_issuer         |  72 |   39 |            3 |     54.2 |         4.2 |
| fintech_aa/white_label_atm    |  11 |    6 |            1 |     54.5 |         9.1 |
| fintech_aa/payment_aggregator | 321 |  187 |           35 |     58.3 |        10.9 |
| fininfra/exchange             |  27 |   16 |            3 |     59.3 |        11.1 |
| banks/foreign                 | 114 |   68 |           28 |     59.6 |        24.6 |
| banks/small_finance           |  86 |   53 |            4 |     61.6 |         4.7 |
| fintech_aa/upi_tpap           | 165 |  104 |           26 |     63   |        15.8 |
| fininfra/insurer_general      |  76 |   49 |           13 |     64.5 |        17.1 |
| fintech_aa/fip_fiu_member     | 374 |  246 |           48 |     65.8 |        12.8 |
| fininfra/ccp                  |   6 |    4 |            0 |     66.7 |         0   |
| fininfra/insurer_health       |  23 |   20 |            2 |     87   |         8.7 |
| fininfra/credit_bureau        |  27 |   26 |            1 |     96.3 |         3.7 |

## By host role (homepage vs transactional)
| role           |    n |   pq |   tls12_only |   pq_pct |   tls12_pct |
|:---------------|-----:|-----:|-------------:|---------:|------------:|
| upi            |   67 |   19 |           13 |     28.4 |        19.4 |
| other          |  133 |   54 |           26 |     40.6 |        19.5 |
| netbanking     |  476 |  211 |          108 |     44.3 |        22.7 |
| homepage       | 1159 |  610 |          164 |     52.6 |        14.2 |
| api            |  436 |  233 |           59 |     53.4 |        13.5 |
| mobile-backend |  134 |   75 |           22 |     56   |        16.4 |

## By sector x role
|                                  |   n |   pq |   tls12_only |   pq_pct |   tls12_pct |
|:---------------------------------|----:|-----:|-------------:|---------:|------------:|
| ('gov', 'netbanking')            |  50 |    4 |           13 |      8   |        26   |
| ('fininfra', 'upi')              |  11 |    1 |            2 |      9.1 |        18.2 |
| ('gov', 'api')                   |  30 |    4 |           12 |     13.3 |        40   |
| ('gov', 'mobile-backend')        |  15 |    2 |            6 |     13.3 |        40   |
| ('gov', 'other')                 |   7 |    1 |            1 |     14.3 |        14.3 |
| ('gov', 'homepage')              | 172 |   32 |           56 |     18.6 |        32.6 |
| ('banks', 'other')               |  46 |   12 |           10 |     26.1 |        21.7 |
| ('fintech_aa', 'upi')            |  28 |    8 |            6 |     28.6 |        21.4 |
| ('banks', 'upi')                 |  28 |   10 |            5 |     35.7 |        17.9 |
| ('banks', 'api')                 |  96 |   40 |           15 |     41.7 |        15.6 |
| ('banks', 'netbanking')          | 176 |   75 |           38 |     42.6 |        21.6 |
| ('fintech_aa', 'netbanking')     | 183 |   91 |           41 |     49.7 |        22.4 |
| ('fintech_aa', 'other')          |  64 |   32 |           12 |     50   |        18.8 |
| ('fininfra', 'homepage')         | 135 |   69 |           20 |     51.1 |        14.8 |
| ('banks', 'homepage')            | 374 |  194 |           46 |     51.9 |        12.3 |
| ('fininfra', 'mobile-backend')   |  21 |   11 |            7 |     52.4 |        33.3 |
| ('fininfra', 'other')            |  16 |    9 |            3 |     56.2 |        18.8 |
| ('banks', 'mobile-backend')      |  39 |   23 |            4 |     59   |        10.3 |
| ('fintech_aa', 'api')            | 234 |  141 |           26 |     60.3 |        11.1 |
| ('fininfra', 'netbanking')       |  67 |   41 |           16 |     61.2 |        23.9 |
| ('fininfra', 'api')              |  76 |   48 |            6 |     63.2 |         7.9 |
| ('fintech_aa', 'homepage')       | 478 |  315 |           42 |     65.9 |         8.8 |
| ('fintech_aa', 'mobile-backend') |  59 |   39 |            5 |     66.1 |         8.5 |

## By hosting class
| provider_class    |    n |   pq |   tls12_only |   pq_pct |   tls12_pct |
|:------------------|-----:|-----:|-------------:|---------:|------------:|
| Indian DC/hosting |  328 |    8 |          122 |      2.4 |        37.2 |
| self (own AS)     |  355 |   41 |          107 |     11.5 |        30.1 |
| unknown           |  197 |   77 |           45 |     39.1 |        22.8 |
| CDN/cloud         | 1525 | 1076 |          118 |     70.6 |         7.7 |

## By sector x hosting class
|                                     |   n |   pq |   tls12_only |   pq_pct |   tls12_pct |
|:------------------------------------|----:|-----:|-------------:|---------:|------------:|
| ('fininfra', 'Indian DC/hosting')   |  57 |    0 |           19 |      0   |        33.3 |
| ('gov', 'Indian DC/hosting')        |  81 |    0 |           22 |      0   |        27.2 |
| ('fintech_aa', 'Indian DC/hosting') |  88 |    3 |           46 |      3.4 |        52.3 |
| ('banks', 'self (own AS)')          | 157 |    6 |           44 |      3.8 |        28   |
| ('banks', 'Indian DC/hosting')      | 102 |    5 |           35 |      4.9 |        34.3 |
| ('gov', 'unknown')                  |  38 |    4 |           20 |     10.5 |        52.6 |
| ('gov', 'self (own AS)')            |  95 |   11 |           36 |     11.6 |        37.9 |
| ('fininfra', 'self (own AS)')       |  38 |    5 |           11 |     13.2 |        28.9 |
| ('fintech_aa', 'self (own AS)')     |  65 |   19 |           16 |     29.2 |        24.6 |
| ('banks', 'unknown')                |  60 |   25 |           16 |     41.7 |        26.7 |
| ('fininfra', 'unknown')             |  25 |   11 |            2 |     44   |         8   |
| ('gov', 'CDN/cloud')                |  60 |   28 |           10 |     46.7 |        16.7 |
| ('fintech_aa', 'unknown')           |  74 |   37 |            7 |     50   |         9.5 |
| ('fintech_aa', 'CDN/cloud')         | 819 |  567 |           63 |     69.2 |         7.7 |
| ('banks', 'CDN/cloud')              | 440 |  318 |           23 |     72.3 |         5.2 |
| ('fininfra', 'CDN/cloud')           | 206 |  163 |           22 |     79.1 |        10.7 |

## By provider
| provider                                         |   n |   pq |   tls12_only |   pq_pct |   tls12_pct |
|:-------------------------------------------------|----:|-----:|-------------:|---------:|------------:|
| CtrlS                                            |  31 |    0 |           10 |      0   |        32.3 |
| Cyfuture                                         |  14 |    0 |            2 |      0   |        14.3 |
| BSNL/MTNL                                        |  13 |    0 |            0 |      0   |         0   |
| DigitalOcean                                     |  13 |    0 |            0 |      0   |         0   |
| GoDaddy                                          |   9 |    0 |            6 |      0   |        66.7 |
| ESDS                                             |  11 |    0 |            2 |      0   |        18.2 |
| ERNET                                            |  12 |    0 |            8 |      0   |        66.7 |
| Yotta                                            |   2 |    0 |            1 |      0   |        50   |
| Radware                                          |  12 |    0 |            0 |      0   |         0   |
| RailTel                                          |   4 |    0 |            2 |      0   |        50   |
| Web Werks                                        |   6 |    0 |            0 |      0   |         0   |
| Other/self: ?                                    |   3 |    0 |            1 |      0   |        33.3 |
| Netmagic/NTT                                     |   6 |    0 |            5 |      0   |        83.3 |
| NxtGen                                           |   1 |    0 |            0 |      0   |         0   |
| NIC (Govt of India)                              |  57 |    0 |           18 |      0   |        31.6 |
| Ishan                                            |   2 |    0 |            0 |      0   |         0   |
| Tata Communications                              |  81 |    0 |           46 |      0   |        56.8 |
| own AS: CEOCHIPS-AS - Chhattisgarh Infotech and  |   1 |    0 |            1 |      0   |       100   |
| own AS: CHINANET-BACKBONE - No.31,Jin-rong Stree |   1 |    0 |            1 |      0   |       100   |
| own AS: CBOI-AS - Central Bank of India, IN      |   4 |    0 |            0 |      0   |         0   |
| own AS: CAMS-AS - Computer Age Management Servic |   4 |    0 |            4 |      0   |       100   |
| own AS: BSEIPv4-AS - BSE LTD, IN                 |   1 |    0 |            0 |      0   |         0   |
| own AS: CANBANK-AS - Canara Bank, IN             |   8 |    0 |            5 |      0   |        62.5 |
| own AS: CAPL-AS-AP - Contabo Asia Private Limite |   3 |    0 |            0 |      0   |         0   |
| own AS: BAHNHOF - Bahnhof AB, SE                 |   2 |    0 |            0 |      0   |         0   |
| own AS: BKID-AS - Bank Of India, IN              |   2 |    0 |            0 |      0   |         0   |
| own AS: APMGROUP-AS-IN - Karnataka Gramin Bank,  |  12 |    0 |            7 |      0   |        58.3 |
| own AS: AXISBANKLIMITED-AS-AP - Axis Bank Limite |   3 |    0 |            1 |      0   |        33.3 |
| own AS: APITEC-AS-IN - ITE&C DEPARTMENT, GOVERNM |   4 |    0 |            2 |      0   |        50   |
| own AS: AIIL-AS-AP - Amtron Informatics India Li |   6 |    0 |            0 |      0   |         0   |
| own AS: ABFSSLIN-AS - Aditya Birla Financial Sha |   3 |    0 |            2 |      0   |        66.7 |
| own AS: AAIIT-AS - AIRPORTS AUTHORITY OF INDIA,  |   2 |    0 |            2 |      0   |       100   |
| own AS: DVOIS-IN - D-Vois Broadband Pvt Ltd, IN  |   2 |    0 |            2 |      0   |       100   |
| own AS: DYSYSTEM-AS-IN - Directorate General Of  |   8 |    0 |            8 |      0   |       100   |
| own AS: E2E-NETWORKS-IN - 282, Sector 19, IN     |   2 |    0 |            0 |      0   |         0   |
| own AS: CONFLUENCE-NETWORK-INC - Confluence Netw |   3 |    0 |            0 |      0   |         0   |
| own AS: CRIS-ND-21-IN - Centre For Railway Infor |  12 |    0 |            7 |      0   |        58.3 |
| own AS: CSBBANK-AS-IN - Csb Bank Ltd, IN         |   5 |    0 |            0 |      0   |         0   |
| own AS: DEUBA-NET - Deutsche Bank AG, DE         |   2 |    0 |            2 |      0   |       100   |
| own AS: DOITC-AS - Department of Information Tec |   3 |    0 |            0 |      0   |         0   |
| own AS: EXABYTES-AS-AP - Exabytes Network (Singa |   2 |    0 |            0 |      0   |         0   |
| own AS: EXCELL-AS - Excellmedia, IN              |   1 |    0 |            0 |      0   |         0   |
| own AS: First Rand Bank Limited - First Rand Ban |   1 |    0 |            0 |      0   |         0   |
| own AS: ENBD - EMIRATES NBD (P.J.S.C)., AE       |   2 |    0 |            2 |      0   |       100   |
| own AS: GDRPL-IN - Good Domain Registry Private  |   4 |    0 |            0 |      0   |         0   |
| own AS: CENSUS-AS-IN - Office Of The Registrar G |   5 |    0 |            0 |      0   |         0   |
| own AS: LYRA-NETWORK - Lyra Network SAS, FR      |   2 |    0 |            0 |      0   |         0   |
| own AS: MCX-AS - Multi Commodity Exchange Of Ind |   2 |    0 |            2 |      0   |       100   |
| own AS: ITILIMITED-AS-AP - ITI LIMITED, IN       |   2 |    0 |            0 |      0   |         0   |
| own AS: JHSDC-AS - Jharkhand Agency For Promotio |   2 |    0 |            0 |      0   |         0   |
| own AS: IPLICL-AS-AP - ICICI Prudential Life Ins |   1 |    0 |            0 |      0   |         0   |
| own AS: IRCTC-IN - Indian Railway Catering and T |   2 |    0 |            2 |      0   |       100   |
| own AS: INDIANOVERSEASBANK-AS - INDIAN OVERSEAS  |   1 |    0 |            1 |      0   |       100   |
| own AS: IFTASNW1-AS-IN - Indian Financial Techno |   4 |    0 |            2 |      0   |        50   |
| own AS: IDBIBANK-AS-IN - Idbi Bank Ltd, IN       |   8 |    0 |            0 |      0   |         0   |
| own AS: INDIBANK-AS-IN - INDIAN BANK, IN         |  22 |    0 |            0 |      0   |         0   |
| own AS: ICICIBANK-AS - ICICIBANK Ltd, Banking, M |   7 |    0 |            7 |      0   |       100   |
| own AS: IBN1-AS-AP - IBN Technologies Limited, I |   2 |    0 |            0 |      0   |         0   |
| own AS: HNCBWORLD-AS-KR-KR - KOOKMIN BANK, KR    |   1 |    0 |            1 |      0   |       100   |
| own AS: HNB-AS-KR - Hana Bank Co., KR            |   2 |    0 |            2 |      0   |       100   |
| own AS: HDFCBANK-IN - HDFC Bank House, IN        |   1 |    0 |            1 |      0   |       100   |
| own AS: HANVIT-AS-KR - HANVIT BANK, KR           |   2 |    0 |            2 |      0   |       100   |
| own AS: GSTN-AS - Goods And Services Tax Network |   4 |    0 |            4 |      0   |       100   |
| own AS: GIL-AS-IN - Gujarat Informatics Limited, |   3 |    0 |            2 |      0   |        66.7 |
| own AS: UNSPECIFIED - UBS AG, CH                 |   1 |    0 |            0 |      0   |         0   |
| own AS: SLSPL-AS - Smartlink Solutions Pvt. Ltd. |   1 |    0 |            0 |      0   |         0   |
| own AS: SOUTHINDIANBANK-AS - THE SOUTH INDIAN BA |   5 |    0 |            5 |      0   |       100   |
| own AS: SURYODAY-AS-IN - Suryoday Small Finance  |   6 |    0 |            0 |      0   |         0   |
| own AS: NABADMIN-AS - NATIONAL BANK FOR AGRICULT |   2 |    0 |            0 |      0   |         0   |
| own AS: NH-AS-KR - National Agricultural Coopera |   2 |    0 |            2 |      0   |       100   |
| own AS: NIACL-AS - NEW INDIA ASSURANCE CO LTD, I |   4 |    0 |            1 |      0   |        25   |
| own AS: NKN-CORE-NW - NKN Core Network, IN       |   6 |    0 |            1 |      0   |        16.7 |
| own AS: NPCINET-IN - National Payment Corporatio |  10 |    0 |            0 |      0   |         0   |
| own AS: NSDLDEPO-AS-IN - NATIONAL SECURITIES DEP |   2 |    0 |            0 |      0   |         0   |
| own AS: PDPL-AS-AP - PI DATA CENTERS PRIVATE LIM |   4 |    0 |            0 |      0   |         0   |
| own AS: PUBLIC-DOMAIN-REGISTRY - PDR, US         |   4 |    0 |            0 |      0   |         0   |
| own AS: REBIT-AS-IN - Reserve Bank Information T |   1 |    0 |            1 |      0   |       100   |
| own AS: QTIME-AS-AP - QTIME BUSINESSES PRIVATE L |   2 |    0 |            2 |      0   |       100   |
| own AS: RISL-AS-IN - Rajcomp Info Services Ltd., |   3 |    0 |            0 |      0   |         0   |
| own AS: SAMSUNGSDS-AS-KR-KR - SamsungSDS Inc., K |   1 |    0 |            1 |      0   |       100   |
| own AS: VERCARA - Vercara, LLC, US               |   1 |    0 |            0 |      0   |         0   |
| own AS: UIIC-AS-IN - United India Insurance Co L |   1 |    0 |            0 |      0   |         0   |
| own AS: JKB-AS-IN - The Jammu And Kashmir Bank P |   1 |    0 |            0 |      0   |         0   |
| own AS: JPMORGAN-AS3486 - JPMorgan Chase & Co.,  |   1 |    0 |            0 |      0   |         0   |
| own AS: KBSTAR-KR - KOOKMIN BANK, KR             |   1 |    0 |            1 |      0   |       100   |
| own AS: KARCEG-AS-IN - Center For E-governance,  |   4 |    0 |            0 |      0   |         0   |
| own AS: KFPL-AS-AP - KFIN TECHNOLOGIES PRIVATE L |   5 |    0 |            0 |      0   |         0   |
| own AS: LIQUIDWEB - Liquid Web, L.L.C, US        |   3 |    0 |            2 |      0   |        66.7 |
| own AS: MCXSX-AS-IN - MCX STOCK EXCHANGE LIMITED |   1 |    0 |            1 |      0   |       100   |
| own AS: MASTER-7-AS - MasterCard Technologies LL |  12 |    0 |           10 |      0   |        83.3 |
| own AS: MAHABANK-AS - Bank Of Maharashtra, IN    |   4 |    0 |            0 |      0   |         0   |
| own AS: MAHAONLINE-AS-IN - MahaOnline Limited, I |   1 |    0 |            0 |      0   |         0   |
| own AS: MPSEDC-AS-IN - Madhya Pradesh State Elec |   2 |    0 |            0 |      0   |         0   |
| own AS: MPONLINELTD-AS-IN - MPOnline Ltd, IN     |   2 |    0 |            0 |      0   |         0   |
| own AS: ML-1432-54994 - Meteverse Limited., CA   |   1 |    0 |            0 |      0   |         0   |
| own AS: MHSDC2011-AS - 4th Floor New Administrat |   1 |    0 |            1 |      0   |       100   |
| own AS: VTB-BANK-AS - VTB Bank (Public Joint-Sto |   4 |    0 |            0 |      0   |         0   |
| own AS: VCSSIPL-AS-AP - Visa Consolidated Suppor |   1 |    0 |            1 |      0   |       100   |
| own AS: UJJIVAN-AS - Ujjivan Small Finance Bank  |   2 |    0 |            2 |      0   |       100   |
| own AS: UNIFIEDLAYER-AS-1 - Unified Layer, US    |   4 |    0 |            0 |      0   |         0   |
| own AS: Sberbank - Sberbank of Russia PJSC, RU   |   4 |    0 |            2 |      0   |        50   |
| own AS: SYMBIOS-IN - 001 IT Complex, IN          |   2 |    0 |            0 |      0   |         0   |
| own AS: TCS-ESERVE-AS-AP - TCS eServe Limited, I |   1 |    0 |            0 |      0   |         0   |
| own AS: TDSCPC-IN - Central Processing cell (CPC |   1 |    0 |            1 |      0   |       100   |
| Airtel                                           |  45 |    1 |           13 |      2.2 |        28.9 |
| Sify                                             |  23 |    2 |            7 |      8.7 |        30.4 |
| Jio/Reliance                                     |  18 |    3 |            8 |     16.7 |        44.4 |
| own AS: SBI-EMS-NET-IN - IT-Networking Departmen |  21 |    4 |            0 |     19   |         0   |
| Azure                                            |  59 |   13 |           10 |     22   |        16.9 |
| own AS: KSITM-AS-AP - KERALA STATE IT MISSION, I |   6 |    2 |            1 |     33.3 |        16.7 |
| Oracle Cloud                                     |  33 |   12 |            8 |     36.4 |        24.2 |
| unknown                                          | 194 |   77 |           44 |     39.7 |        22.7 |
| AWS                                              | 620 |  300 |           77 |     48.4 |        12.4 |
| own AS: ITDPNB-AS - Punjab National Bank, IN     |   2 |    1 |            0 |     50   |         0   |
| own AS: WHG-IN - WHG Hosting Services Ltd, GB    |   4 |    2 |            0 |     50   |         0   |
| shared hosting                                   |  10 |    6 |            0 |     60   |         0   |
| Google                                           |  72 |   66 |            3 |     91.7 |         4.2 |
| Akamai                                           | 264 |  252 |           10 |     95.5 |         3.8 |
| Cloudflare                                       | 326 |  320 |            4 |     98.2 |         1.2 |
| own AS: ALLIANCE-GATEWAY-AS-AP - Alliance Broadb |   7 |    7 |            0 |    100   |         0   |
| F5 Cloud                                         |  58 |   58 |            0 |    100   |         0   |
| own AS: ABHI7700-AS-IN - Institute For Developme |   1 |    1 |            0 |    100   |         0   |
| own AS: BITGRAVITY - BitGravity, Inc., US        |   9 |    9 |            0 |    100   |         0   |
| Fastly                                           |  13 |   13 |            0 |    100   |         0   |
| Hetzner                                          |   4 |    4 |            0 |    100   |         0   |
| Imperva                                          |  28 |   28 |            0 |    100   |         0   |
| Sucuri                                           |   4 |    4 |            0 |    100   |         0   |
| Vi                                               |   2 |    2 |            0 |    100   |         0   |
| own AS: PRIVATESYSTEMS - PrivateSystems Networks |   2 |    2 |            0 |    100   |         0   |
| own AS: HVC-AS - HIVELOCITY, Inc., US            |   2 |    2 |            0 |    100   |         0   |
| own AS: IRINN-SERVERBASKET-AS-IN - SB Secure Dat |   2 |    2 |            0 |    100   |         0   |
| own AS: YOU-INDIA-AP - YOU Broadband & Cable Ind |   2 |    2 |            0 |    100   |         0   |
| own AS: ZOHO-IN - Zoho Corporation Pvt. Ltd,, IN |   7 |    7 |            0 |    100   |         0   |

## Entity level (share of entities with >=1 PQ host / with all hosts PQ)
| sector     |   entities |   any_pq |   all_pq |
|:-----------|-----------:|---------:|---------:|
| banks      |        117 |    0.658 |    0.282 |
| fininfra   |         59 |    0.661 |    0.22  |
| fintech_aa |        216 |    0.769 |    0.407 |
| gov        |         74 |    0.351 |    0.081 |

## Unit-of-analysis reconciliation

- hosts PQ: 50.0%; homepages PQ: 52.6%; transactional (netbanking/api/upi/mobile) PQ: 48.3%; entities with >=1 PQ host: 66.1%; entities fully PQ: 30.0%

- HTTP/3 offered: 12.5% of reachable hosts; of those, PQ over QUIC: 97.3%

- FIPS-style SecP256r1MLKEM768 accepted: 10.7%; pure ML-KEM-768: 0.0%

## Leaf certificates
| cert_alg           |   count |
|:-------------------|--------:|
| rsaEncryption 2048 |    1824 |
| id-ecPublicKey 256 |     467 |
| rsaEncryption 4096 |      88 |
| id-ecPublicKey 384 |      16 |
|                    |       5 |
| rsaEncryption 3072 |       5 |

## Mail (SMTP STARTTLS on MX hosts)
MX hosts 638; STARTTLS reachable 0; PQ nan% of reachable.

| provider   | n   | pq   |
|------------|-----|------|

| provider_class   | n   | pq   |
|------------------|-----|------|
