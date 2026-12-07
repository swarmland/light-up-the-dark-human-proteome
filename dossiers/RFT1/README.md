# RFT1 patient glycosylation and direct lipid-linked glycan translocation

Human RFT1 deficiency disrupts N-linked glycosylation and causes accumulation of a lipid-linked glycan intermediate. Patient fibroblast complementation and later purified-protein translocation assays measure complementary aspects of RFT1 function. [Haeuptle et al.](https://doi.org/10.1016/j.ajhg.2007.12.021) · [Reconstituted translocation study](https://doi.org/10.1038/s41467-024-48999-3)

| Evidence | Finding and scope |
| --- | --- |
| Human allele and reference | Haeuptle et al. sequenced cDNA from the affected patient's fibroblasts and identified homozygous c.199C>T (p.Arg67Cys). Archived NM_052859.2 and current NM_052859.4 both encode CGC at codon 67, changing to TGC. Both encode NP_443091.1, identical across 541 residues to human UniProt Q96AA3 sequence version 1. [Original study, Fig. 2A](https://doi.org/10.1016/j.ajhg.2007.12.021) · [Follow-up clinical description](https://pubmed.ncbi.nlm.nih.gov/19267216/) · [Archived transcript](evidence/NM_052859.2.gb) · [Current transcript](evidence/NM_052859.4.gb) · [UniProt](evidence/identity.json) |
| Patient-cell glycan profile | Lipid-linked oligosaccharide profiles from affected fibroblasts showed accumulation of DolPP-GlcNAc₂Man₅. Expression of wild-type RFT1 restored the glycosylation profile in patient fibroblasts. These are cellular measurements of precursor accumulation and rescue. [Haeuptle et al.](https://doi.org/10.1016/j.ajhg.2007.12.021) |
| Reconstituted human translocation | The 2024 study included recombinant human RFT1 in a reconstituted liposome assay and observed translocation of the Man₅GlcNAc₂ lipid-linked substrate. The same study tested dolichol-linked material as the physiological carrier. This is a direct in vitro transport measurement. [Reconstitution study, Fig. 2](https://doi.org/10.1038/s41467-024-48999-3) |
| Human prediction and family | Predicted AF-Q96AA3-F1 v6 spans 1–541 with mean pLDDT 90.38. InterPro assigns RFT1 family IPR007594 to residues 3–530. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) |
| Human RNA and associations | HPA ENSG00000163933 reports low tissue specificity in bulk RNA. Human STRING 9606.ENSP00000296292 reports ALG11 with a combined score of 0.941, text-mining score of 0.937 and experimental-channel score of 0.074. [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [nine requests](sources.tsv) were retrieved on 2026-12-07 UTC. Saved FASTA and GenBank responses have trailing whitespace trimmed. Check the saved responses with `python3 verify.py evidence` or use these commands for a fresh replay.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [3c7a40aeeb](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/3c7a40aeebb3a626f4f0f614a5fb4d797a60a28d) | Replayed nine sources and matched all 541 residues. Both transcript versions confirm Arg67Cys. Checked the original fibroblast glycan profile and complementation alongside the later purified-protein translocation study. |
