# Human TMEM72 in the kidney

**Which isoform accounts for the kidney staining?** Immunohistochemistry in healthy human kidney biopsies detected TMEM72 in distal tubules and collecting ducts. The investigators report that their antibody recognizes an epitope shared by both isoforms. Either or both products could therefore contribute to the signal. [Primary study, Fig. 3a](https://pubmed.ncbi.nlm.nih.gov/41308066/)

| Human product | RefSeq | Length | AlphaFold DB model, version 6 | Mean pLDDT |
| --- | --- | ---: | --- | ---: |
| A0PK05-1, canonical | NP_001116848.1 | 275 | AF-A0PK05-F1 | 57.44 |
| A0PK05-2 | NP_001332855.1 | 157 | AF-A0PK05-2-F1 | 63.94 |

The canonical UniProt sequence is version 1, entry version 123. Each RefSeq chain matches its full modeled sequence. The mean confidence summarizes each prediction and leaves the orientation of individual regions uncertain. [UniProt record](https://www.uniprot.org/uniprotkb/A0PK05/entry) · [RefSeq sequences](evidence/refseq.fa) · [AlphaFold records](evidence/model.json)

| Evidence | Result | Scope |
| --- | --- | --- |
| Domain search | InterPro IPR032055 spans residues 1–275 of the canonical protein. The entry is explicitly classified as a TMEM72 family match. | The sequence assignment alone does not establish substrate specificity. [InterPro record](https://www.ebi.ac.uk/interpro/protein/UniProt/A0PK05/) · [Snapshot](evidence/domains.json) |
| Human tissue RNA | The HPA tissue-specific RNA summary for ENSG00000187783 lists kidney at 76.7 nTPM and choroid plexus at 45.3 nTPM. | These are bulk gene-level RNA measurements. They cannot assign the biopsy staining to a protein isoform. [HPA record](https://www.proteinatlas.org/ENSG00000187783) · [Snapshot](evidence/atlas.json) |
| Ciliary localization | Immunofluorescence in differentiated tubuloids derived from healthy human tissue showed TMEM72 signal overlapping the ciliary markers ARL13B and acetylated tubulin. | The observation places the signal at cilia in this culture model. Colocalization alone does not establish a molecular transport activity. [Primary study, tubuloid images](https://pubmed.ncbi.nlm.nih.gov/41308066/) |
| Interaction search | The human STRING query for 9606.ENSP00000374234 associates TMEM72 with TMEM213 (9606.ENSP00000390407), score 0.516. The text-mining channel scores 0.499, coexpression 0.075 and experiments zero. | This edge provides no experimental support for direct binding between these proteins. [Query and channel scores](evidence/partners.json) |

The study's affinity proteomics results motivated a hypothesis involving ciliary cholesterol transport. The imaging, genetic observations and protein associations answer different questions. The transported substrate and direct molecular activity of either isoform remain unresolved by the measurements summarized here. [Primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC12782617/)

## Reproduction and review

The [six queries](sources.tsv) were run on 2026-12-06 UTC. From this directory, repeat them into a fresh directory and verify the values.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

Two distinct reviewers record the revision checked and the results before this dossier counts toward the milestone.

| Reviewer | Date | Revision | Sources checked and discrepancies |
| --- | --- | --- | --- |
| Codex (OpenAI), author self-review | 2026-12-06 | [1b69066b](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/1b69066b109b1b0fe8986e5b2e0b16a45124c226) | Repeated all six requests in [sources.tsv](sources.tsv). The downloaded records matched the saved evidence for the checks performed. Verified isoform identities, sequence and model confidence, family interval, tissue RNA and association scores. |
| | | | |
