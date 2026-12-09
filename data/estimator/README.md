# Estimator-history experiment ("security-margin erosion" curve)

Status: batch COMPLETE (55 commits, 7,051 runs, 142 failures). Headline table: HEADLINE.md.
`analysis/estimator_history/run_all.sh`, 7 parallel Sage containers). `estimator_history.csv` and `summary_tables.md`
in this directory are re-generated after every finished commit, so they always hold the partial results so far.
When `logs/run_all.out` in the scratchpad ends with `ALL-DONE` the CSV is final. To regenerate by hand:
`python3 -I analysis/estimator_history/aggregate.py <scratch_base> data/estimator/estimator_history.csv data/estimator/summary_tables.md`.

## What was measured

For a set of historical commits of the two community lattice estimators, the *same frozen* ML-KEM / ML-DSA
key-recovery MLWE instances were fed to the estimator code of that commit, inside a Sage container matching the era.
Only the estimator changes; the parameters never do.

* **New estimator**: https://github.com/malb/lattice-estimator (2021-10-29 -> HEAD 67e4e7d7, 2026-11-27).
  35 commits: first first-parent commit of every quarter + commits whose message matches
  `kyber|dual|matzov|siev|cost model|g6k|list decod|guo|johansson` (max one per month) + HEAD. List: `analysis/estimator_history/commits_new.tsv`.
* **Old estimator**: https://bitbucket.org/malb/lwe-estimator (git clone of the bitbucket repo; single `estimator.py`).
  20 commits, 2017-01-20 -> 2022-05-17 (last commit; repo frozen after that). List: `commits_old.tsv`.

### Frozen parameters (`analysis/estimator_history/params.py`)

Module structure ignored (plain LWE), exactly as lattice-estimator's `schemes.py` does; FIPS 203/204 final values:

| set | n (= l*256) | q | secret = error distribution | m (= k*256 samples) |
|---|---|---|---|---|
| Kyber512  / ML-KEM-512  | 512  | 3329 | CenteredBinomial(3) | 512 |
| Kyber768  / ML-KEM-768  | 768  | 3329 | CenteredBinomial(2) | 768 |
| Kyber1024 / ML-KEM-1024 | 1024 | 3329 | CenteredBinomial(2) | 1024 |
| Dilithium2 / ML-DSA-44 | 1024 | 8380417 | Uniform[-2,2] | 1024 |
| Dilithium3 / ML-DSA-65 | 1280 | 8380417 | Uniform[-4,4] | 1536 |
| Dilithium5 / ML-DSA-87 | 1792 | 8380417 | Uniform[-2,2] | 2048 |

Old estimator has no centered-binomial type: Kyber uses `secret_distribution="normal"` (secret ~ error) with
alpha = sqrt(2*pi)*sigma/q, sigma = sqrt(eta/2); Dilithium uses the uniform stddev sqrt(((2eta+1)^2-1)/12) and
`secret_distribution=(-eta, eta)`. The new estimator gets `ND.CenteredBinomial(eta)` / `ND.Uniform(-eta, eta)` directly.
(Dilithium rows are the MLWE key-recovery problem only; MSIS forgery is not covered.)

### Cost models and attacks

New estimator (`LWE.estimate(..., red_cost_model=..., deny_list=("arora-gb","bkw","bdd_mitm_hybrid"))`, i.e. attacks
usvp, bdd, bdd_hybrid, dual, dual_hybrid; before 2021-12-18 the individual `primal_usvp/primal_bdd/dual/dual_hybrid` functions are called):
`ADPS16_classical` (2^(0.292 beta)), `ADPS16_quantum` (2^(0.265 beta)), `MATZOV` (default since 2022-05), `ChaLoy21`
(quantum, since 2024-02), `Kyber_AGPS20` (the `RC.Kyber` model = Kyber round-3 spec model, since 2021-11), `BDGL16`, `CheNgu12` (enumeration).
Old estimator (`estimate_lwe(..., reduction_cost_model=...)`, attacks usvp, dec, dual): `BKZ.sieve` (0.292 beta + 16.4 + log2(8d)),
`BKZ.qsieve` (0.265 beta + 16.4 + log2(8d)), `BKZ.ADPS16` classical / quantum (core-SVP), `BKZ.enum`.
A model that does not exist at a commit is recorded as absent (no row). Per-estimate timeout 900 s (recorded as FAILURE row).

**Comparable over time**: `ADPS16_classical` and `ADPS16_quantum` are the same closed-form core-SVP cost in both repos
(the estimators differ only in beta / which attack is cheapest). `sieve`/`qsieve` (old) vs `BDGL16` (new) are both
0.292 beta + overhead sieving models but the overheads differ. `MATZOV`, `ChaLoy21`, `Kyber_AGPS20` only exist in the new repo.

### How it was run

Images (digests in `analysis/estimator_history/images.json`):
* `sagemath/sagemath:latest` = sha256:310dfe23fc786f3a5a06a7b0387c60201ec79b32c0db941b7624505ee5edb565 (Sage 10.x, py3) -- all lattice-estimator commits
* `sagemath/sagemath:9.3` = sha256:b50d44feb79e... -- lwe-estimator commits >= 2020-01-23 (after its Python-3 port)
* `sagemath/sagemath:8.9` = sha256:a75cbdb2bc1c... (Python 2.7) -- lwe-estimator commits 2017-07-07 .. 2020-01-22
* `sagemath/sagemath:7.6` -- lwe-estimator commits before 2017-07-07 ("import fix for Sage 8.0"; `erf` import breaks on Sage 8)

Per commit: `git archive <commit>` into a scratch dir, then
`docker run --rm --cpus 2 --memory 3g -v <checkout>:/work/repo:ro -v scripts:/work/scripts:ro -v results:/work/out --entrypoint sage <image> -python -u /work/scripts/run_{new,old}.py /work/repo /work/out/<commit>.json 900`.
Untrusted estimator code only ever ran inside these containers.

### CSV columns

`repo, commit, commit_date (committer date), selection (quarter:YYYYQn | keyword | head), commit_subject, param_set, cost_model, attack,
log2_rop, beta, d, sage_image, notes` -- `notes` carries `FAILURE[stage]: ...` for failed estimates; `log2_rop` is log2 of the
estimator's `rop` field. The "security estimate" for a (commit, param set, cost model) is the min of `log2_rop` over its attack rows
(`summary_tables.md`, second table).

## Known caveats

* lattice-estimator API churn is handled in `run_new.py` (`LWEParameters` vs `LWE.Parameters`, `NoiseDistribution` vs `ND`, cost models
  as functions (pre 2022-01-07) / callable objects / `RC.*` instances, `ADPS16(mode=)` moving from `__call__` to `__init__` on 2022-06-22,
  `LWE.estimate` only from 2021-12-18). Any commit where a lookup still fails has a FAILURE row rather than a silent gap.
* Old estimator before the 2017-06-04 refactor has a different API (`estimate_lwe(n, alpha, q, samples=, skip=)`, cost fixed to
  sieve-or-enum); those rows have `cost_model=legacy-default(sieve_or_enum)`.
* The 2017-07 old-estimator commit reports a markedly higher uSVP cost (Kyber512: beta 470, 2^142.7 ADPS16) than the 2018+ commits
  (beta 407, 2^118.8); this reflects the estimator's own change of the uSVP success condition / sample optimisation in that period, not a
  parameter change -- treat early-2017 points with that in mind.
* Old estimator "dual" is the plain dual attack (`dual_scale` for small secrets); new estimator "dual_hybrid" (MATZOV-style) has no
  pre-2021 counterpart, so the min-over-attacks curve mixes attack families across the repo boundary by construction.
* `rop` units: old `BKZ.sieve`/`enum` include a 2^16.4 clock-cycle constant and 8d SVP calls; ADPS16 core-SVP has none. Compare within a cost model only.
* Anything under 2^20 difference between adjacent commits can be optimisation/rounding noise of the estimator's search (beta/d grid).

## Headline numbers

See `summary_tables.md` (regenerated with the CSV). Sanity anchors from the finished runs: new estimator HEAD (2026-11-27),
Kyber512: ADPS16 classical core-SVP 2^115.5 (dual_hybrid, beta 395; usvp 2^118.6 at beta 406), MATZOV 2^139.7 (dual_hybrid, beta 387), ChaLoy21 2^102.8.
Old estimator 2018-06-22 (Sage 8.9), Kyber512: ADPS16 classical usvp 2^118.8 (beta 407), quantum 2^107.9 -- matching the Kyber spec's 2^118.
