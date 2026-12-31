# Review of ANON_99

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **3.9 / 10.0** (Flawed / Overstated) | **Scientific Core Score:** **2.6 / 8.0**  
* **Score Breakdown:** Rigor: 1.2/3.5 | Claims: 0.8/2.5 | Biology: 0.6/2.0 | Reproducibility: 1.3/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The manuscript claims that the human placenta carries a resident, low-abundance, metabolically active microbiome that resembles the oral microbiome. It also claims that this community differs by preterm birth and by a remote history of antenatal infection. Placental tissue came from 320 deliveries in a biobank, arranged as two 1:1 matched case-cohort sets (preterm <37 weeks, and first or early second trimester infection). All 320 samples were profiled by 454 16S V1–V3 sequencing. A random subset of 48 was profiled by Illumina WGS, with a mean of 26.5 million reads per sample and more than 99% human reads. WGS taxonomy came from MG-RAST best-hit classification. Function came from HUMAnN and MG-RAST KEGG mapping. These profiles were compared with HMP reference data (MetaPhlAn and HUMAnN) at phylum level using Bray-Curtis, Jaccard, Kulczynski and SourceTracker. Reported results:

- The placenta is closest to oral sites (Bray-Curtis <0.3), and SourceTracker assigns a mean of 90% to oral sources.
- Weighted UniFrac PERMANOVA separates preterm from term (P = 0.001, PERMDISP P = 0.855).
- Unweighted UniFrac PERMANOVA separates remote infection history (P = 0.006, PERMDISP P = 0.07).
- LEfSe and Boruta select taxa and pathways (e.g., *Burkholderia*, *Paenibacillus*, *Streptococcus*, *Acinetobacter*, LPS biosynthesis).

16S reads are in SRA. WGS data are in a controlled-access human genomic repository. No analysis code or processed tables are provided.

The cohort is clinically well characterized, specimen collection was standardized, and the question matters. The headline conclusions, however, rest on a low-biomass signal whose separation from reagent, laboratory and classification artifacts is not shown:

- **Thin contamination controls.** There was one extraction blank per 11 samples, and only "a subset" was sequenced. For 16S, the only stated evidence is a gel and the statement that "no 16S sequences were generated". No WGS blank data are reported.
- **No bacterial quantification.** Bacterial load is never measured by qPCR in samples versus blanks.
- **Permissive classification.** MG-RAST used e-value ≤ 1, ≥ 50% identity and ≥ 15 alignment length, applied to reads that are more than 99% human.
- **Implausible taxa.** Several of the discriminating taxa are known reagent or environmental contaminants or have implausible ecologies.
- **Confounded comparison.** The cross-body-site comparison mixes classification pipelines (MG-RAST vs MetaPhlAn) and sequencing laboratories at the coarsest taxonomic level.

The case-cohort analyses also have design inconsistencies:

- Preterm cases are said to be matched for gestational age.
- Different UniFrac variants are used for the two outcomes without justification.
- The two overlapping exposures are not modeled jointly.
- Multiple-testing control is not reported for the LEfSe and Boruta features.

Part of this can be fixed computationally: re-classify with stringent parameters and a common pipeline, apply formal decontamination using the sequenced blanks, and run a joint PERMANOVA. A convincing demonstration of a resident placental community would need new data: sequenced extraction and PCR blanks for every batch, 16S qPCR against blanks, and ideally viability or imaging evidence. The causal and transmission language (hematogenous oral seeding) should be removed or clearly marked as speculative.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **The placenta harbors a unique, resident, low-abundance commensal microbiome: Methodologically Flawed.**  
  The evidence is sequence detection in tissue that yields more than 99% human reads. The controls do not exclude reagent or laboratory DNA:
  - **Few blanks, not all sequenced.** There was one blank per 11 extractions, and only a subset was sequenced.
  - **Gel-based 16S negatives.** "No 16S sequences" were generated from nontemplate controls, which is supported only by a gel (fig. S4). A sequenced blank normally yields some reads. Reporting zero means no read-level contaminant profile exists to subtract.
  - **No WGS blanks.** No WGS blank reads or contaminant list are reported.
  - **Loose matching.** MG-RAST settings of e ≤ 1, 50% identity and 15-residue alignments are loose enough for residual human or low-complexity reads to be assigned to bacteria.
  - **Implausible taxa.** Discriminating taxa include *Burkholderia*, *Paenibacillus*, *Acinetobacter* and Actinomycetales, which are frequent kit and reagent contaminants. They also include *Thioalkalivibrio* (a haloalkaliphilic sulfur oxidizer) and *Pseudoalteromonas* (marine). These are not plausible placental residents and point to contamination or misclassification.
  - ***E. coli* dominance.** *E. coli*, the most abundant species, is also a known contaminant of molecular-biology enzymes.
  - **Unmeasured biomass.** The estimate of 0.002 mg bacterial DNA per g tissue is derived from read counts, not measured. Without 16S qPCR in samples versus blanks, the claim of signal above background cannot be assessed.
  
  The Discussion says triplicate extraction, WGS and a large sample size "overcome" contamination risk. None of these removes a systematic reagent signal, because replicates of a contaminated workflow reproduce the contaminant.

* **The placental microbiome is most similar to the oral microbiome and is likely seeded by hematogenous spread of oral bacteria: Overstated.**  
  - **Coarse and confounded comparison.** Similarity is computed on phylum-level relative abundance. Placental profiles come from MG-RAST best-hit on M5NR, while HMP profiles come from MetaPhlAn marker genes from different laboratories and sequencing runs. Pipeline and batch differences are fully confounded with body site.
  - **Weak signal at phylum level.** Oral sites are dominated by Proteobacteria and Firmicutes, as is a typical reagent-contaminant profile. Phylum-level resemblance therefore cannot tell an oral origin from a contaminant origin.
  - **SourceTracker had no contaminant source.** The 90% "oral" assignment was apparently run without extraction blanks or reagent controls as a candidate source. It can only distribute reads among the sources it is given.
  - **Inconsistent threshold.** The Results and Abstract use Bray-Curtis <0.3, while the Fig. 1 legend uses <0.2.
  - **Cross-platform concordance is weak.** It is reported as r = 0.56 at phylum level, which the Discussion calls "strong concordance". Correlations over a handful of phyla are dominated by the one or two most abundant phyla.
  - **Unsupported mechanism.** The hematogenous-transmission conclusion ("the placental microbiome is likely established by hematogenous spread of oral microbiota") rests on murine and case-report literature, not on any analysis in this study. No strain-level or paired oral–placental sampling was done.

* **Placental community structure is associated with preterm birth (PERMANOVA P = 0.001): Fragile.**  
  - **Design contradiction.** The Methods say all case-cohort subjects were matched for gestational age, yet preterm status is defined by gestational age. It is unclear what the control group is.
  - **Confounding.** Gestational age is linked to labor characteristics, delivery logistics, placental mass and possibly processing batch. Extraction and 454-run batch allocation by case status is not reported.
  - **Metric choice looks post hoc.** Weighted UniFrac is used here and unweighted UniFrac for infection, with no stated rationale. If both metrics were tested for both outcomes, the reported P values need correction.
  - **P values disagree between sections.** The Results give P = 0.001, while the Discussion gives "P < 0.001".
  - **Overlapping exposures not modeled jointly.** The Methods allow overlap between the two case definitions, but no joint model (e.g., `adonis` with preterm + infection + delivery mode + batch) is presented.
  - **Unstated group sizes.** Group sizes for each PERMANOVA are not given.
  - **Underpowered WGS feature selection.** Boruta on the WGS subset compares about 16 preterm samples with the remainder of n = 48, with no repeated cross-validation or FDR. The Fig. 3C link between pathways and gestational age is visual (heat-map ordering), not tested.

* **Remote antenatal infection (mainly first-trimester UTI) structures the placental microbiome, with LPS-pathway enrichment: Fragile.**  
  - **Borderline dispersion test.** With PERMANOVA P = 0.006 and PERMDISP P = 0.07, a dispersion contribution cannot be excluded.
  - **Covariate nulls over-interpreted.** GBS status, infant sex, BMI and delivery mode were tested with no correction. Their non-significance is presented as evidence that these factors do not structure the community, which treats a failure to reject the null as evidence for it.
  - **Permissive LEfSe settings.** LEfSe was run with an LDA threshold of 2.0 and Kruskal-Wallis α = 0.05, with no FDR, in about 16 vs 32 samples.
  - **Contaminant-type taxa.** The selected taxa include implausible environmental genera.
  - **Antibiotic confounding.** The authors acknowledge confounding by antibiotic exposure, but the Discussion still calls a misclassified association "unlikely" on the strength of the observed association, which is circular.
  - **Pathway result is not independent.** LPS biosynthesis enrichment is expected whenever Gram-negative reads (including contaminant Proteobacteria) are more abundant, so it does not independently confirm the taxonomic result.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Establish Signal Above Background with Sequenced Negative Controls and Quantification
* **WHY:** In samples with more than 99% host DNA, reagent and laboratory DNA can make up most or all of the bacterial reads. A gel-negative blank does not rule this out.
* **WHAT:** Read-level contaminant profiling for both 16S and WGS, formal decontamination, and absolute quantification.
* **HOW:**
  - Sequence every extraction blank and PCR no-template control (spread across all extraction batches and runs) to the same depth as the samples. Report their read counts and taxa.
  - Apply prevalence- and frequency-based decontamination (e.g., the `decontam` approach) and re-run every downstream analysis on the decontaminated tables.
  - Run 16S qPCR on all samples and blanks, and report copies per mg of tissue relative to blanks.
  - Report how many samples exceed blank levels by a pre-specified margin.
  - Add a contaminant source (blanks) to SourceTracker and report the share assigned to it and to "unknown".

#### 2. Use Stringent, Harmonized Classification for Cross-Site Comparisons
* **WHY:** The MG-RAST settings (e ≤ 1, 50% identity, 15-residue alignment) are permissive. Comparing MG-RAST profiles with MetaPhlAn profiles confounds pipeline with body site.
* **WHAT:** Re-classify placental WGS reads with the same tool and version used for the HMP reference, at genus/species level, after stringent host removal.
* **HOW:**
  - After BMTagger, run a second host-depletion pass (e.g., alignment to GRCh38 plus decoys) and remove low-complexity reads.
  - Process placental and HMP raw reads together through MetaPhlAn (or Kraken2 with confidence filtering), using identical parameters.
  - Recompute Bray-Curtis and Jaccard at genus level, with bootstrap intervals on the distances.
  - Report the number of bacterial reads per sample after filtering. If many samples have very few reads, state that.

#### 3. Re-specify the Case-Cohort Models and Control Multiplicity
* **WHY:** The gestational-age matching is contradictory, the overlapping exposures are analyzed separately, the UniFrac variant changes between outcomes, and feature selection is uncorrected.
* **WHAT:** One pre-specified multivariable model, explicit sample sizes, and multiplicity control.
* **HOW:**
  - Clarify the matching variables for each case-cohort set and report group sizes for every test.
  - Fit `adonis2` with preterm status, infection history, delivery mode, extraction batch and sequencing run as terms. Report it under both weighted and unweighted UniFrac and Bray-Curtis.
  - Apply BH correction across LEfSe and Boruta features, and report Boruta stability under repeated subsampling.
  - Test the Fig. 3C pathway–gestational-age relationships formally (e.g., per-pathway rank correlation with FDR).

#### 4. Align Claims with Evidence
* **WHY:** The Abstract and Discussion describe a resident, metabolically rich, orally seeded community. The data are compositional sequence detections with unresolved contamination risk and no viability, imaging or transmission evidence.
* **WHAT:** Recast the findings as bacterial DNA signatures detected in placental tissue, and remove mechanistic transmission and clinical-translation claims.
* **HOW:**
  - Replace "harbors a unique microbiome" and "likely established by hematogenous spread" with conditional language.
  - Drop the inference that periodontal therapy fails because "the pathophysiology would be long established".
  - Remove "metabolically rich": gene-family presence from fewer than 1% of reads does not show metabolic activity.
  - Describe r = 0.56 as moderate.
  - State explicitly that non-significant covariates are not evidence of no effect.

#### 5. Technical, Mathematical, and Editorial Cleanup
* **WHY:** Internal inconsistencies weaken confidence in the reported analyses.
* **WHAT & HOW:**
  - Results, baseline characteristics: "P = 0 001" should be "P = 0.001".
  - Fix the Bray-Curtis threshold (0.3 in the text vs 0.2 in the Fig. 1 legend).
  - Reconcile the preterm PERMANOVA P value (0.001 in the Results vs <0.001 in the Discussion).
  - Introduction: "Bacteroides" is listed as a phylum; it should be Bacteroidetes.
  - 16S Methods: the positive and negative controls are given in reversed order ("no template … and known 16S … were used as positive and negative controls").
  - Methods: preterm cases cannot be "matched for gestational age". Correct the matching description.
  - Discussion: "limit bias reduction" should be "reduce bias".
  - Discussion: "gross morphologic evidence (far below our … detection threshold)" is self-contradictory. Clarify.
  - Check reference assignments:
    - Ref. 17 is cited for both neonatal gut composition and placental integrity.
    - Ref. 18 is cited for both neonatal Firmicutes/Tenericutes and basal-plate bacteria.
    - Early-onset sepsis is cited as ref. 39 in the Results but ref. 37 in the Discussion.
    - Ref. 4 is cited for the gravid vaginal microbiome, AbundantOTU and UTI definitions.
    - MG-RAST is cited as both ref. 30 and ref. 56.
  - Report the number of 16S reads per sample after filtering and the OTU counts.
  - Report the infection case count (68 STI + 52 UTI) against the cohort size.
  - Specify the Boruta parameters.
  - Deposit the processed OTU, taxonomy and pathway tables, the clinical-metadata key (de-identified) and the analysis scripts. Data deposition in SRA and in a controlled-access genomic repository is appropriate and receives full credit, but the downstream statistical code is not available.
