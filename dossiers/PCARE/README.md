# Human PCARE at the photoreceptor connecting cilium

The protein originally called C2orf71 is implicated in the formation of new disks at the base of the photoreceptor outer segment. Experiments link PCARE to recruitment of the actin regulator WASF3. The cellular and tissue findings support a model of membrane expansion; they leave the detailed structure of the assembly unresolved. [Primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7211956/)

**Identity.** Human UniProt A6NGG8 (entry version 126, sequence version 1) lists C2orf71 as a synonym of PCARE. All 1,288 residues match RefSeq NP_001025054.1. [Canonical record](https://www.uniprot.org/uniprotkb/A6NGG8/entry) · [RefSeq sequence](evidence/refseq.fa)

| Evidence | Finding and interpretation |
| --- | --- |
| Human tissue and cellular models | Microscopy of human donor retina localized components of the PCARE module near the base of the outer segment. In developing human retinal organoids the authors observed endogenous PCARE and WASF3 at expanding ciliary tips. The organoids provide a developmental model for the anatomical observation. [Primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7211956/) |
| Mouse phenotype | In one-month-old Pcare-deficient mice, the connecting-cilium region showed reduced WASF3 and F-actin signal; the axonemal marker remained detectable. This supports a role for Pcare in organizing the module in mouse photoreceptors. [Mouse retina results](https://pmc.ncbi.nlm.nih.gov/articles/PMC7211956/) |
| Experimental interaction | WASF3 was recovered in yeast two-hybrid and tandem affinity purification screens for PCARE partners. The first tests interaction in a heterologous system, the second recovers associated proteins. The results support an association without specifying a binding affinity in human retina. [Primary study, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7211956/) |
| Reference expression atlas | HPA ENSG00000179270 lists retina at 26.4 nTPM in its tissue-specific RNA summary. Bulk RNA does not localize PCARE within a photoreceptor. [HPA](https://www.proteinatlas.org/ENSG00000179270) · [Snapshot](evidence/atlas.json) |
| Structure prediction | AlphaFold DB model AF-A6NGG8-F1 covers residues 1–1288 with mean pLDDT 43.78. The very-low-confidence fraction is 82%. Assigning a binding surface from the overall model would exceed the evidence. [Model](https://alphafold.ebi.ac.uk/entry/A6NGG8) · [Snapshot](evidence/model.json) |
| Domain search | InterPro IPR029352 assigns the photoreceptor cilium actin regulator family over residues 1–1266. This classification provides no experimentally resolved domain boundary. [InterPro](https://www.ebi.ac.uk/interpro/protein/UniProt/A6NGG8/) · [Snapshot](evidence/domains.json) |
| Network association | The human STRING association between PCARE and IMPG2 scores 0.840. The text-mining score is 0.837 and the experimental channel is zero. This edge supplies no direct binding measurement. [Partner records](evidence/partners.json) |

## Reproduction and review

The [source requests](sources.tsv) were made on 2026-12-06 UTC. Repeat them from this directory to check the reported database values.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

Each of two distinct reviewers records the revision, sources checked and findings before milestone credit.

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [89a81f0fecdd](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/89a81f0fecddb327c8479a332f61bbacc44ba15f) | The primary microscopy study observed endogenous PCARE and WASF3 at expanding ciliary tips in developing human retinal organoids. [Organoid microscopy](https://pmc.ncbi.nlm.nih.gov/articles/PMC7211956/) |
| | | | |
