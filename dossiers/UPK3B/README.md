# UPK3B in human mesothelium and urothelium

Human uroplakin 3B stains the apical surface of several epithelia. In adult mouse ureter lacking Upk3b, umbrella cells still formed recognizable surface plaques under the study conditions. These observations establish human tissue localization and delimit what the mouse phenotype can explain. [Human tissue study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9600073/) · [Mouse tissue study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4229118/)

| Evidence | Observation |
| --- | --- |
| Human sequence | UniProt Q9BT76 (entry 169, sequence version 2) and RefSeq NP_085047.1 both contain 320 residues and agree at 319 positions. At position 319 UniProt gives tryptophan and RefSeq gives arginine. UniProt lists the W-to-R substitution as natural variant VAR_047805 (dbSNP rs1799126). The two resource sequences therefore represent different residues at an annotated variant site. [UniProt](evidence/identity.json) · [RefSeq](evidence/refseq.fa) |
| Human histology | Immunohistochemistry with antibody MSVA-736M showed apical membrane staining in mesothelial cells over the appendix, placental amnion cells and renal pelvis umbrella cells. [Figure 2A–C](https://pmc.ncbi.nlm.nih.gov/articles/PMC9600073/) |
| Mouse tissue phenotype | Transmission electron microscopy of mutant ureter showed fusiform vesicles and apical urothelial plaques comparable in appearance to the controls. This observation concerns tissue morphology under the conditions studied. [Figure 8B](https://pmc.ncbi.nlm.nih.gov/articles/PMC4229118/) |
| Expression | HPA ENSG00000243566 records group-enriched human RNA in adipose tissue (113.3), esophagus (64.1), lung (47.7) and urinary bladder (34.1 nTPM). The tissue averages give no cell-level localization. [HPA](evidence/atlas.json) |
| Structure | The canonical AlphaFold v6 model AF-Q9BT76-F1 covers 1–320 with mean pLDDT 52.72. The higher mean of 81.06 belongs to the 276-residue alternative AF-Q9BT76-3-F1. The canonical chain's confidence limits interpretation of its predicted geometry. [Models](evidence/model.json) |
| Domain | InterPro assigns the uroplakin-3 family IPR024831 to residues 1–298. [InterPro](evidence/domains.json) |
| Interaction | In 293T cells expressing bovine uroplakin IIIb (p35) and uroplakin Ib, anti-p35 antibody recovered both proteins after pulse labeling. Human STRING assigns UPK3B–UPK1B a combined score of 0.956, text mining 0.938 and experiments 0. The primary assay supplies the experimental evidence for association in that cell system. [Figure 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC2173100/) · [STRING](evidence/partners.json) |

## Reproduction and review

Run from this directory. The [six source queries](sources.tsv) were retrieved on 2026-12-06 UTC. Verify saved evidence with `python3 verify.py evidence`. To compare live database records, use:

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [098eb0a4310d](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/098eb0a4310dbcc9a17391c0123bee01c261b6cf) | Transmission electron micrographs of Upk3b-null mouse ureter still showed fusiform vesicles and apical urothelial plaques in umbrella cells. [Fig. 8B](https://pmc.ncbi.nlm.nih.gov/articles/PMC4229118/) |
| | | | |
