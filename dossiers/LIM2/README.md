# LIM2 (MP20) in the human lens

The MicroED structure of human MP20 provides a model for junctions between lens fiber cells. In human lens tissue, the transition of MP20 into the membrane coincided with restricted penetration of an extracellular tracer. The tissue experiment localized the diffusion barrier. MP20’s causal contribution to permeability remains unresolved by the tracer observation. [Published study, PMID 40140346](https://pubmed.ncbi.nlm.nih.gov/40140346/)

| Evidence | Finding |
| --- | --- |
| Identity | The 173-residue canonical human LIM2 chain (UniProt P55344, entry 191, sequence version 2) matches NP_001155220.1. NP_085915.2 corresponds to the longer, 215-residue P55344-2 isoform. [UniProt](evidence/identity.json) · [Canonical RefSeq](evidence/canonical.fa) · [Longer RefSeq](evidence/longer.fa) |
| Human lens tracer | After six hours of organ culture with Texas Red-dextran, fluorescence extended between fiber cells in the outer cortex and stopped just beyond the remodeling zone. Its boundary coincided with the shift of MP20 staining from cytoplasmic puncta to fiber-cell membranes. [Primary study, Fig. 4](https://doi.org/10.1038/s41467-025-57903-6) |
| Experimental structure | PDB 9CBV records electron crystallography at 3.5 Å and links to EMD-45428. In the lipidic cubic phase experiment, two MP20 tetramers associated head to head. Figure 3 shows the head-to-head arrangement in the crystal. The lens experiment measures tracer penetration separately. [PDB record](evidence/entry.json) · [Primary study](https://pubmed.ncbi.nlm.nih.gov/40140346/) |
| Coordinate coverage | SIFTS maps deposited entity positions 46–218 to canonical positions 1–173. Chain A has no coordinates for entity positions 1–45 or 212–218. Its coordinate coverage on the canonical chain is therefore **1–166**. [Polymer sequence and alignment](evidence/entity.json) · [Chain A missing residues](evidence/chain.json) |
| Predicted structure | AlphaFold AF-P55344-F1 v6 spans 1–173 and reports mean pLDDT 90.31. The predicted coordinates of the final seven residues lack experimental coordinates in 9CBV chain A. [AlphaFold](evidence/model.json) |
| Domain | InterPro assigns the PMP-22/EMP/MP20/Claudin family match IPR004031 across 1–157 and a lens fiber membrane intrinsic protein signature IPR003935 at 29–42. [InterPro](evidence/domains.json) |
| Expression | HPA ENSG00000105370 lists tissue RNA as undetected and provides no tissue-specific nTPM. The microscopy study directly examined human lenses and localized MP20 in maturing fiber cells. [HPA](evidence/atlas.json) · [Lens study](https://pubmed.ncbi.nlm.nih.gov/40140346/) |
| Network | The human STRING LIM2–ATP6V0B edge scores 0.987 combined and 0.834 in the experiments channel. The summarized edge leaves the tissue and molecular interface unresolved. [STRING](evidence/partners.json) |

## Reproduction and review

Run from this directory. The [ten source queries](sources.tsv) were retrieved on 2026-12-06 UTC. Verify saved evidence with `python3 verify.py evidence`. To compare live database records, use:

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [d0b5397032ea](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/d0b5397032ea2be0ad1009a76dbb60d4d7fa5cf8) | Recomputed canonical coverage 1–166 from SIFTS and the missing residues in chain A of the 3.5 Å human structure. Checked the separate tracer observation in human lens sections. [PDB 9CBV](https://www.rcsb.org/structure/9CBV) · [Primary study](https://doi.org/10.1038/s41467-025-57903-6) |
| | | | |
