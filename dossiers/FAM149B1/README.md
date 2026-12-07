# FAM149B1 ciliopathy variants and patient cilium measurements

Biallelic FAM149B1 variants cause ciliopathy across several human families. Quantitative imaging from a founder-allele patient's fibroblasts found longer primary cilia and altered distal IFT staining. [Primary study](https://doi.org/10.1016/j.ajhg.2019.02.018)

| Evidence | Finding and scope |
| --- | --- |
| Human alleles and references | The discovery study reported homozygous c.439C>T (p.Gln147Ter) in MTI-2230-IV-3 and the distinct c.356_357delAG (p.Lys119IlefsTer18) founder allele in family 1 and two others. Both NM_173348.1 and .2 verify CAG to TAG and the founder deletion and 18th altered stop codon. NP_775483.1 matches human Q96BN6 sequence version 2 at all 582 residues. [Discovery study, Fig. 2](https://doi.org/10.1016/j.ajhg.2019.02.018) · [Archived transcript](evidence/NM_173348.1.gb) · [Current transcript](evidence/NM_173348.2.gb) |
| Patient-cell cilia | Dermal fibroblasts from founder-allele individual 17DG0722 (family 1) showed mean cilium length 3.9 μm versus 2.9 and 2.7 μm in two controls. The number of ciliated cells was similar. IFT88 and IFT46 staining pooled at the tips of mutant cilia. These observations support altered ciliary organization in those cells. [Primary study, Fig. 3](https://doi.org/10.1016/j.ajhg.2019.02.018) |
| Human prediction and family | AF-Q96BN6-F1 v6 spans 1–582 with mean pLDDT 51.97. InterPro maps DUF3719 IPR022194 to 114–179 and FAM149 IPR039630 to 1–579. [UniProt](evidence/identity.json) · [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) |
| Human RNA and association | HPA ENSG00000138286 records low tissue specificity in bulk RNA. Human STRING 9606.ENSP00000242505 lists TBC1D32 with combined and experimental-channel scores 0.999. [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [source manifest](sources.tsv) lists 9 requests retrieved on 2026-12-07 UTC. Saved FASTA and GenBank files have trailing whitespace trimmed. Use `python3 verify.py evidence` here to check saved records, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [3b1d2f310a](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/3b1d2f310af19224f39e21ee1c95f8fac6fb856b) | Replayed nine sources and confirmed all 582 residues, two truncating alleles on archived and current references, and the original founder-allele sample cilium length and IFT staining. |
