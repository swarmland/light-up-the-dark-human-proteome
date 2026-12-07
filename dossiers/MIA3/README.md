# MIA3 exon skipping and collagen I secretion

Four affected brothers in the original TANGO1 family carried a synonymous MIA3 variant. Patient RNA and separate cell-based secretion experiments linked the variant to exon skipping and impaired collagen I export. [Lekszas et al.](https://doi.org/10.7554/eLife.51319)

| Evidence | Finding and scope |
| --- | --- |
| Variant and transcript mapping | The family carried homozygous NM_001324062.1:c.3621A>G (p.Arg1207=), which changes AGA to AGG if exon 8 is retained. The same coding position is conserved on the current canonical NM_198551.4. The historical 1,931-residue product contains a 24-residue insertion after canonical residue 1754. NP_940953.2 and reviewed Q5JRA6 v1 match at all 1,907 canonical residues. [Primary study, Fig. 1](https://doi.org/10.7554/eLife.51319) · [Reported transcript](evidence/NM_001324062.1.gb) · [Canonical transcript](evidence/NM_198551.4.gb) |
| Observed splice change | Patient blood RT-PCR showed exon 8 skipping and an exon 8 minigene reproduced the change. Removing the 22 coding bases at c.3610–3631 shifts the reading frame to p.Val1204SerfsTer10 on the reported transcript. [Lekszas et al., Fig. 2](https://doi.org/10.7554/eLife.51319) |
| Cell secretion assay | The truncated protein was distributed broadly in the ER when expressed in cultured cells. Expression of the truncated construct reduced cellular collagen I secretion in cells retaining endogenous TANGO1. These assays measure cellular localization and secretion with a defined construct. [Primary study](https://doi.org/10.7554/eLife.51319) |
| Human structure and prediction | NMR 7R3M maps the human N-terminal domain to Q5JRA6 positions 20–131, with the first construct residue Met in place of canonical Val20. AF-Q5JRA6-F1 v6 spans 1–1907 with mean pLDDT 51.72. InterPro maps the SH3 domain IPR001452 to 45–107 and cTAGE/MIA entry IPR051500 to 666–1906. [NMR entry](evidence/structure.json) · [Chain mapping](evidence/chain.json) · [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) |
| Human RNA and association | HPA ENSG00000154305 reports low bulk RNA tissue specificity. Human STRING 9606.ENSP00000340900 lists SEC23A with combined score 0.983 and experimental-channel score 0.818. [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [source manifest](sources.tsv) lists 11 requests retrieved on 2026-12-07 UTC. Saved FASTA and GenBank files have trailing whitespace trimmed. Use `python3 verify.py evidence` here to check saved records, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [1ba1ff7eb4](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/1ba1ff7eb47e3dd9a15abc6a197ec6fb86eba0e1) | Replayed eleven public sources. Verified the canonical and longer references, the synonymous codon, the 22-base exon loss and tenth altered stop codon, plus independent 7R3M mapping and cell secretion results. |
