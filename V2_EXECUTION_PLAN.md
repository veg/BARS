# BARS v2 Revision & Execution Plan

**Baseline preprint:** *Auditing biomedical literature with blinded AI peer review* — bioRxiv v1 ([`doi:10.64898/2026.11.02.763753v1`](https://doi.org/10.64898/2026.11.02.763753v1))  
**Repository baseline:** `veg/BARS` commits `c7b8f07` and `794a5f9` (1,714 unique papers, 1,778 catalog records, 1,874 `Gemini 4 Argon` full-text reviews)  
**Target release:** bioRxiv v2 + tagged `veg/BARS` release (`v2.0`)  
**Status:** Approved for execution (2026-12-30)

---

## Guiding Principles

1. **Archival immutability:** All 1,874 v1 `Gemini 4 Argon` reviews remain frozen and version-tagged as the historical baseline. Nothing is silently overwritten or deleted; superseded post-hoc-redacted files move intact to `archive/v1_posthoc_url_75/` with SHA-256 manifests.
2. **End-to-end experimental fixes over surface patches:** When a critique exposes an input, de-identification, or curation flaw, fix the upstream script, re-scrub the source XML, verify zero leaks, and re-run the stateless evaluation from scratch rather than patching finished review text.
3. **Full provenance transparency:** Both unguided LLM cohort-builder mistakes and agentic maintenance pitfalls encountered during v1 are documented openly as empirical findings and guardrails for AI-assisted research workflows.

---

## Workstream Summary

| ID | Workstream | Primary Feedback Addressed | Key Deliverable |
| :---: | :--- | :--- | :--- |
| **WS1** | Calibration provenance audit & Cohort A1 reclassification | J. J. Berg & G. Coop (Dec 2026); `Acrotona convergens` (PubPeer `#1`, Issue `#3`/`#28`) | Updated `cohorts_200.json`, `CALIBRATION.md`, Table S1 (`N_A1 = 50` raw vs. `N_A1 = 40` internal-flaw), Abstract/Table 1 wording |
| **WS2** | Independent human-verified validation cohort (`Cohort A2 / B2`, `N = 50`) | Berg & Coop; PubPeer `#1`, `#3`, `#5` | Pre-locked `calibration_v2/cohorts_v2_50.json` (`25` 2024–2026 technical retractions + `25` matched 0-overlap controls) |
| **WS3** | Model upgrade & cost-tier calibration (`Neon` & `Helium`) | `Gemini 4 Argon` deprecation (Nov 2026); Guardrail `#4` | `Gemini 4 Neon (High)` & `Gemini Helium (High)` runs on 30-paper repeatability anchor + `Cohort A2/B2` |
| **WS4** | Clean from-scratch re-runs of 75 URL-affected reviews & recognition metrics | Z. Hensel (PubPeer `#3`/`#5`, bioRxiv `Y76oOPlMEfGW9pvJ1jTCGg`, Dec 2026) | `archive/v1_posthoc_url_75/`, 75 fresh `Neon` re-runs, `"header-de-identified"` terminology, Discussion agent-failure guardrail |
| **WS5** | Consequentiality stratification of 385 open-review AI-only catches | Z. Hensel (Dec 2026) | 3-tier severity table + stratified `n = 50` human audit in Experiment 4 & Table S3 |
| **WS6** | `catalog.json` hygiene, ISSN venue mapping & era-stratified analyses | P. Avasthi ([`doi:10.5281/zenodo.24026815`](https://doi.org/10.5281/zenodo.24026815)) | Patched `update_leaderboard.py` (CI green), `sampling_mode`, `metadata/journal_venue_lookup.json`, era-stratified Fig. 6 & Tables S4/S6 |
| **WS7** | Forensic AI-auditing vs. epistemic peer-review framing | Public policy context (Dec 2026 NIH/ORI & automated fraud sweeps) | Dedicated Introduction + Discussion contrast in `main.tex` separating BARS from fraud-hunting sweeps |
| **WS8** | Public thread closure, `MANUSCRIPT_META_V2` blinded gate & release | All correspondents; GitHub Issues `#27–#36` | PubPeer/bioRxiv replies, Issue closures, blinded BARS v2 self-audit on compiled PDFs, bioRxiv v2 upload |

---

## WS1 — Calibration Provenance Audit & Cohort A1 Reclassification (`N = 200`)

**Problem identified:**
- In v1, Methods stated *"we assembled 200 articles"* without disclosing that an unguided LLM cohort-builder agent (`build_cohorts.py` and `expand_to_200.py`) nominated Cohorts A1 and B1 from a prompt specification to reduce human selection bias.
- Attaching `\cite{Berg2014}` (and other upstream-input studies) directly to a blanket description of papers *"formally retracted or disproven by later studies because of severe methodological errors"* mischaracterized sound theoretical/statistical frameworks whose empirical analyses consumed external datasets later found to be stratified.
- Full cross-checking of all 100 Cohort A1/B1 PMCIDs and titles against the cohort-builder's notes confirmed that Cohort B1 (`50/50`) is clean, while Cohort A1 contained 10 records that are not internally flawed primary empirical studies—and blinded full-text BARS refused to fail every one of them (`6.2–9.1/10`).

**Audit of the 10 non-internal Cohort A1 records:**

| ID | PMCID | Citation & Actual Content | Blinded BARS (`/10`) | Classification |
| :---: | :---: | :--- | :---: | :--- |
| `A24` | `PMC4125079` | Berg & Coop (2014) *PLOS Genet* — Sound `Q_X` polygenic-adaptation framework; upstream GIANT height summary stats later revised by Berg et al. (2019) *eLife* (`B18`, `9.2/10`) | **9.1** (*Exemplary*, `ANON_20`) | Sound method; upstream consortium input |
| `A11` | `PMC5182071` | Field et al. (2016) *Science* — Singleton Density Score; upstream GIANT height summary stats | **8.1** | Sound method; upstream consortium input |
| `A23` | `PMC3480734` | Turchin et al. (2012) *Nat Genet* — Standing-variation height test; upstream GIANT height summary stats | **7.4** | Sound method; upstream consortium input |
| `A30` | `PMC1863478` | Bakewell, Shi & Zhang (2007) *PNAS* — Standard PAML branch-site test; upstream `6×` draft chimp assembly error inflation | **7.4** | Sound method; upstream draft-assembly input |
| `A19` | `PMC7757858` | Nejman et al. (2020) *Science* — Human tumor microbiome; external low-biomass reanalysis concerns | **7.2** | Upstream/external reanalysis |
| `A07` | `PMC7199730` | van Dorp et al. (2020) *Infect Genet Evol* — Early SARS-CoV-2 homoplasies; cross-lab GISAID error metadata required | **6.6** | Cross-lab external database artifact |
| `A25` | `PMC3935878` | Rabosky (2014) *PLOS One* — BAMM diversification model; 2020 Louca–Pennell congruence-class theorem | **6.2** | Later mathematical non-identifiability |
| `A35` | `PMC7859469` | Sallard et al. (2021) *Environ Chem Lett* — Critical review / re-analysis article (*"Tracing the origins... a review"*) | **7.8** (`ANON_111`) | LLM cohort-builder genre mis-pull |
| `A42` | `PMC9488757` | Ledesma et al. (2022) *PLOS ONE* — Methodological *refutation* proving March 2020 BCG ecological claims were spurious | **7.3** (`ANON_139`) | LLM cohort-builder polarity mis-pull |
| `A36` | `PMC7077245` | Gralinski & Menachery (2020) *Viruses* — Jan 2020 overview (*"Return of the Coronavirus: 2019-nCoV"*); title collided with note naming Vilar & Iscla | **6.7** (`ANON_195`) | LLM cohort-builder title/PMCID mix-up |

*(Additional metadata notes to fix in `cohorts_200.json`: `A29` Rackaityte et al. 2020 [`7.3/10`] carried a cautious headline claim; `A14` `PMC7247990` [`2.1/10`] is Eaaswarkhanth et al. 2020, not Bhattacharyya et al.; `A41` `PMC7458444` [`5.8/10`] is Li, Giorgi et al. 2020 *Sci Adv*, not Lvov/Lau; `A43` `PMC7267326` [`4.2/10`] is Miyasaka 2020, not Kloc et al.)*

**Side-by-side Cohort A1 sensitivity (Table S1 target):**

| Cohort A1 Stratum | `N_A1` | Mean A1 | ROC-AUC (vs. B1) | `Se (<5.0)` | `Se (<6.0)` | `Se (<6.5)` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Raw agent-nominated Cohort A1 | 50 | 4.42 | 0.9662 | 66.0% | 76.0% | 80.0% |
| Excl. Berg & Coop 2014 (`A24`) only | 49 | 4.33 | 0.9780 | 67.3% | 77.6% | 81.6% |
| Excl. 3 GIANT upstream papers (`A11, A23, A24`) | 47 | 4.18 | 0.9832 | 70.2% | 80.9% | 85.1% |
| Excl. upstream (`7`) + agent mis-pulls (`A35, A36, A42`) | **40** | **3.68** | **0.9952** | **82.5%** | **95.0%** | **97.5%** |

**Actions:**
- Remove `A24` (Berg & Coop 2014), `A11` (Field et al. 2016), `A23` (Turchin et al. 2012), and the 3 mis-pulled papers (`A35, A36, A42`) from the `"Flawed Controls"` label and from any text implying methodological errors or refutation of the underlying frameworks.
- Retain all 50 raw agent-nominated rows in `cohorts_200.json` and Table S1 with an explicit `audit_status` field (`"internal_flaw"`, `"sound_method_upstream_input"`, `"external_reanalysis_or_congruence"`, `"cohort_builder_mispull"`).
- Update Abstract & Table 1 specificity phrasing to report both original pre-reclassification pilot specificity (`98.0%`, `50/51`, `PMC8135569` retained in B1) and strictly held-out Phase-2 specificity (`100.0%`, `25/25`, zero label changes).

---

## WS2 — Independent Human-Verified Validation Cohort (`Cohort A2 / B2`, `N = 50`)

**Purpose:** Provide a zero-degree-of-freedom, human-verified validation cohort with **0% author overlap**, **zero post-review relabeling**, and minimal pre-cutoff retraction recall.

**Design (`25 + 25 = 50` full-text open-access primary research articles):**
- **`Cohort A2` (`n = 25`):** Primary research articles published in **2024–2026** and formally retracted or issued Expressions of Concern in **2025–2026** specifically for **internal methodological, statistical, data-leakage, or experimental-control defects**.
  - *Exclusions:* image duplication/western-blot manipulation, plagiarism, fake peer review, paper-mill authorship disputes, or upstream external-consortium errors.
  - *Metadata recorded prior to review:* publication date, retraction/EoC date, retraction DOI, citation count (prioritizing low-visibility `<10`-citation studies), exact ground-truth flaw category.
- **`Cohort B2` (`n = 25`):** Matched 1:1 to `A2` by subfield, publication year (`2024–2026`), and approximate full-text word count, drawn from validated multi-cohort benchmarks, registered replications, or rigorous society-journal primary studies with **0% co-authorship overlap** with any BARS author.
- **Pre-lock rule:** Commit `calibration_v2/cohorts_v2_50.json`, scrubbed input files in `calibration_v2/papers_anon/`, and their SHA-256 manifest *before* executing any review. Run once under locked `REVIEW_TEMPLATE.md` (`v1.1`, `<5.0` and `<6.0` cutoffs) with **zero post-review label changes**.

---

## WS3 — Model Upgrade & Cost-Tier Calibration (`Gemini 4 Neon` & `Gemini Helium`)

**Context:** `Gemini 4 Argon` (`gemini-4-argon`), used for all 1,874 v1 reviews, was retired from Google AI Pro/Ultra/CLI catalogs in November 2026 (retained only on legacy Gemini Enterprise). Per Discussion Guardrail `#4`, upgrading models requires re-anchoring cutoffs against frozen controls.

**Models selected for v2 benchmarking:**
1. **`Gemini 4 Neon (High)` (`gemini-4-neon-high`):** Primary v2 frontier reasoning model.
2. **`Gemini Helium (High)` (`gemini-helium-high`):** High-efficiency fast execution model (quantifying accuracy/latency/cost scaling vs. frontier reasoning).

*(Note: Non-Google third-party model benchmarking is deferred to future work due to quota constraints; this limitation will be stated explicitly in v2 Methods.)*

**Evaluation matrix (`160` fresh stateless reviews total):**
- **30-paper Repeatability Anchor (`10 A1 + 10 B1 + 10 C1`):** `30 × 2 models = 60` reviews, measuring cross-generation agreement (`ICC(2,1)`, Pearson `r`, mean offset `Δ`, cutoff agreement at `<5.0` and `<6.0`) against frozen `Gemini 4 Argon` scores.
- **`Cohort A2 + B2` (`25 + 25 = 50` papers):** `50 × 2 models = 100` reviews, computing ROC-AUC, `Se (<5.0 / <6.0)`, `Sp (<5.0 / <6.0)`, defect-match recall on `A2`, and token/wall-clock cost per paper.
- Record `model`, `effort`, `rubric_commit`, `review_date`, `input_tokens`, and `output_tokens` directly in `catalog.json`.

---

## WS4 — Clean From-Scratch Re-Runs of 75 URL-Affected Reviews & Recognition Quantification

**Actions:**
1. **Archive and re-run from scratch:** Move the 75 early v1 reviews whose third-party `github.com/<org>/<repo>` URLs were redacted post-hoc in commit `a61d8eb` (enumerated in `blinding_url_sensitivity.json`) to `archive/v1_posthoc_url_75/` with checksums. Re-extract and re-scrub all 75 source manuscripts from raw JATS XML using hardened `scripts/build_deidentified.py` (`794a5f9`, including XML author-line verification for `SP_ANON_089` plus personal-host, reporting-summary, and inline IRB/MTA redaction). Verify `0` blinding leaks via `scripts/verify_review_facts.py`, then re-run all 75 reviews blind from scratch on `Gemini 4 Neon (High)` and report side-by-side comparison vs. the archived `Gemini 4 Argon` reviews.
2. **Terminology & recognition quantification:**
   - Replace `"strictly blinded"` in repository docs (e.g., `PEER_REVIEW_VALUE_ADDED.md`) and manuscript prose with **`"header-de-identified"`**.
   - Quantify residual ecosystem recognition explicitly alongside memory-free controls: `108/164` (`65.9%`) software-ecosystem reconstruction in S.L.K.P.'s self-audit alongside the `N = 55` software-free subset (`8.40` vs. `7.08`, `Δ = +1.32`, `p = 0.0038`); `92.4%` decade-inference rate in Experiment 5 (`partial r = -0.009, p = 0.83`); and accurate wording on *Brian et al. (2026)* noting that trial acronyms were stripped from titles (e.g., `T03`) while identifying drug codes (`MIL62`, `COMP360`) and comparator trial names were retained.
3. **Discussion Guardrail — Failure Modes of Undersupervised Research Agents:**
   - Add a dedicated paragraph documenting three empirical failure modes encountered during BARS construction and maintenance:
     1. *Parametric-memory curation shortcuts* (WS1: cohort-builder lumping sound frameworks/refutations into Cohort A1 vs. full-text BARS grading them `6.2–9.1/10`).
     2. *Minimal-patch maintenance reflexes* (`a61d8eb` post-hoc URL redaction inside finished reviews instead of end-to-end input re-scrubbing and re-execution).
     3. *Redaction-triggered identifier guessing* (`0.99%` of early reviews prior to format-preserving scrubbing and automated verification gates).

---

## WS5 — Consequentiality Stratification of Open-Review AI-Only Catches (`N = 385`)

**Goal:** Address whether BARS's extra catches beyond human referees are consequential methodological defects rather than minor typos.

**Protocol:**
- Classify all `385` text-verified Experiment 4 `ai_only_critical_catches` into three mutually exclusive tiers:
  - **Tier 1 — Conclusion-threatening design/statistical flaw:** pseudoreplication, train-test/normalization leakage, missing negative/batch controls, invalid statistical estimator, inverted effect-size/CI math, or contradicted headline claim.
  - **Tier 2 — Substantive analytical/scope limitation:** unadjusted multiple testing on secondary claims, unpropagated intermediate uncertainty, missing sensitivity check, or overbroad generalization.
  - **Tier 3 — Localized numerical/reporting discrepancy:** minor text-vs.-table mismatch, rounding/unit typo, missing denominator, or incomplete parameter documentation.
- Validate classification via independent human audit on a stratified random subsample (`n = 50`), reporting inter-rater agreement and tier percentages in Experiment 4 and Supplementary Table S3.

---

## WS6 — `catalog.json` Hygiene, Canonical ISSN Venue Mapping & Era-Stratified Analyses

**Repository schema fixes (`scripts/update_leaderboard.py` & CI):**
1. Preserve/populate the backfilled `c7b8f07` metadata fields (`model`, `rubric_commit`, `review_date`, and `PAIR_17–20` `doi`) inside `scripts/update_leaderboard.py` so `.github/workflows/check-ledger.yml` (`python3 scripts/update_leaderboard.py && git diff --exit-code index.json catalog.json README.md`) passes cleanly.
2. Add an explicit `sampling_mode` enum to every catalog record:
   - `"random_everyday"` (35-year trend, Cohort C, OOD, 8-field expansion)
   - `"targeted_open_review"` (`open_review_exp`, no longer pooled under an ambiguous `is_wild: true`)
   - `"paired_preprint_published"`
   - `"curated_control_flawed"` (`Cohort A1` internal + `Cohort A2`)
   - `"curated_control_upstream_or_mispull"` (`10` reclassified `A1` records)
   - `"curated_control_sound"` (`Cohort B1` + `Cohort B2`)
   - `"career_self_audit"`
   - `"community_request"`
3. Create and commit `metadata/journal_venue_lookup.json` mapping normalized journal titles and ISSNs to canonical publisher names and `venue_tier`, eliminating substring inconsistencies (e.g., *Nature Communications* mislabeled `Megajournal`, *MDPI* sub-titles mislabeled `Selective / Established`).

**Manuscript & Supplement additions (citing Avasthi 2026, `doi:10.5281/zenodo.24026815`):**
- Per-journal, era-stratified megajournal comparison (*PLOS ONE* `2008–2015` `6.49` vs. `2020–2025` `4.71`, alongside *Scientific Reports*, *Frontiers*, *MDPI*, *PeerJ*, and *BMC*) with sample sizes and 95% CIs.
- Explicit calendar-year histogram for Experiment 5 documenting the `2016–2019` Europe PMC sort gap (plus optional even-year top-up across `2016–2019`).
- Era-stratified / year-adjusted columns or panels for Figure 6 and Tables S4 & S6.
- Brief Discussion outlook (2 sentences) noting complementary AI-assisted literature synthesis applications (e.g., checking whether public data already resolve open hypotheses posed in Discussion sections).

---

## WS7 — Forensic AI-Auditing vs. Blinded Epistemic Peer Review

**Context & motivation:** Automated literature-auditing initiatives have proliferated across metascience and policy—from rule-based numeric checks (`statcheck`, `GRIM`) and image-duplication scanners to crowdsourced LLM error hunts (*Black Spatula Project*, *YesNoError*) and December 2026 repository-scale sweeps for pseudorandom-number-generator (`np.random.seed(42)`) outputs and duplicated tables (*Blacklight Science*, *Science Audit*), which prompted NIH Director Jay Bhattacharya's December 2026 pledge of Office of Research Integrity (ORI) fraud referrals and grant clawbacks. In v2 `paper/main.tex` (Introduction and Discussion), we explicitly distinguish BARS from these forensic fraud-hunting efforts across three dimensions:

1. **Epistemic validity vs. misconduct detection:** Forensic sweeps target *data fabrication, synthetic placeholders, duplicated numbers, or arithmetic typos*. BARS does not hunt for fraud or inspect raw spreadsheets and images for PRNG seeds; a low BARS score diagnoses methodological, statistical, control, or claim-alignment defects rather than misconduct. Studies built on 100% authentic, honestly collected measurements still fail (`<5.0`) when they pseudoreplicate single-cell observations across two patients, omit negative extraction controls, leak test information, or claim clinical efficacy from unvalidated docking—explaining why 54% of recent open-access papers fail on core rigor, orders of magnitude above the small fraction attributable to deliberate fraud.
2. **Calibrated specificity and header-de-identification vs. uncalibrated dragnets:** Uncalibrated "find flaws" LLM sweeps suffer 25%–29% false-positive rates on clean clinical trials (*Brian et al.* 2026) and risk reputational collateral damage when unverified public dumps conflate benign simulation/placeholder artifacts with falsification. BARS operates under header-de-identification and is anchored to **0% false rejections (`<5.0`) on verified Sound Controls** (`100%` specificity).
3. **Constructive, confidential pre-publication quality floor vs. punitive post-publication enforcement:** Rather than retrospective "gotcha" sweeps aimed at retractions or ORI clawbacks, BARS serves as a 4-cent confidential pre-submission and editorial quality floor providing five actionable *WHY/WHAT/HOW* fixes using the authors' existing data (illustrated by our 238-paper career self-audit and `MANUSCRIPT_META` self-audit). Punitive enforcement against rare bad actors cannot solve an ecosystem incentive problem driven by megajournal volume and formulaic study templates.

---

## WS8 — Public Thread Closure, `MANUSCRIPT_META_V2` Blinded Gate & Release Checklist

1. **Automated CI gate (all green before tagging `v2.0`):**
   - `python3 -m py_compile scripts/*.py`
   - `python3 scripts/update_leaderboard.py && git diff --exit-code index.json catalog.json README.md`
   - `python3 scripts/lint_reviews.py --strict-score`
   - `python3 scripts/verify_review_facts.py`
   - `python3 scripts/verify_repeatability_and_calibration.py`
2. **Pre-submission blinded self-audit (`MANUSCRIPT_META_V2`):**
   - Extract and de-identify the compiled v2 `main.pdf` + `supplement.pdf`, run a fresh stateless BARS review on `Gemini 4 Neon (High)`, resolve verified issues, and archive `MANUSCRIPT_META_V2` + review in `veg/BARS`.
3. **External communication & repository housekeeping:**
   - Post concise replies on PubPeer (`A0AB12024A439CB30EF5A1E65ACF8C`) and bioRxiv Hypothes.is (`Y76oOPlMEfGW9pvJ1jTCGg` + Avasthi reanalysis).
   - Close GitHub Issues `#27` (after adjudication review) and `#28` (linking to PubPeer `#4` and v2), and triage queued community review requests `#29–#36`.
   - Upload v2 preprint to bioRxiv, tag `v2.0` on `veg/BARS`, and send the live v2 link and diff summary to J. J. Berg & G. Coop.
