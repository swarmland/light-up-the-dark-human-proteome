# GRIFIN and the evidence for expression in human lens

The human canonical chain A4D1Z8 (entry 116, sequence version 4) matches all 144 residues of RefSeq NP_001381716.1. Human lens expression remains unresolved by the studies below. [UniProt](evidence/identity.json) · [RefSeq](evidence/refseq.fa)

| Evidence | Finding |
| --- | --- |
| Human eye | The study cited by UniProt constructed a human whole-eye cDNA library. It found zero GRIFIN expressed sequence tags in that library and reported difficulty amplifying low-abundance GRIFIN by RT-PCR. Tissue mixing and finite sequencing depth limit what can be inferred about the human lens. [Zhou et al., results and discussion](https://www.molvis.org/molvis/v13/a251/) |
| Human expression atlas | HPA ENSG00000275572 classifies tissue RNA as undetected and reports no tissue-specific nTPM value. This record provides no isolated-lens concentration. [Atlas record](evidence/atlas.json) |
| Animal lens and binding | The original rat lens study localized GRIFIN to fiber-cell interfaces and reported no beta-galactoside binding in its protein assay. Chicken GRIFIN displayed lactose affinity in a separate biochemical study. Species identity matters when assigning carbohydrate recognition to human GRIFIN. [Rat study](https://pubmed.ncbi.nlm.nih.gov/9786891/) · [Chicken study](https://pubmed.ncbi.nlm.nih.gov/27296808/) |
| Experimental association | Affinity isolation and tandem mass spectrometry recovered endogenous GRIFIN from transgenic mouse lenses expressing tagged human alphaA-crystallin bait. This establishes an association in that mouse preparation. [Mouse study, Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3615986/) |
| Structure | AlphaFold AF-A4D1Z8-F1 v6 covers residues 1–144 with a mean pLDDT of 87.0. This prediction describes a single chain and supplies no measurement of ligand affinity. [Model](evidence/model.json) |
| Chicken experimental structure | PDB 5NMJ is a chicken GRIFIN X-ray structure at 1.40 Å, crystallized at pH 6.5. Its entry contains an alpha-lactose entity. This structurally documents ligand occupancy in chicken GRIFIN. Human ligand recognition remains unresolved by these data. [PDB](https://www.rcsb.org/structure/5NMJ) · [Entry](evidence/pdb-entry.json) · [Protein](evidence/pdb-entity.json) · [Lactose](evidence/pdb-lactose.json) |
| Domain | InterPro assigns the galectin carbohydrate recognition domain IPR001079 at 3–133. This sequence classification motivates testing ligand specificity. [Domain matches](evidence/domains.json) |
| Human network | STRING assigns GRIFIN–CRYBA4 a combined score of 0.607, text mining 0.592 and experimental evidence 0. The record does not establish direct binding to human beta-crystallin A4. [STRING channels](evidence/partners.json) |
## Reproduction and review

Run from this directory. The [source queries](sources.tsv) include six records retrieved on 2026-12-06 UTC and three PDB records retrieved on 2026-12-07 UTC. Verify saved evidence with `python3 verify.py evidence`. To compare live database records, use:

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [160c3ee8e7eb](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/160c3ee8e7eb40ebd0a668bc0389fa0ab4c2b52d) | The primary human whole-eye cDNA library yielded no GRIFIN expressed sequence tags. The 5NMJ structure records lactose in a chicken GRIFIN crystal. [Human tissue study](https://www.molvis.org/molvis/v13/a251/) · [Chicken structure](https://www.rcsb.org/structure/5NMJ) |
| | | | |
