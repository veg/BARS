# Review of ANON_63

**Manuscript Title:** [REDACTED FOR BLINDED REVIEW]  
**Authors:** [REDACTED FOR BLINDED REVIEW]  
**Journal / Preprint:** [REDACTED FOR BLINDED REVIEW]  
**Overall Score:** **1.5 / 10.0** (Fundamentally Invalid) | **Scientific Core Score:** **1.2 / 8.0**  
* **Score Breakdown:** Rigor: 0.5/3.5 | Claims: 0.3/2.5 | Biology: 0.4/2.0 | Reproducibility: 0.3/2.0

---

### 1. SUMMARY AND OVERALL IMPACT STATEMENT

The manuscript asks whether gut microbiome composition is linked to de novo fatty acid synthesis in patients with drug-resistant tuberculosis. It enrolled 62 patients at one hospital between March and September 2019 (11 pre-XDR-TB, 23 RR-TB, 28 MDR-TB) and 5 healthy controls. For the microbiome analysis, 300 mg of faeces from each group was pooled and sequenced. Reads were classified with the RDP classifier (v2.10.1, confidence > 0.8) and summarised as α-diversity indices (Chao1, ACE, Shannon, Simpson) and relative abundances at phylum, order and family level (Figures 1–5). Blood mRNA of ACC1, FASN and CPT1A was measured by qRT-PCR and normalised to GAPDH (ΔCt; Figure 6). The headline findings are that the ACC1/GAPDH and FASN/GAPDH ratios fall in the order MDR-TB > pre-XDR-TB > RR-TB > controls; that Firmicutes rise in RR-TB, Proteobacteria in RR-TB and MDR-TB, and Verrucomicrobiales (41%) in pre-XDR-TB; and that Bacteroidetes/Bacteroidales/Bacteroidaceae are "the most important correlations" with enhanced fatty acid synthesis. Raw data are available only "on reasonable request". No sequence accession and no analysis code are provided.

The question is a reasonable one, but the design cannot answer it. Pooling faeces within each group leaves one biological sequencing unit per group. Between-group differences in microbiome composition or diversity therefore cannot be tested statistically, yet "significant" changes are reported. There is no microbiome–gene-expression correlation analysis of any kind, so the central correlative claim has no analytical basis. The control group (n = 5) differs from patients in age, sex ratio, haemoglobin and albumin. There is no drug-susceptible or untreated TB arm, so effects of disease, drug regimen and resistance category are fully confounded. Causal statements ("caused by", "induced by the antimicrobials", "CPT1A is necessary for reduced immunity") are not supported. The manuscript also has many internal contradictions in group definitions, sampling time points, demographic values and the exclusion criteria. These problems cannot be fixed by re-analysis or reframing. A valid study would need per-individual sequencing, a properly matched and larger control group, a drug-susceptible TB comparator, defined longitudinal sampling, and direct measurement of fatty acids or lipogenic flux.

---

### 2. SPECIFIC CONCLUSIONS AND ASSESSMENT OF SUPPORT

* **Gut microbiome composition and diversity differ significantly between RR-TB, pre-XDR-TB, MDR-TB and healthy controls (Abstract; Figures 1–5): Methodologically Flawed.**  
  The Methods state that faeces "from patients from the same group was mixed and analysed", so each group is a single pooled sample. The "means ± SD of three independent experiments" and "*p < 0.05" in Figure 2 can only reflect technical replicates of the same pooled DNA (which was split into four tubes). Those replicates say nothing about between-individual variation. α-diversity of a pool is not the mean α-diversity of individuals, and pooling inflates richness (Chao1/ACE). Healthy controls are reported to have the lowest richness but the highest Shannon/Simpson values. That pattern is unusual and cannot be interpreted without per-sample data. A "principal analysis" is mentioned, but no ordination is shown. The genus-level claim in the Abstract (Eubacterium, Faecalibacterium, Roseburia and Ruminococcus "increased significantly" in RR-TB) is not backed by any genus-level result. The Results show only phylum-level Firmicutes, and the Discussion merely lists these genera as Firmicutes members.

* **ACC1/GAPDH and FASN/GAPDH are elevated in advanced TB, in the order MDR-TB > pre-XDR-TB > RR-TB > controls (Abstract; Figure 6): Fragile / Overstated.**  
  These ratios are ΔCt values from whole-blood RNA. They reflect leukocyte transcript levels, not "serum nascent fatty acid synthesis" (the Background framing). No fatty acids, lipogenic flux or protein levels were measured. GAPDH is listed as an outcome even though it is the normaliser, which is circular. The Methods say serum was obtained from blood drawn "without anticoagulant". The text does not say whether RNA came from clotted blood or a separate tube, or which sampling time point (baseline or 3 months) Figure 6 shows. The ordering does not follow clinical severity, since pre-XDR-TB is more resistant than MDR-TB yet ranks below it. So the Abstract's "advanced TB was concurrent with an elevated level" is not a monotone severity relationship. The analysis is described as "one-way variance A test" (presumably ANOVA) with no post-hoc test, no multiple-comparison correction and no adjustment for age, sex, BMI or nutritional status. These covariates differ between groups (Hb 131.5 vs 157.5 g/L; ALB 37.61 vs 46.9 g/L).

* **Enhanced de novo fatty acid synthesis is associated with, or caused by, antimicrobial-induced dysbiosis, with Bacteroidetes/Bacteroidales/Bacteroidaceae showing the most important correlations (Abstract; Results final paragraphs; Discussion): Methodologically Flawed.**  
  No correlation coefficient, regression or association test between any taxon and any transcript is reported. With one pooled microbiome profile per group, the maximum is four paired observations, and those are confounded with group membership. Statements such as "the enhancement of de novo fatty acids synthesis was probably caused by the large variety of gut microbiome" and "CPT1A is necessary for reduced immunity" are causal claims with no supporting experiment. Attribution to "antimicrobials" is untestable without a drug-susceptible TB group, an untreated comparator or regimen-level data. The individual drug regimens of each group are never reported. The account of Bacteroidetes is also internally inconsistent. The Discussion says Bacteroidetes "were only found in the healthy participants", while the Results list Bacteroidales among the main orders in MDR-TB patients and describe the "disappearance of Bacteroidales" as differing "slightly" from treated subjects.

* **The Conclusions' stated aims: discriminating MDR-TB from active TB, short-term antibiotic effects over time, and links to TB recrudescence after cure: Overstated.**  
  There is no drug-susceptible active TB group, no classifier or discrimination analysis, and no data on cure or recrudescence. The Results say order-level "beneficial" taxa "increased over time during anti-TB treatment", but no longitudinal comparison is shown in any figure. Sampling time points are given inconsistently: baseline and 3 months (Subjects), 2 and 8 weeks (Stool collection), "before and after the experiment" (Study Design), and months 2, 4 and 6 for controls. The claim that findings "could be a breakthrough in the treatment of drug-resistant TB" has no basis in the data.

---

### 3. CONSTRUCTIVE AND DOABLE SUGGESTIONS FOR IMPROVEMENT

#### 1. Replace pooled sequencing with per-individual microbiome profiling
* **WHY:** One pooled sample per group gives n = 1 per arm. No between-group test of composition or diversity is valid, and individual-level association with host transcripts is impossible.
* **WHAT:** Sequence each participant's stool separately at each defined time point.
* **HOW:** Re-extract and sequence the stored individual stool samples, if they were archived before pooling. State the method (16S rRNA region and primers, or shotgun), read depth, quality filtering and the OTU/ASV pipeline. Use rarefaction or compositionally aware methods. Test β-diversity with PERMANOVA and differential abundance with tools suited to compositional count data (for example ANCOM-BC or ALDEx2), correcting for multiple testing across taxa.

#### 2. Fix the control design and add the missing comparators
* **WHY:** Five controls who differ in age, sex ratio (60% vs 79% male), Hb and ALB cannot separate TB, malnutrition, drug exposure and resistance category. Patients are also by definition on antibiotics, which contradicts the stated exclusion of antibiotic use in the past six months.
* **WHAT:** Enrol a larger, age- and sex-matched healthy group, a drug-susceptible TB group on first-line therapy, and, where ethically possible, pre-treatment samples from each arm.
* **HOW:** Report each group's regimen (drugs, duration, time on treatment at sampling). Fit mixed-effects models with group, time on treatment, regimen, age, sex, BMI and albumin as covariates and participant as a random effect. State which samples feed each figure.

#### 3. Measure fatty acid synthesis directly and analyse the association formally
* **WHY:** Blood-leukocyte ΔCt of ACC1/FASN normalised to GAPDH is not a measure of serum fatty acid synthesis. Presenting GAPDH as an outcome is circular. No microbiome–host association was actually computed.
* **WHAT:** Add serum fatty acid profiling (GC-MS) and, ideally, a lipogenesis index (for example C16:0/C18:2) or stable-isotope flux. Validate the qPCR with at least two reference genes and report the 2^−ΔΔCt method, primer efficiencies and Ct ranges.
* **HOW:** With per-individual data, compute taxon–transcript and taxon–metabolite associations (Spearman, or compositional methods such as SparCC or proportionality) with FDR control. Report effect sizes and confidence intervals and adjust for the covariates in item 2.

#### 4. Align claims with what was measured
* **WHY:** The Abstract, Results and Conclusions use causal language ("caused by", "induced by the antimicrobials", "responsible for the interaction of the treatments", "CPT1A is necessary for reduced immunity") and describe aims (discriminating MDR-TB, recrudescence) for which no data exist.
* **WHAT:** Restate the work as an exploratory, descriptive pilot.
* **HOW:** Delete the genus-level "increased significantly" claim unless genus data and tests are added. Remove "correlations" language unless a correlation analysis is performed. Drop Conclusions aims (2) and (3) and the "breakthrough" sentence. Describe Figure 7 as a hypothetical pathway drawn from the literature, not as derived from the data.

#### 5. Technical, mathematical, and editorial cleanup
* **WHY:** Inconsistencies between sections and tables undermine confidence in the data handling.
* **WHAT & HOW:**
  * Group labels: make "pre-XDR-TB", "XDR-TB", "former XDR-TB", "RR-TB" and "drug-resistant TB" consistent across the Abstract, Subjects, Study Design and figures. State the resistance definitions used (WHO criteria in force in 2019).
  * Subjects: "Sixty-two subjects… divided into two groups, one of patients… the other healthy individuals" conflicts with 62 patients plus 5 controls (total 67).
  * Results paragraph 1: patient age "36–59" and "mean BMI 24.12" are the control values from Table 2. Table 1 gives mean age 51.1 and BMI 22.42 ± 3.99.
  * Tables 1–2: remove "means ± SD of three independent experiments", which makes no sense for demographic data. Check ALB SD 0.38 g/L in Table 1, which is implausibly small next to the other SDs. Give a mean ± SD for control age rather than only a range. Fix the table layout so values sit under the correct column headers.
  * Exclusion criteria: reconcile "use of… antibiotics in the past six months" with enrolment of patients on anti-TB therapy.
  * Ethics: approval is dated 7 April 2020 ("republished"), after collection ended in September 2019. Clarify whether approval was prospective. Correct "Chinese Declaration" to the Declaration of Helsinki, as given in the later Ethics section.
  * Methods: rewrite the garbled bridge-amplification description. Specify the sequencing platform, the 16S region or shotgun approach, and read counts. The RDP classifier's 0.8 cut-off is a bootstrap confidence, not a p-value, and "Bergey classification" should be stated as the RDP training set and version. Replace "one-way variance A test" with the exact test and post-hoc procedure, and update from SPSS 13.0 or justify its use.
  * qPCR: the cycling description lists the 95 °C 15 s / 60 °C 30 s / 72 °C 30 s steps and "40 cycles" ambiguously. Correct "GADPH" to GAPDH in Table 3. Use CPT1 vs CPT1A consistently.
  * Spelling and duplicates: "Enterobacterials" → Enterobacteriales; "Clostidiales" → Clostridiales; "Ruminococcu" → Ruminococcus. Enterobacteriaceae appears twice in the same family-level list.
  * Biology: humans cannot synthesise polyunsaturated fatty acids de novo from palmitate (they lack Δ12/Δ15 desaturases). Correct the Discussion. FASN is intracellular, so "FASN in serum" needs revision. Avoid labelling whole orders such as Bacteroidales or Clostridiales as uniformly "beneficial".
  * Citations: reference 24 is cited for both Clostridium clusters and GAPDH function; check the mapping. Give a source and definitions for "beneficial bacteria account for 70%… and 25% in ordinary people".
  * Data availability: deposit raw reads in a public archive (SRA/ENA) with sample-level metadata, deposit qPCR Ct tables, and release the analysis scripts.
