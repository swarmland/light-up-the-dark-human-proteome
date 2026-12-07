# UNC45A enteropathy and myosin-associated trafficking

Biallelic UNC45A variants cause a syndrome that can include congenital diarrhea, cholestasis, hearing impairment and bone fragility. Human biopsies, organoids and epithelial cultures link UNC45A deficiency to apical trafficking and microvillus defects. Separate variant-specific experiments examine its interaction with nonmuscle myosin II. [First families](https://pubmed.ncbi.nlm.nih.gov/29429573/) · [Enterocyte study](https://www.jci.org/articles/view/154997) · [Myosin II study](https://insight.jci.org/articles/view/185508)

| Evidence | Finding and scope |
| --- | --- |
| Human variants and numbering | The initial study described four affected people in three families. Its family A carried p.Arg262Ter and p.Val423Asp in compound heterozygosity using the shorter transcript NM_001039675.1. The current 929-residue short protein NP_001034764.1 (NM_001039675.2) lacks residues 3–17 of the 944-residue canonical NP_061141.2, so the positions are Arg277 and Val438 on the longer chain. The subsequent congenital diarrhea cohort reported c.710T>C (p.Leu237Pro) on NM_018671.4, whose translation matches the 944-residue UniProt Q9H3U1 sequence version 1 and current NP_061141.2 (NM_018671.5). [First families](https://pubmed.ncbi.nlm.nih.gov/29429573/) · [Canonical Val438 mapping](https://www.ncbi.nlm.nih.gov/clinvar/RCV001509564.3/) · [Later cohort, Fig. 1](https://www.jci.org/articles/view/154997) · [Canonical record](evidence/canonical.fa) · [Short reference](evidence/short.fa) · [Archived transcript](evidence/historical.gb) |
| Human duodenum and organoids | Patient duodenal tissue showed mislocalized Rab11, DRA and NHE3. In the 3D model, patient-derived iPSC intestinal organoids and UNC45A-knockout control-line organoids frequently lacked a central lumen, and some lumen-forming organoids contained microvillus inclusions. The 2D organoid cultures reproduced apical mislocalization and abnormal microvilli. [Enterocyte study, Figs. 5–6](https://www.jci.org/articles/view/154997) |
| Myosin Vb | The enterocyte study found increased myosin Vb aggregation in UNC45A-knockout Caco-2 cells. A companion study restored recycling-endosome positioning and microvillus development by reintroducing wild-type UNC45A or myosin Vb in UNC45A-deficient human epithelial cultures. The shorter-reference Val423Asp construct failed to rescue these endpoints under standard culture conditions. Proteasome inhibition increased the variant protein level, myosin Vb expression and microvillus formation in the Caco-2 rescue model. [Enterocyte study](https://www.jci.org/articles/view/154997) · [Rescue study](https://pubmed.ncbi.nlm.nih.gov/35421597/) |
| Nonmuscle myosin II | The Leu237Pro study reported retained nonmuscle myosin II folding and filament assembly in the assayed fibroblast and U2OS preparations, alongside increased association with myosin filaments. Transferrin recycling was impaired in the mutant U2OS model. These readouts concern nonmuscle myosin II and transferrin trafficking. [Variant study](https://insight.jci.org/articles/view/185508) |
| Human structure, prediction and domains | Solution NMR entry 2DBA reports 20 submitted conformers of the human N-terminal fragment. Deposited chain A contains canonical residues 1–135 with seven added N-terminal and six added C-terminal residues. Predicted AlphaFold AF-Q9H3U1-F1 v6 covers residues 1–944, mean pLDDT 86.12. InterPro maps IPR011990 to 20–137 and IPR024660 to 314–530. [NMR entry](evidence/nmr.json) · [NMR chain](evidence/chain.json) · [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) |
| Expression and association | HPA ENSG00000140553 reports low bulk RNA tissue specificity. The human HSP90AA1 STRING edge scores 0.986 combined, 0.958 in the experimental channel and 0.668 in text mining. The enterocyte study reports an Hsp90-containing UNC45A complex in epithelial cells. [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) · [Cell study](https://www.jci.org/articles/view/154997) |

## Reproduction and review

The [eleven source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved records, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [b9d1b58f06](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/b9d1b58f06a2c20ade597c926f9fbd25663d74b4) | Replayed eleven source requests and checked both protein isoforms, the archived longer transcript, the clinical coordinate offset and the complete NMR construct. Checked the patient biopsies, organoids, epithelial rescue and nonmuscle myosin II experiments against the original reports. |
| | | | |
