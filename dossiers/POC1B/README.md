# POC1B retinal variants and basal-body localization

Three affected siblings carried homozygous POC1B c.317C>G (p.Arg106Pro). Both parents and an unaffected sibling were heterozygous. An unrelated individual with cone-rod dystrophy carried p.Gln67del and the splice donor variant c.810+1G>T on different alleles. Follow-up experiments tested how the two protein variants affected localization and association with FAM161A. [Family and experimental study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4129401/) · [Citation record](evidence/studies.json)

| Evidence | Finding and scope |
| --- | --- |
| Human cell localization | In ciliated hTERT-RPE1 retinal pigment epithelial cells, fluorescently tagged wild-type POC1B concentrated at the basal body, identified by polyglutamylated tubulin staining. The p.Arg106Pro and p.Gln67del forms lost this localization. The assay examined expressed proteins in cultured cells and leaves the distribution in patients’ photoreceptors unresolved. [Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4129401/) |
| Candidate partner | A yeast two-hybrid screen of a human retinal cDNA library identified FAM161A. In HEK293T cells, tagged wild-type POC1B co-immunoprecipitated with tagged FAM161A. Both POC1B variants gave weaker co-precipitation. Colocalization of tagged proteins in hTERT-RPE1 cells was a separate spatial test. Binding affinity and the structure of a native retinal complex remain open. [Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC4129401/) |
| Human structure and sequence | Canonical UniProt Q8TC44 sequence version 1 matches RefSeq NP_758440.1 at all 478 residues, including Gln67 and Arg106. AlphaFold AF-Q8TC44-F1 v6 covers this chain with mean pLDDT 77.44. Its predicted coordinates describe the reference protein. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [Model](evidence/model.json) |
| Domains | InterPro's WD40-repeat-containing superfamily interval IPR036322 spans 7–297, encompassing both variant sites. A broader WD repeat-containing protein 55/POC1 family match IPR050505 spans 15–452. These are sequence matches and cannot establish the effect of either variant on folding. [InterPro](evidence/domains.json) |
| Expression | HPA ENSG00000139323 classifies bulk RNA as having low tissue specificity and gives no tissue-specific nTPM. This summary leaves expression in individual retinal cell types unresolved. [HPA](evidence/atlas.json) |
| Network | The human STRING edge to the paralog POC1A scores 0.999 combined, 0.999 for experiments and 0.072 for text mining. The FAM161A finding above comes from a separate primary assay. [STRING](evidence/partners.json) |

## Reproduction and review

The [seven source queries](sources.tsv) were retrieved on 2026-12-06 UTC. Run `python3 verify.py evidence` here to check the saved responses. To repeat the comparison with fresh files, run the following commands.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [64fbce45746d](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/64fbce45746dbbd361652f18f044115dddac76fc) | Fig. 3 shows basal-body enrichment of reference POC1B and loss of enrichment for Arg106Pro and Gln67del in cultured hTERT-RPE1 cells. [Primary localization study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4129401/) |
| | | | |
