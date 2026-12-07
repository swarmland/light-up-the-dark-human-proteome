# TMEM63A stretch-activated currents and transient hypomyelination

Human TMEM63A is a mechanosensitive cation channel. The original human cohort links heterozygous variants to severe infantile hypomyelination with improvement on later MRI. Current measurements, structural data and developmental mouse experiments test distinct aspects of TMEM63A function. [Yan et al.](https://pubmed.ncbi.nlm.nih.gov/31587869/) · [Zheng et al.](https://pubmed.ncbi.nlm.nih.gov/37543036/) · [Developmental study](https://pubmed.ncbi.nlm.nih.gov/40694323/)

| Evidence | Finding and scope |
| --- | --- |
| Human allele and phenotype | Yan et al. identified de novo heterozygous c.1699G>A (p.Gly567Ser) in individual 1. The reported MRI showed severe myelin deficit at 9.5 months with subsequent improvement at age 12 years. Archived NM_014698.2 and current NM_014698.3 both map coding base 1699 to the first position of codon 567, GGC to AGC. Both encode NP_055513.2, identical across 807 residues to human UniProt O94886 sequence version 3. [Clinical paper, Table 1 and Fig. 2](https://doi.org/10.1016/j.ajhg.2019.09.011) · [ClinVar allele](https://www.ncbi.nlm.nih.gov/clinvar/variation/689461/) · [Archived transcript](evidence/NM_014698.2.gb) · [Current transcript](evidence/NM_014698.3.gb) · [RefSeq protein](evidence/canonical.fa) · [UniProt](evidence/identity.json) |
| Stretch-activated currents | Yan et al. expressed wild-type or variant human TMEM63A in PIEZO1-null HEK293T cells. Gly567Ser, Ile462Asn and Gly168Glu strongly reduced stretch-evoked currents relative to wild type. The assay measures currents in transfected cells. Distinguishing altered gating from altered expression or trafficking would require separate measurements. [Yan et al., Fig. 4](https://doi.org/10.1016/j.ajhg.2019.09.011) |
| Experimental human structure | 8EHW is the 3.8 Å cryo-EM structure of human TMEM63A in a nanodisc. SIFTS maps chain A entity positions 1–807 to O94886 positions 1–807. All 807 residues match the human reference sequence, with eight extra residues at the end of the deposited entity sequence. The entry reports 630 modeled polymer residues, so the sequence alignment and modeled coordinate coverage have different spans. [Zheng et al.](https://doi.org/10.1016/j.neuron.2023.07.006) · [RCSB entry](evidence/structure.json) · [RCSB chain and SIFTS mapping](evidence/chain.json) |
| Developmental mouse evidence | Oligodendrocyte-specific conditional Tmem63a deletion reduced myelin coverage at postnatal day 14 in two mouse lines. The authors reported a transient phenotype in the model. This is a cell-lineage perturbation with a tissue myelination readout. [Mouse study](https://doi.org/10.1073/pnas.2507354122) |
| Human model and family | Predicted AF-O94886-F1 v6 covers 1–807 with mean pLDDT 74.06. InterPro maps IPR045122 to 48–735, the CSC1/OSCA1-like 7TM region IPR003864 to 422–692 and the N-terminal transmembrane domain IPR032880 to 53–210. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) |
| Human RNA and associations | HPA ENSG00000196187 reports bulk brain enrichment under its tissue-enhanced classification, with 153.0 nTPM. Human STRING 9606.ENSP00000355800 reports MRI1 and AP3S2 combined scores of 0.848 and 0.748, with experimental-channel scores of 0.843 and 0.742. These are database association scores. [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [eleven source requests](sources.tsv) were retrieved on 2026-12-07 UTC. From this directory, run `python3 verify.py evidence` against the saved records or use the commands below for a fresh replay.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [72467f7845](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/72467f7845afb7798945bb52f39302795867c63b) | Replayed eleven source requests and compared both versioned transcripts and all 807 protein residues. Checked the original case, patch-clamp results, SIFTS mapping and developmental mouse findings. Trimmed trailing whitespace in the saved GenBank and RefSeq FASTA records. |
