# PIGG deficiency, surface markers and second-mannose GPI bridging

Human biallelic PIGG variants cause a neurodevelopmental disorder. Patient cell studies measured the surface abundance of glycosylphosphatidylinositol (GPI)-anchored proteins. A separate mass spectrometry study identified a bridge through ethanolamine phosphate on the second mannose in defined human cell preparations. [Initial human study](https://pubmed.ncbi.nlm.nih.gov/26996948/) · [Anchor structure study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9253782/)

| Evidence | Finding and scope |
| --- | --- |
| Human genetics | The initial study reported biallelic variants in five affected individuals from three families with intellectual disability, hypotonia and early-onset seizures. A later study found homozygous c.1640G>A (p.Trp547Ter) in two affected siblings, reported using NM_001127178.1. The protein position is conserved on the current linked RefSeq. [Initial families](https://pubmed.ncbi.nlm.nih.gov/26996948/) · [Trp547Ter siblings](https://pmc.ncbi.nlm.nih.gov/articles/PMC6180480/) |
| Patient surface markers | Flow cytometry in the Trp547Ter family found lower surface CD55, CD59, CD73 and CD90 on patient fibroblasts compared with parental fibroblasts. The granulocyte panel showed no significant differences in that study. The 19-family series also observed reduced CD73 on the patient fibroblasts tested and unchanged GPI-anchored protein markers in the tested granulocytes. These panels measure abundance in the sampled cells. [Trp547Ter study, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6180480/) · [19-family study](https://pubmed.ncbi.nlm.nih.gov/34113002/) |
| Anchor chemistry | Tandem mass spectrometry of tryptic C-terminal glycopeptides from tagged CD59 expressed in PIGB-knockout HEK293 cells identified attachment through ethanolamine phosphate on the second mannose. A small fraction of tagged CD59 from wild-type HEK293 cells also gave diagnostic fragments. The study additionally reported this bridge as predominant for NT5E (CD73) expressed in wild-type Epi293F cells. The mass spectra identify the linkage in those preparations. Patient flow cytometry measures surface protein abundance. [Anchor structure study, Figs. 4, 5 and 9](https://pmc.ncbi.nlm.nih.gov/articles/PMC9253782/) |
| Human sequence and model | UniProt Q5H8A4 sequence version 1 matches all 983 residues of NP_001120650.1 (NM_001127178.3), including Trp547. Predicted AlphaFold model AF-Q5H8A4-F1 v6 covers residues 1–983 with mean pLDDT 83.12. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domain and expression | InterPro maps the GPI ethanolamine phosphate transferase 2 N-terminal and C-terminal matches IPR037674 and IPR045687 to 62–335 and 650–968. HPA ENSG00000174227 reports low bulk RNA tissue specificity. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING gives PIGF a combined score of 0.998, an experimental-channel score of 0.972 and a text-mining score of 0.359. These are database association scores. [STRING](evidence/partners.json) |

## Reproduction and review

The [seven source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses. Repeat on freshly retrieved records with the commands below.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [74b43aa062](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/74b43aa062f9d6ac4f8317cd4c1ad7755339f8d7) | Replayed seven exact requests and verified all 983 reference residues. Checked the patient marker panels and the distinct CD59 and CD73 linkage preparations against the primary papers. |
| | | | |
