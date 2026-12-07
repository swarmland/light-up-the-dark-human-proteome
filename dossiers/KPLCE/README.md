# Human KPLCE (XP32)

**What does XP32 do in the epidermis?** Its RNA is strongly enriched in human skin. The expression measurements, sequence-family match and network scores below leave its precise biochemical role unresolved. The primary study uses the older symbol C1orf68. [Human skin transcriptomics study](https://doi.org/10.1369/0022155414562646)

**Identity.** KPLCE, C1orf68, LEP7 and XP32 refer to human UniProt Q5T750, entry version 133, sequence version 1. All 250 residues match RefSeq NP_001019850.1 and the AlphaFold sequence. UniProt flags an older translation, AAB83961.1, for a frameshift. [Canonical record](https://www.uniprot.org/uniprotkb/Q5T750/entry) · [RefSeq comparison sequence](evidence/refseq.fa)

**Historical XP32 sequence.** NCBI labels AAB83961.1 as a partial human protein. Its first 104 residues match canonical KPLCE residues 131–234 exactly and occur only once in the reference. The sequences first differ at historical Lys105 and canonical Arg235. The historical record ends with KSRSPALL at 105–112, while canonical residues 235–250 read RSRGPACCDHEDDCCC. UniProt annotates the historical translation with a frameshift caution. The protein comparison maps the overlap but does not locate a nucleotide-level change. [Historical translation](evidence/historical.fa) · [UniProt caution](evidence/identity.json) · [Current RefSeq](evidence/refseq.fa)

| Evidence | Observation | Interpretation |
| --- | --- | --- |
| Expression in human biopsies | Table 2 reports mean C1orf68 RNA expression of 385.8 FPKM across three skin samples. The highest mean in other sampled tissues was 0.1 FPKM. | This establishes skin enrichment in the sampled panel. Table 2 classifies cellular location by prediction. It provides no protein-localization assay for XP32. [Edqvist et al., Table 2](https://doi.org/10.1369/0022155414562646) |
| Reference expression atlas | The HPA tissue-specific RNA summary for ENSG00000198854 lists skin 1 at 639.5 nTPM. | FPKM and nTPM use different normalizations. The two reported values should be interpreted within their respective datasets. [Human Protein Atlas](https://www.proteinatlas.org/ENSG00000198854) · [Snapshot](evidence/atlas.json) |
| Structure | AlphaFold DB v6 model AF-Q5T750-F1 has a mean pLDDT of 44.94, with 68.4% of residues in the very-low-confidence category. | The model provides limited support for assigning a fold or binding interface. [AlphaFold record](https://alphafold.ebi.ac.uk/entry/Q5T750) · [Snapshot](evidence/model.json) |
| Domain search | InterPro reports family IPR053348 over residues 32–156 inclusive. Its underlying PANTHER entry is PTHR35022. | This is a family classification. The matched interval does not establish an independently folded domain. [InterPro record](https://www.ebi.ac.uk/interpro/protein/UniProt/Q5T750/) · [Snapshot](evidence/families.json) |
| Interactions | Human STRING query 9606.ENSP00000357764 returns KPRP (9606.ENSP00000475216) with a combined score of 0.925. Experimental, coexpression and text-mining channel scores are 0.453, 0.738 and 0.522 respectively. | This is evidence for a functional association. The summarized edge does not identify a direct binding assay, interface or mechanism. [Query and channel scores](evidence/partners.json) |

## Reproduce the records

Snapshots were retrieved on 2026-12-06 UTC. From this directory, fetch all seven [source requests](sources.tsv) into a fresh directory and check the records.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

## Review

Each of two distinct reviewers records the revision, sources checked, and discrepancies before the dossier counts toward the milestone.

| Reviewer | Date | Revision | Checks and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author re-review | 2026-12-07 | [259292d115](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/259292d115ea0a564df21cd0383e22a2a115a076) | Seven saved and live records passed. Table 2 reports 385.8 FPKM in skin and a maximum of 0.1 FPKM in other sampled tissues for C1orf68. The study's tabulated cellular location is a prediction. [Table 2](https://doi.org/10.1369/0022155414562646) |
| | | | |
