# Review of SP_ANON_096

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **6.0 / 10.0** (Mixed / Salvageable) | **Scientific Core Score:** **4.6 / 8.0**  
* **Score Breakdown:** Rigor: 1.8/3.5 | Claims: 1.5/2.5 | Biology: 1.3/2.0 | Reproducibility: 1.4/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

This correspondence presents a two-stage public computational platform hosted across three federated Galaxy instances (US, EU, and Australia) backed by public research infrastructure (XSEDE, ELIXIR, and Nectar Cloud) for SARS-CoV-2 deep-sequencing analysis. Stage 1 chains open-source utilities packaged via BioConda into four primary variant-calling workflows plus Reporting and Consensus workflows to generate standardized allelic variant (AV) tables and consensus genomes from raw sequencing reads; Stage 2 provides browser-based notebooks and an interactive dashboard for downstream visualization and temporal AV tracking. To demonstrate scalability and utility, the authors apply the platform to two public Illumina datasets: 619 early-transmission samples from the Boston area (`PRJNA622837`) and roughly 100,000 surveillance samples from COG-UK (`PRJEB37886`). Workflows, notebooks, processed outputs, and the dashboard are referenced through a public project portal, though workflow parameters, sample freeze lists, and analytical results are deferred to Supplementary Tables 1–3 and Supplementary Figs. 1–3 rather than quantified in the main text.

Lowering computational barriers and preserving raw-read provenance across federated public infrastructure addresses a real operational gap in global pathogen surveillance. As presented, however, the manuscript lacks the quantitative validation needed to support either its variant-calling reliability or its biological interpretation of minor AVs. The main text reports no accuracy benchmarks against established pipelines or ground-truth controls, no empirical validation of the Oxford Nanopore Technologies (ONT) workflow advertised in Fig. 1, no throughput or failure-rate metrics to substantiate capacity claims, and no statistical or technical controls separating true intra-host variation from amplicon, cross-contamination, and multi-center batch artifacts. These gaps can be resolved without generating new sequencing data by adding benchmark comparisons on existing public truth sets and technical replicates, reporting pipeline performance and QC attrition statistics, incorporating artifact and batch stratification into Stage 2 analyses, and tightening overbroad capacity and biological claims.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **Standardized, raw-read-traceable variant and consensus workflows deployed on federated public compute: Well Supported (for Illumina architecture), Unvalidated (for ONT and accuracy).**  
  Integrating BioConda-packaged tools across three public Galaxy instances provides a transparent, reproducible framework that links variant tables and consensus sequences back to raw reads. However, the main text omits tool names, versions, allele-frequency thresholds, and quality-filtering rules (deferring them to Supplementary Table 1), and applies a generic step list including "deduplication" across all four primary workflows without clarifying how amplicon sequencing (where coordinate-based PCR deduplication is inappropriate) is distinguished from metagenomic or hybrid-capture data. Moreover, Fig. 1 explicitly includes ONT alongside Illumina paired-end and single-end pipelines, yet both illustrative datasets (`PRJNA622837` and `PRJEB37886`) are Illumina-only, leaving ONT performance entirely untested.

* **Platform capacity ("effectively unlimited computation" and "hundreds of thousands of complex analyses per month") and operational scalability: Moderately Supported.**  
  Processing ~100,000 COG-UK Illumina runs demonstrates substantial operational throughput on real surveillance data. Nonetheless, describing multi-tenant public compute with a default 250 Gb disk allocation as "effectively unlimited computation" overstates practical resource limits (job queues, concurrency caps, and storage ceilings), and no runtime, memory, queue-latency, or job-failure metrics are reported in the main text to verify monthly capacity or show how non-privileged external users perform relative to automated internal processing.

* **Co-occurring low-frequency AVs and polyclonal antibody escape mutations reflect shared intra-host dynamics: Fragile.**  
  Although hedged with cautious phrasing ("may reflect," "suggesting possible"), the biological interpretation of non-random associations among common low-frequency AVs across `PRJNA622837` and `PRJEB37886` is highly vulnerable to technical confounding. Large multi-center amplicon cohorts such as COG-UK combine different sequencing centers, primer schemes, library protocols, and Ct ranges; recurrent low-frequency AVs and their co-occurrence frequently arise from untrimmed primer mismatches, amplicon-specific error hotspots, strand bias, plate-level cross-contamination, index hopping, or mixed infections rather than shared intra-host evolution—particularly given the narrow empirical transmission bottleneck of SARS-CoV-2. No technical replicates, contamination filters, batch-stratified sensitivity analyses, or statistical test outputs are reported in the main text.

* **Minor AV surveillance provides early warning of variants with altered pathogenicity, vaccine sensitivity, or drug resistance: Overstated.**  
  Preserving sub-consensus allele frequencies is a sensible prerequisite for studying intra-host diversity, and the claim is framed conditionally ("could yield early warnings"). Still, no retrospective lead-time evaluation, positive predictive value, or false-alarm rate is provided to show that minor AV signals in `PRJNA622837` or `PRJEB37886` predict subsequent lineage emergence better than consensus surveillance or avoid drowning in technical noise.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Benchmark Stage 1 Variant-Calling Accuracy Across Illumina and ONT Pipelines
* **WHY:** Without baseline comparisons or ground-truth controls, readers cannot judge the sensitivity, precision, or minor-allele false-positive rate of the four primary workflows—especially for low-frequency AVs and higher-error ONT reads.
* **WHAT:** Add a concise quantitative benchmark comparing Stage 1 consensus and sub-consensus AV calls against existing validated SARS-CoV-2 pipelines (such as those cited in refs 2 and 3), synthetic viral RNA mixtures or technical replicates, and at least one public ONT dataset.
* **HOW:** Run the existing Galaxy workflows on (a) public paired technical replicates from `PRJNA622837` or `PRJEB37886` to measure inter-replicate minor-AV concordance across allele-frequency bins (e.g., 1–5%, 5–20%, 20–50%), (b) existing official COG-UK consensus genomes and published Boston iSNV calls (`ref 7`) to report consensus agreement and iSNV overlap, and (c) a public ARTIC ONT validation dataset (with matched Illumina controls where available). Report precision, recall, and minimum reliable allele frequency per sequencing technology in a compact summary table.

#### 2. Control for Amplicon, Batch, and Cross-Contamination Artifacts in Low-Frequency AV Analyses
* **WHY:** Treating co-occurring low-frequency AVs across ~100,000 pooled multi-center samples as evidence of shared intra-host dynamics risks mistaking primer artifacts, sequencing-center batch effects, and index hopping for biological selection.
* **WHAT:** Clarify protocol-specific preprocessing (especially primer trimming versus PCR deduplication) and test whether low-frequency AV co-occurrence persists after accounting for sequencing center, amplicon scheme, read depth, and strand bias.
* **HOW:** Explicitly document in the main text and Fig. 1 which of the four primary workflows disable coordinate-based deduplication for amplicon data. In the Stage 2 notebooks for `PRJEB37886`, stratify recurrent minor AVs and co-occurrence statistics by sequencing center, submission batch, coverage depth, and amplicon primer-binding overlap, and apply standard strand-bias and minimum-depth/allele-frequency filters before reporting non-random associations or antibody-escape minor variants.

#### 3. Quantify Compute Throughput, Queue Performance, and Sample Attrition
* **WHY:** Assertions of "effectively unlimited computation" and "hundreds of thousands of complex analyses per month" cannot be verified without empirical runtime and resource statistics, and "~100,000 samples" obscures how many runs failed QC or coverage thresholds.
* **WHAT:** Report exact sample counts, QC pass/fail attrition, median wall-clock runtimes, and storage consumption per sample across the three public Galaxy instances.
* **HOW:** Extract execution logs from the `PRJNA622837` and `PRJEB37886` production runs to report: exact accession freeze date, total runs attempted vs. runs passing consensus and AV-calling QC, median CPU-hours and wall-clock time per sample (broken down by Illumina PE/SE and ONT), and the number of typical SARS-CoV-2 samples that fit within the default 250 GB user quota before storage expansion is required.

#### 4. Align Capacity and Early-Warning Claims with Demonstrated Evidence
* **WHY:** Claiming "effectively unlimited computation" and framing unvalidated minor-AV tracking as an early-warning system for altered pathogenicity, vaccine escape, or drug resistance exceeds what is demonstrated by descriptive snapshots of two datasets.
* **WHAT:** Temper resource-limit phrasing and reframe the minor-AV findings as hypothesis-generating observations pending artifact validation and retrospective lead-time testing.
* **HOW:** Replace "effectively unlimited computation" with concrete per-user concurrency and storage policies (noting that quotas can be expanded on request). Explicitly note in the penultimate and final paragraphs that detecting shared intra-host dynamics or early-warning signals from minor AVs requires stringent artifact filtering and retrospective predictive benchmarking, which remain active next steps rather than demonstrated capabilities of the current release.

#### 5. Technical, Archival, and Editorial Cleanup
* **WHY:** Unit errors, unencrypted URLs, unversioned live-portal links, and sparse methodological reporting in the main text hinder long-term reproducibility and reader verification.
* **WHAT & HOW:**
  * Correct `"250 Gb"` to `250 GB` (gigabytes) in paragraph 3, assuming disk storage is measured in bytes rather than bits.
  * Update the three Galaxy instance URLs in paragraph 3 from `http://` to `https://` for consistency with the portal link and current security standards.
  * Archive the exact Stage 1 workflow definitions (with pinned BioConda tool versions), Stage 2 notebooks, and the exact `PRJEB37886` accession freeze list under persistent versioned DOIs (e.g., WorkflowHub/Dockstore and Zenodo) rather than relying solely on a mutable project website URL.
  * Expand the Fig. 1 legend and paragraph 4 by one or two sentences to name the core Stage 1 mapper and variant caller(s), minimum allele-frequency cutoff, and exact mapping between the four primary workflows and sequencing library types (Illumina amplicon PE/SE, Illumina metagenomic/capture, and ONT).
