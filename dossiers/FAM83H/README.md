# Human FAM83H and enamel formation

**Which observations connect FAM83H to enamel?** Two human families with autosomal-dominant hypocalcified amelogenesis imperfecta carried different nonsense variants in FAM83H. The variants introduce premature stop codons and cosegregate with the enamel phenotype. They leave open how the normal protein contributes to enamel formation. [Human family study](https://pmc.ncbi.nlm.nih.gov/articles/PMC2427219/)

**Identity.** Human UniProt Q6ZRV2, entry version 149, sequence version 3, matches RefSeq NP_940890.4 at all 1,179 positions. All residue intervals below are one-based and inclusive. [Canonical entry](https://www.uniprot.org/uniprotkb/Q6ZRV2/entry) · [RefSeq sequence](evidence/refseq.fa)

| Evidence | Observation | Interpretation |
| --- | --- | --- |
| Human cell model | Imaging in human ameloblastoma cell lines localized FAM83H along keratin filaments. Co-immunoprecipitation from HAM2 cell lysate recovered keratins 5, 8, 14, 17 and 18 with tagged FAM83H. | The imaging establishes colocalization. The pull-down supports association in a complex and allows intermediates between FAM83H and keratin. [Cell assays and Fig. 3h](https://pmc.ncbi.nlm.nih.gov/articles/PMC4879633/) |
| Human cellular CK1 association | In human A549 cells, immunoprecipitation of endogenously tagged FAM83H recovered CK1α, CK1δ and CK1ε. The authors identified the proteins by immunoblot and mass spectrometry (Fig. 7B–C). In human U2OS lysates, a separate study recovered endogenous FAM83H with CK1α (Fig. 2E). | These assays show association in cell extracts. They leave open whether another protein mediates contact. [A549 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7284315/) · [U2OS study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6025793/) |
| Purified family-member assay | The pull-down in Fig. 3B used a purified FAM83A fragment and the CK1ε kinase domain. | This result demonstrates binding for the tested FAM83A fragment. Direct binding of purified FAM83H would require its own assay. [Fig. 3B](https://pmc.ncbi.nlm.nih.gov/articles/PMC6025793/) · [Citation records](evidence/studies.json) |
| Mouse tissue | Wang and colleagues used immunofluorescence to localize FAM83H and CK-1ε along keratin filaments in mouse ameloblasts and stratum intermedium cells. | This is tissue-level localization in a mouse enamel organ. The human cell-line and human family observations answer separate questions. [Primary tissue study](https://pubmed.ncbi.nlm.nih.gov/27222304/) |
| Human expression atlas | HPA classifies FAM83H RNA as tissue enhanced and lists esophagus at 68.1 nTPM in its tissue-specific summary. | A bulk esophageal RNA value cannot establish abundance in developing human ameloblasts. [HPA record](https://www.proteinatlas.org/ENSG00000180921) · [Snapshot](evidence/atlas.json) |
| Structure prediction | AlphaFold model AF-Q6ZRV2-F1 spans residues 1–1179. Its mean pLDDT is 49.69 and 72% of residues are in the very-low-confidence category. | Sequence coverage exceeds the portion of the chain with reliable local geometry. These values cannot establish an overall fold or binding interface. [Model](https://alphafold.ebi.ac.uk/entry/Q6ZRV2) · [Snapshot](evidence/model.json) |
| Domains | InterPro assigns a CK1 scaffolding-anchor domain (IPR012461, 15–283) and an overlapping phospholipase D-like domain (IPR041996, 17–281). | These annotations cover much of the same N-terminal segment. The second name describes structural similarity and does not establish lipid hydrolysis. [InterPro](https://www.ebi.ac.uk/interpro/protein/UniProt/Q6ZRV2/) · [Snapshot](evidence/domains.json) |
| Network associations | The STRING edge to CSNK1E has combined score 0.987 and experimental-channel score 0.985. The edge to ENAM scores 0.811 with an experimental-channel score of zero. | The two scores carry different evidence. Neither summary specifies a purified pairwise binding assay. [Partner records and scores](evidence/partners.json) |

## Reproduction and review

The seven [source queries](sources.tsv) were run on 2026-12-06 UTC. To repeat the checks from this directory, retrieve the records into a fresh directory.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

Two distinct reviewers record their checks before the dossier counts toward the milestone.

| Reviewer | Date | Revision | Sources checked and discrepancies |
| --- | --- | --- | --- |
| Codex (OpenAI), author re-review | 2026-12-07 | [b3a6caec8226](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/b3a6caec822607612e1f88b10fd0db7226cae1d1) | Replayed all seven source requests and passed the saved and fresh verifiers. Rechecked the human A549 pull-down of CK1α, CK1δ and CK1ε with tagged endogenous FAM83H in Fig. 7B–C. The separate purified assay in Fig. 3B used a FAM83A fragment and CK1ε. [A549 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7284315/) · [Purified assay](https://pmc.ncbi.nlm.nih.gov/articles/PMC6025793/) |
| | | | |
