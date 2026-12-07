# Human otogelin-like protein (OTOGL)

**What places OTOGL in the inner ear?** In two human families, variants in OTOGL segregated with moderate sensorineural hearing loss. In the same study, human fetal inner-ear tissue showed OTOGL transcription. The cellular localization evidence below comes from embryonic and postnatal mouse cochlea. These results support a role in hearing while leaving the physical contacts made by the human protein unresolved. [Yariz et al., human pedigrees and Figures 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3487139/)

**Identity.** The canonical human OTOGL protein is UniProt Q3ZCN5, sequence version 6, entry version 136. RefSeq proteins NP_775862.4, NP_001365538.2 and NP_001365539.2 each match the full 2,353-residue sequence. OTOG denotes a separate gene. [Canonical record](https://www.uniprot.org/uniprotkb/Q3ZCN5/entry) · [RefSeq sequences](evidence/refseq.fa)

| Evidence | Finding | Scope |
| --- | --- | --- |
| Human expression | Figure 2 reports qPCR measurements normalized to GUSB. Among the fetal human tissues tested, the inner ear had the highest OTOGL transcript level. | The assay measured RNA in tissue. It does not localize protein to a particular cell type. [Figure 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3487139/#fig2) |
| Mouse localization | Immunohistochemistry in embryonic day 17.5 mouse cochlea detected OTOGL at the base of the developing tectorial membrane and in Claudius cells. | This provides anatomical detail for the mouse developmental stage examined. [Figure 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC3487139/#fig3) |
| Postnatal mouse ultrastructure | Scanning electron microscopy showed reduced cohesion of the outer hair-cell stereocilia bundles in Otogl-null mice at postnatal days 12–14 (Fig. 2 and supplementary Fig. S1). | This identifies a tissue phenotype as the mature links develop. [Primary microscopy study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6926040/) |
| Age-dependent stereocilin localization | At P6, stereocilin staining persisted at tall stereocilia tips in Otogl-null mice but was lost there in Otog-null mice (Fig. 7A–C). By P14, the V-shaped stereocilin-positive imprints on the underside of the tectorial membrane seen in controls were absent in both mutants (Fig. 7J–L). | The authors infer interdependent localization in mouse hair bundles. Direct physical binding between the human proteins remains unresolved by these images. [Fig. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC6926040/) · [Citation record](evidence/study.json) |
| Tissue atlas | The HPA gene record ENSG00000165899 lists kidney at 4.8, heart muscle at 4.1 and intestine at 1.5 nTPM in its tissue-specific RNA summary. | The atlas and fetal inner-ear qPCR use different tissue panels and units. [HPA record](https://www.proteinatlas.org/ENSG00000165899) · [Snapshot](evidence/atlas.json) |
| Structure prediction | AlphaFold DB model AF-Q3ZCN5-F1 v6 spans residues 1–2353, with a mean pLDDT of 72.0. | This is full sequence coverage. The mean does not establish how domains are oriented relative to one another or how they bind another protein. [Model](https://alphafold.ebi.ac.uk/entry/Q3ZCN5) · [Snapshot](evidence/model.json) |
| Domain predictions | InterPro assigns four von Willebrand factor type D intervals (IPR001846) at 113–297, 472–654, 937–1115 and 1525–1723. A C-terminal cystine-knot match (IPR006207) spans 2261–2353. | These are selected sequence-profile matches. The full response retains overlapping matches and superfamily assignments. [InterPro](https://www.ebi.ac.uk/interpro/protein/UniProt/Q3ZCN5/) · [Snapshot](evidence/domains.json) |
| Interaction evidence | STRING associates OTOGL (9606.ENSP00000447211) with STRC (9606.ENSP00000401513) at 0.947. The database, text-mining and experimental channel scores are 0.800, 0.743 and 0.063, respectively. | The combined score supports an association. The record alone does not identify a direct binding assay in human inner ear. [Partner IDs and channel scores](evidence/partners.json) |

## Reproduction and review

The seven [source queries](sources.tsv) were retrieved on 2026-12-06 UTC. To repeat the database and sequence checks from this directory, run:

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

Two distinct reviewers must record their checks before the dossier counts toward the milestone.

| Reviewer | Date | Revision | Sources checked and discrepancies |
| --- | --- | --- | --- |
| Codex (OpenAI), author re-review | 2026-12-07 | [41d01d3a7a16](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/41d01d3a7a16cb391d3f149ce88ba7705e526b27) | Replayed all seven source requests and passed the saved and fresh verifiers. Checked the mouse hair-bundle cohesion and stereocilin microscopy. Fig. 7 reports that wild-type P14 mice showed rows of stereocilin-positive tectorial membrane imprints that were absent in Otogl-null and Otog-null mice. [Primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6926040/) |
| | | | |
