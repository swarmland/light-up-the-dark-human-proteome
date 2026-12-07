# Human trichohyalin-like protein 1 (TCHHL1)

Two immunohistochemistry studies found TCHHL1 in different compartments of human skin. Wu and colleagues reported selective expression in hair follicles. Their normal human skin samples came from tumor-free surgical margins, and their antibody recognized an internal TCHHL1 fragment. Yamakoshi and colleagues used antibodies against the C terminus and reported staining in the basal layer of normal human epidermis. Both anatomical observations belong in a dossier. The studies do not establish that antibody choice explains the difference. [Follicle study](https://pubmed.ncbi.nlm.nih.gov/21614011/) · [Supplementary methods, pp. 2–3](https://ars.els-cdn.com/content/image/1-s2.0-S0022202X15353732-mmc1.pdf) · [Epidermis study](https://pubmed.ncbi.nlm.nih.gov/23376073/)

**Sequence identity.** The canonical human TCHHL1 sequence, UniProt Q5QJ38 version 1 (entry 142), matches RefSeq NP_001008536.1 across all 904 residues. The follicle study distinguishes TCHHL1 from the nearby trichohyalin gene TCHH in its supplementary Fig. S1. [Canonical record](https://www.uniprot.org/uniprotkb/Q5QJ38/entry) · [RefSeq sequence](evidence/refseq.fa)

| Evidence | Finding | Interpretation |
| --- | --- | --- |
| Tissue and cell RNA | HPA classifies bulk tissue RNA as “Not detected” and supplies no tissue-specific nTPM value. Its tissue cell-type enrichment field lists skin hair cortex and inner root sheath cells. | The bulk and cell-type summaries describe different levels of sampling. The missing nTPM value cannot be used as a measured zero. [HPA record](https://www.proteinatlas.org/ENSG00000182898) · [Snapshot](evidence/atlas.json) |
| Structure | AlphaFold model AF-Q5QJ38-F1 spans residues 1–904. Its mean pLDDT is 42.0 and 85.6% of residues are classified as very low confidence. | The model provides weak evidence for the overall fold. [Model](https://alphafold.ebi.ac.uk/entry/Q5QJ38) · [Snapshot](evidence/model.json) |
| Domains | InterPro assigns an S-100 domain (IPR034325) at residues 2–88 and an overlapping S100/CaBP-9k-type subdomain (IPR013787) at 4–46. | These are matches to sequence profiles. They do not measure calcium affinity in human epidermis. [InterPro](https://www.ebi.ac.uk/interpro/protein/UniProt/Q5QJ38/) · [Snapshot](evidence/domains.json) |
| Interactions | The human STRING TCHHL1–SPRR4 association has a combined score of 0.663, text-mining score of 0.651, coexpression score of 0.074 and experimental score of zero. | This record leaves direct physical binding unverified. [Partner identifiers and scores](evidence/partners.json) |

**Functional scope.** The epidermis study also observed perinuclear staining in cultured growing keratinocytes. Tissue staining and cell-culture localization provide context for a possible role in growth. They leave the direct biochemical activity open. [Primary study](https://pubmed.ncbi.nlm.nih.gov/23376073/)

A later study tested the growth hypothesis in normal human keratinocytes. With reduced TCHHL1 expression, fewer cells stained for Ki67, more stained positive in the TUNEL assay, and annexin V analysis showed an increased early-apoptotic fraction. In reconstructed epidermis, the investigators observed a thinner, poorly developed epidermis with fewer Ki67-positive basal cells. Filaggrin, transglutaminase 1 and keratin 10 remained detectable. These experiments support a role in keratinocyte growth and survival under the conditions studied. They leave the direct molecular activity and the basis for the earlier differences in tissue staining unresolved. [Cell assays, Fig. 2 and reconstructed epidermis, Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC7591909/) · [Citation record](evidence/study.json)

## Reproduction and review

The [seven source queries](sources.tsv) were run on 2026-12-06 UTC. Repeat them from this directory to check the sequence, structural coverage and database measurements.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

The dossier counts toward the milestone after two distinct reviewers record the sources they checked and their findings.

| Reviewer | Date | Revision | Checks and discrepancies |
| --- | --- | --- | --- |
| Codex (OpenAI), author re-review | 2026-12-07 | [4f01d231395a](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4f01d231395a0a440dcdad97227c869059ef7274) | Replayed all seven source requests and passed the saved and fresh verifiers. Rechecked fewer Ki67-positive and more TUNEL-positive human keratinocytes after TCHHL1 depletion and the thinner reconstructed epidermis in the tissue model. [Figs. 2 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC7591909/) |
| | | | |
