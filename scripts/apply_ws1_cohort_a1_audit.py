#!/usr/bin/env python3
"""WS1: Record LLM cohort-builder provenance and audit_status for Cohorts A1/B1/C1."""
import json
import shutil
from pathlib import Path

SRC = Path("/Users/sergei/Development/gemini-reviews/calibration/cohorts_200.json")
MIRROR = Path("/Users/sergei/Projects/lit-estimation/cohorts_200.json")

UPSTREAM_INPUT = {
    "A24": "Sound Q_X theoretical/statistical framework; empirical height analysis consumed upstream GIANT GWAS summary statistics later shown (including by Berg et al. 2019 eLife, B18) to contain residual stratification. Blinded BARS (ANON_20) scored 9.1/10 (Exemplary).",
    "A11": "Sound Singleton Density Score (SDS) framework; empirical height analysis consumed upstream GIANT GWAS summary statistics later shown to contain residual stratification. Blinded BARS scored 8.1/10.",
    "A23": "Sound standing-variation test; empirical height analysis consumed upstream GIANT GWAS summary statistics later shown to contain residual stratification. Blinded BARS scored 7.4/10.",
    "A30": "Standard PAML branch-site scan with Q>=20 masking on the 6x draft chimpanzee assembly; later high-coverage assemblies showed upstream base-call error inflation rather than an internal statistical defect. Blinded BARS scored 7.4/10.",
}

EXTERNAL_OR_CONGRUENCE = {
    "A07": "Identifying submitting-lab sequencing/homoplasy errors in early SARS-CoV-2 GISAID genomes required cross-lab external metadata unavailable in the manuscript text alone. Blinded BARS scored 6.6/10.",
    "A19": "Human tumor microbiome study subject to subsequent external low-biomass reanalysis debates rather than a formal retraction or standalone internal arithmetic contradiction. Blinded BARS scored 7.2/10.",
    "A25": "BAMM diversification method whose non-identifiability on extant timetrees was proved six years later by the Louca & Pennell (2020) congruence-class theorem. Blinded BARS scored 6.2/10.",
}

COHORT_BUILDER_MISPULL = {
    "A35": "LLM cohort-builder genre mis-pull: PMC7859469 (Sallard et al. 2021 Environ Chem Lett) is a critical review and reproducible re-analysis article, not a refuted primary study. Blinded BARS (ANON_111) scored 7.8/10.",
    "A36": "LLM cohort-builder title/PMCID collision: PMC7077245 is Gralinski & Menachery (Jan 2020 Viruses) overview 'Return of the Coronavirus: 2019-nCoV', confused with Vilar & Iscla (2020). Blinded BARS (ANON_195) scored 6.7/10.",
    "A42": "LLM cohort-builder polarity mis-pull: PMC9488757 (Ledesma et al. 2022 PLOS ONE) is a methodological refutation proving early BCG ecological claims were spurious, erroneously selected by matching 'Spurious... BCG'. Blinded BARS (ANON_139) scored 7.3/10.",
}

NOTE_CORRECTIONS = {
    "A14": (
        "Eaaswarkhanth et al. (2020) Int J Infect Dis D614G country-level ecological mortality correlation without individual-level linkage or epidemic-stage control",
        "Metadata note corrected from erroneous 'Bhattacharyya et al.' label in v1 cohorts_200.json to actual PMCID authors (Eaaswarkhanth et al. 2020).",
    ),
    "A41": (
        "Li, Giorgi et al. (2020) Sci Adv SARS-CoV-2 recombination and purifying selection: unidentifiable RBM recombination directionality vs. ancestral sorting and selection",
        "Metadata note corrected from erroneous 'Lvov et al. / Lau et al. (2020) EID' label in v1 cohorts_200.json to actual PMCID authors (Li, Giorgi et al. 2020 Sci Adv).",
    ),
    "A43": (
        "Miyasaka (2020) EMBO Mol Med commentary on BCG vaccination policy and COVID-19 mortality: ecological country-level comparison lacking individual-level causal control",
        "Metadata note corrected from erroneous 'Kloc et al. (2020)' label in v1 cohorts_200.json to actual PMCID author (Miyasaka 2020 EMBO Mol Med).",
    ),
    "A29": (
        None,
        "Provenance note: PMC8110246 (Rackaityte et al. 2020 Nat Med) used cautious headline wording ('Viable bacterial colonization is highly limited...'); retained in internal_flaw stratum per original low-biomass contamination critique (Kennedy et al. 2023) for conservative sensitivity reporting. Blinded BARS scored 7.3/10.",
    ),
}


def main() -> None:
    data = json.loads(SRC.read_text(encoding="utf-8"))
    counts = {}

    for rec in data["cohort_a"]:
        cid = rec["cohort_id"]
        rec["selection_method"] = "llm_agent_nominated_v1"
        if cid in UPSTREAM_INPUT:
            rec["audit_status"] = "sound_method_upstream_input"
            rec["audit_provenance_note"] = UPSTREAM_INPUT[cid]
        elif cid in EXTERNAL_OR_CONGRUENCE:
            rec["audit_status"] = "external_reanalysis_or_congruence"
            rec["audit_provenance_note"] = EXTERNAL_OR_CONGRUENCE[cid]
        elif cid in COHORT_BUILDER_MISPULL:
            rec["audit_status"] = "cohort_builder_mispull"
            rec["audit_provenance_note"] = COHORT_BUILDER_MISPULL[cid]
        else:
            rec["audit_status"] = "internal_flaw"
            if cid in NOTE_CORRECTIONS:
                new_flaw, note = NOTE_CORRECTIONS[cid]
                if new_flaw is not None:
                    rec["ground_truth_flaw_v1_agent_note"] = rec.get("ground_truth_flaw", "")
                    rec["ground_truth_flaw"] = new_flaw
                rec["audit_provenance_note"] = note
            else:
                rec["audit_provenance_note"] = "Verified internal methodological, statistical, contamination, or analytical flaw (primary or retracted empirical study)."
        counts[rec["audit_status"]] = counts.get(rec["audit_status"], 0) + 1

    for rec in data["cohort_b"]:
        rec["selection_method"] = "llm_agent_nominated_v1"
        rec["audit_status"] = "sound_control"

    for rec in data["cohort_c"]:
        rec["selection_method"] = "programmatic_epmc_stratified"
        rec["audit_status"] = "random_everyday"

    SRC.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if MIRROR.parent.exists():
        shutil.copy2(SRC, MIRROR)
    print("Updated cohorts_200.json successfully. Cohort A1 audit_status counts:", counts)


if __name__ == "__main__":
    main()
