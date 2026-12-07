# CFAP300 variants and dynein arm loss in human motile cilia

Biallelic CFAP300 variants cause primary ciliary dyskinesia. Human airway samples and cultured patient cells show loss of axonemal dynein arms and impaired beating. Those measurements localize the defect to the cilium and leave the precise assembly and trafficking steps open. [Original C11orf70 studies](https://pmc.ncbi.nlm.nih.gov/articles/PMC5986720/) · [Independent family study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5986731/)

| Evidence | Finding and scope |
| --- | --- |
| Human pedigrees | One study reported variants in three affected children from two unrelated families. One child carried Gln52Ter and Arg121Ter on different parental alleles. An independent study described loss-of-function variants in five families, including homozygous c.198_200delinsCC (p.Phe67ProfsTer10) in two affected individuals. Both studies used the gene name C11orf70. [Two-family study, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5986720/) · [Five-family study, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC5986731/) |
| Human airway ultrastructure and staining | Transmission electron microscopy of affected respiratory cilia found loss of outer and inner axonemal dynein arms. Immunofluorescence showed reduced axonemal DNAH5 (outer arm) and DNALI1 (inner arm) in the examined patient samples. A subsequent case series found distinct abnormal distributions for the two markers, motivating a trafficking hypothesis. Immunostaining measures marker distribution. The molecular steps that produced those distributions remain open. [Two-family study, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5986720/) · [Case series and trafficking analysis](https://pubmed.ncbi.nlm.nih.gov/30916986/) |
| Follow-up human motility | A follow-up examined ex vivo respiratory epithelial cells and cells grown at an air–liquid interface from patients with the Phe67 frameshift. Transmission electron microscopy showed loss of both arms, immunostaining showed loss of detectable ciliary CFAP300, and high-speed imaging showed immotile cilia. [Human ex vivo and culture study](https://pubmed.ncbi.nlm.nih.gov/40806783/) |
| Human sequence and model | UniProt Q9BRQ4 sequence version 3 matches all 267 residues of NP_116319.2 (NM_032930.3), including Gln52, Phe67 and Arg121. The predicted AlphaFold model AF-Q9BRQ4-F1 v6 covers residues 1–267 with mean pLDDT 93.69. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Family and expression | InterPro maps CFAP300 family IPR029416 to residues 11–262. HPA ENSG00000137691 reports tissue-enhanced bulk RNA in choroid plexus (23.0 nTPM), fallopian tube (27.4 nTPM) and testis (28.2 nTPM). These values measure RNA in bulk tissue. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING gives PIH1D3 a combined score of 0.770, a text-mining score of 0.747 and an experimental score of zero. Direct binding remains open. [STRING](evidence/partners.json) |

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
| Codex (OpenAI), author review | 2026-12-07 | [d2879a9973](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/d2879a99731dad2812c7f44775859f6b9328779c) | Replayed seven exact requests and checked all 267 reference residues. Verified both original family studies and the distinct human airway microscopy and motility findings. |
| | | | |
