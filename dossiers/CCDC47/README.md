# CCDC47 patient calcium findings and the PAT complex

Biallelic human CCDC47 variants were reported in a multisystem disorder with woolly hair, liver dysfunction and developmental delay. Patient fibroblast studies measured ER calcium handling. Separate cell and structural studies identified CCDC47 in a membrane protein biogenesis complex. [Clinical study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6218603/) · [PAT study](https://doi.org/10.1038/s41586-020-2624-y) · [Human translocon study](https://elifesciences.org/articles/56889)

| Evidence | Finding and scope |
| --- | --- |
| Human alleles and reference | The original study reported four unrelated probands. Probands 3 and 4 were each homozygous for NM_020198.2:c.1145delT (p.Leu382ArgfsTer2). The deleted T is the second base of CTG at Leu382. The new frame begins CGA followed by TGA. Proband 2 was homozygous for c.811C>T (p.Arg271Ter), changing CGA to TGA. The archived clinical transcript and current NM_020198.3 both translate to the 483-residue NP_064583.2 sequence, identical to reviewed Q96A33 v1. [Morimoto et al., Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6218603/) · [Archived transcript](evidence/historical.gb) · [Current transcript](evidence/transcript.gb) · [RefSeq](evidence/canonical.fa) · [UniProt](evidence/identity.json) |
| Patient calcium phenotype | Primary dermal fibroblasts from probands 1, 3 and 4 had decreased releasable ER calcium upon SERCA inhibition compared with control cells. The study also reported defects in IP3 receptor-mediated release and store-operated refilling. The Arg271Ter proband contributed lymphoblastoid material for expression analysis. [Morimoto et al., Figs. 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6218603/) |
| PAT and membrane protein biogenesis | In the PAT study, CCDC47 and Asterix (WDR83OS) were recovered together. Asterix crosslinked to a nascent rhodopsin transmembrane segment. Asterix depletion, which also reduced CCDC47, lowered reporter signals for several multipass membrane proteins in HEK293 cells. The later reconstitution study examined PAT engagement with nascent transmembrane segments in a multipass translocon. These readouts concern membrane protein biogenesis. [Chitwood and Hegde](https://doi.org/10.1038/s41586-020-2624-y) · [Later translocon study](https://doi.org/10.1038/s41586-022-05336-2) |
| Human structure and prediction | The human ribosome–TMCO1 translocon cryo-EM entry 6W6L reports 3.84 Å overall resolution. Its deposited CCDC47 polymer entity 53 (label AB, author chain 7) matches Q96A33 residues 1–483. The separate whole-chain prediction AF-Q96A33-F1 v6 spans residues 1–483 with mean pLDDT 76.81. [Translocon study](https://elifesciences.org/articles/56889) · [Entry](evidence/structure.json) · [Polymer](evidence/chain.json) · [AlphaFold](evidence/model.json) |
| Family, RNA and association | InterPro IPR012879 maps to human residues 9–481. HPA ENSG00000108588 reports low tissue specificity in bulk RNA. Human STRING reports WDR83OS at 0.989 combined and 0.745 for the experimental channel. The primary PAT paper reports the corresponding association in its biochemical preparations. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) · [PAT study](https://doi.org/10.1038/s41586-020-2624-y) |

## Reproduction and review

The [eleven source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [5e6a0c205f](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/5e6a0c205fe1131c00f884e771036b42da899e32) | Replayed eleven public records. Verified identical archived and current 483-residue human translations, the c.1145delT and c.811C>T codons, and full deposited 6W6L polymer sequence. Reviewed the patient fibroblast calcium endpoints and distinct PAT complex assays. |
