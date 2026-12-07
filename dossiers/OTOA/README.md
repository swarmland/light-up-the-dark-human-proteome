# Otoancorin and tectorial membrane attachment

Human OTOA was linked to recessive hearing loss in a family study. The evidence for detachment of the tectorial membrane from the spiral limbus comes from the mouse cochlea. The two human protein databases also use different isoform numbering, which matters for interpreting the predictions below.

| Evidence | Observation |
| --- | --- |
| Human genetics | The OTOA splice-donor variant IVS12+2T>C segregated with DFNB22 hearing loss in one consanguineous Palestinian family. The pedigree links OTOA to human hearing loss. Membrane attachment was examined in the mouse study below. [Primary family study](https://pubmed.ncbi.nlm.nih.gov/11972037/) |
| Mouse anatomy and physiology | In homozygous Otoa-EGFP mice lacking otoancorin protein, the tectorial membrane detached from the spiral limbus while remaining near the organ of Corti. Basilar membrane amplification and tuning were largely preserved, whereas auditory compound action potential thresholds rose. The authors inferred impaired stimulation of inner hair cells from this combination. [Primary mouse study](https://pubmed.ncbi.nlm.nih.gov/23129639/) |
| Human identity | UniProt Q7RTW8 (entry 172, sequence version 1) matches all 1,153 residues of DAA00022.1. RefSeq NP_653273.3 is labelled isoform 1 but matches UniProt Q7RTW8-5. Its 1,139 residues omit canonical positions 328–341 (VSP_043347). [UniProt](evidence/identity.json) · [NCBI protein sequences](evidence/sequences.fa) |
| Structure | Canonical AF-Q7RTW8-F1 v6 spans 1–1153 with mean pLDDT 84.06. The 1,139-residue AF-Q7RTW8-5-F1 model has mean pLDDT 85.56. Neither predicted monomer establishes the contact surface in cochlear tissue. [Models](evidence/model.json) |
| Domain | InterPro places the otoancorin N-terminal domain (IPR059515) at 30–153 and a stereocilin-related family match (IPR026664) at 253–1134 of the canonical chain. [InterPro](evidence/domains.json) |
| Expression | HPA ENSG00000155719 reports group-enriched RNA with lymphoid tissue 1.9 and testis 3.8 nTPM. This tissue panel gives no direct measurement at the human spiral limbus. [Human Protein Atlas](evidence/atlas.json) |
| Interaction | The human OTOA–OTOG STRING association scores 0.956 overall and for text mining, with zero experimental score. A direct binding measurement would be needed to establish this proposed molecular contact. [STRING](evidence/partners.json) |

## Reproduction and review

Run from this directory. The [six source queries](sources.tsv) were retrieved on 2026-12-06 UTC. Verify saved evidence with `python3 verify.py evidence`. To compare live database records, use:

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [b66030e653b1](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/b66030e653b182b949554f8aed202cac085bf096) | The Otoa-EGFP mouse study records tectorial membrane detachment from the spiral limbus, largely preserved basilar-membrane amplification and elevated compound action potential thresholds. [Mouse anatomy and physiology](https://pmc.ncbi.nlm.nih.gov/articles/PMC3511093/) |
| | | | |
