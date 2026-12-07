# SLC35A2 mosaic variants and measured UDP-galactose transport

Human SLC35A2 variants cause an X-linked congenital disorder of glycosylation. The discovery study measured impaired UDP-galactose transport, and later work separately measured altered glycolipid abundance in patient cells. [Ng et al.](https://doi.org/10.1016/j.ajhg.2013.03.012) · [Glycosphingolipid study](https://doi.org/10.1007/s00018-025-05759-w)

| Evidence | Finding and scope |
| --- | --- |
| Original allele and isoforms | Ng et al. identified mosaic c.991G>A (p.Val331Ile) by examining the sequence reads, then confirmed the variant. NM_005660.3 and NM_001042498.3 verify GTC to ATC at residue 331. The two human proteins share their first 388 residues and have different C termini. NP_005651.1 matches all 396 human P78381 sequence-version-1 residues. [Original report and Fig. S1](https://doi.org/10.1016/j.ajhg.2013.03.012) · [396-residue transcript](evidence/NM_005660.3.gb) · [393-residue transcript](evidence/NM_001042498.3.gb) · [UniProt](evidence/identity.json) |
| Patient fibroblast UDP-galactose transport | The original study directly measured reduced transport of UDP-galactose into Golgi compartments in patient-derived fibroblasts compared with controls. The fibroblast assay measures the mixed cell population from each subject and carries that mosaic and allele-expression context. [Ng et al.](https://doi.org/10.1016/j.ajhg.2013.03.012) |
| Independent glycolipid measurements | Later work measured lower Gb3 and Gb4 in SLC35A2-CDG fibroblasts than in controls. This is a glycolipid abundance readout in those samples. [Jáñez Pedrayes et al., Fig. 2](https://doi.org/10.1007/s00018-025-05759-w) |
| Human model and family | AF-P78381-F1 v6 spans 1–396 with mean pLDDT 79.62. InterPro assigns the nucleotide-sugar transporter entry IPR007271 to residues 22–353. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) |
| Human RNA and association | HPA ENSG00000102100 reports low bulk RNA tissue specificity. Human STRING 9606.ENSP00000416002 is UniProt-linked and maps to an alternate Ensembl isoform. Its UGT1A6 association has a combined score of 0.991 and an experimental-channel score of zero. [HPA](evidence/atlas.json) · [UniProt isoform mapping](evidence/identity.json) · [STRING](evidence/partners.json) |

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
| Codex (OpenAI), author review | 2026-12-07 | [fe125482b7](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/fe125482b706c0ab73c50dc1e972f21505143237) | Replayed nine public records. Verified the canonical 396 residues, two transcript codons for mosaic Val331Ile, the original fibroblast transport result and the separate glycosphingolipid measurements. |
