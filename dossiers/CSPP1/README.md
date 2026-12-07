# CSPP1 Joubert pedigrees and human primary-cilium measurements

Human biallelic truncating CSPP1 variants are associated with Joubert syndrome and related ciliopathy phenotypes. Patient-derived fibroblasts provide separate measurements of cilium length, prevalence and protein localization. [Human cohorts](https://pmc.ncbi.nlm.nih.gov/articles/PMC3882732/) · [Patient fibroblast study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3882733/)

| Evidence | Finding and scope |
| --- | --- |
| Human genetics | Independent studies reported truncating CSPP1 alleles in families with Joubert syndrome and related phenotypes. In patient UW141-3, one reported allele was c.652C>T (p.Gln218Ter), numbered on NM_024790.6. The archived transcript links to NP_079066.5, which also links to current NM_024790.7. On the displayed UniProt isoform, the homologous glutamine is residue 253. [Ciliopathy families](https://pmc.ncbi.nlm.nih.gov/articles/PMC3882732/) · [Joubert families](https://pubmed.ncbi.nlm.nih.gov/24360807/) · [UW141-3 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3882733/) · [Archived transcript](evidence/historical.gb) |
| Human fibroblast cilia | Imaging of primary dermal fibroblasts from two affected individuals and noncarrier sibling controls found cilia approximately half as long in both patient lines. The proportion of ciliated cells was reduced in UW141-3, and UW097-3 had a comparable proportion to controls. In UW097-3, ARL13B and adenylyl cyclase III fluorescence density was lower in the axoneme. These are line-specific microscopy measurements. [Patient fibroblast study, Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3882733/) |
| Human sequences | UniProt Q1MSJ5 sequence version 4 displays Q1MSJ5-3, which matches the predicted RefSeq translation XP_005251362.3 at 1,256 residues. It contains a 35-residue insertion after residue 137 of the 1,221-residue NP_079066.5 (CSPP-L, Q1MSJ5-1). The short form Q1MSJ5-2 matches NP_001278268.1 at 876 residues. [UniProt](evidence/identity.json) · [Displayed chain](evidence/canonical.fa) · [CSPP-L](evidence/long.fa) · [Short form](evidence/short.fa) |
| Predicted models | All three AlphaFold v6 models match their respective RefSeq translations. AF-Q1MSJ5-F1 covers residues 1–1,256, mean pLDDT 55.94. AF-Q1MSJ5-1-F1 covers 1–1,221, mean 57.16. AF-Q1MSJ5-2-F1 covers 1–876, mean 60.91. [AlphaFold](evidence/model.json) |
| Family and expression | InterPro places family IPR026708 at 37–1218 and C-terminal match IPR058191 at 1007–1060 in the displayed record. HPA ENSG00000104218 reports low tissue specificity in bulk RNA from its sampled tissues. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING gives CCDC14 a combined score of 0.972, an experimental-channel score of 0.963 and a text-mining score of 0.237. These are association scores for the cited database edge. [STRING](evidence/partners.json) |

## Reproduction and review

The [ten source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses. Repeat on freshly retrieved records with the commands below.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [99a6ff3c71](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/99a6ff3c719984322f69c510b5bdcff0d9068bb7) | Replayed ten requests, checked three human translations and the archived transcript, and verified both fibroblast comparisons and the isoform-specific residue numbering. |
| | | | |
