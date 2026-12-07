# PEX16 Zellweger deficiency and peroxisome complementation

Human PEX16 deficiency was genetically identified in Zellweger syndrome complementation group D. Independent complementation experiments in patient fibroblasts probed peroxisome formation and the localization of a matrix-targeted reporter. [Honsho et al.](https://doi.org/10.1086/302161) · [Kim et al.](https://doi.org/10.1083/jcb.200601036)

| Evidence | Finding and scope |
| --- | --- |
| Original human allele | Patient PBDD-01 was homozygous for c.526C>T (p.Arg176Ter). NM_004813.4 verifies CGA to TGA at codon 176. The record encodes NP_004804.2, identical to reviewed human Q9Y5Y5 sequence version 2 at all 336 residues. [Primary report](https://doi.org/10.1086/302161) · [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/variation/6466/) · [Transcript](evidence/NM_004813.4.gb) · [UniProt](evidence/identity.json) |
| Patient-cell complementation | Wild-type PEX16, as opposed to the patient-derived cDNA, restored peroxisome biogenesis in the complementation group D fibroblasts. In an independent study on human GM06231 fibroblasts, tagged PEX16 restored punctate structures that accumulated the matrix targeting signal reporter RFP-SKL. Reporter redistribution and puncta are the experimental readouts for matrix import and organelle formation. [Honsho et al.](https://doi.org/10.1086/302161) · [Kim et al., Fig. 4](https://doi.org/10.1083/jcb.200601036) |
| Human sequence features and structure | AF-Q9Y5Y5-F1 v6 covers 1–336 with mean pLDDT 82.94. InterPro maps the Pex16 family IPR013919 to residues 9–336. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) |
| Human RNA and association sources | HPA ENSG00000121680 reports low tissue specificity in bulk RNA. The UniProt-linked human STRING record 9606.ENSP00000241041 uses an Ensembl alternate isoform and reports gene-level PEX19 combined and experimental-channel scores of 0.999. [HPA](evidence/atlas.json) · [UniProt mapping](evidence/identity.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [source manifest](sources.tsv) lists 8 requests retrieved on 2026-12-07 UTC. Saved FASTA and GenBank files have trailing whitespace trimmed. Use `python3 verify.py evidence` here to check saved records, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [5eebc0d2c2](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/5eebc0d2c2dcb7dda9946380484c00ac7151eb02) | Replayed eight public records. Verified Arg176Ter and all 336 canonical residues, then checked the original group D patient complementation and the independent targeted matrix reporter measurements. |
