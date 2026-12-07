# Human RP1L1 in retina

Human retinal tissue expresses RP1L1 RNA. Evidence for the protein in both rods and cones comes from immunostaining cynomolgus monkey retina. The studies also describe repetitive sequence in the human protein, making the reference sequence and the confidence of any structural interpretation important. [Human transcript and sequence study](https://pmc.ncbi.nlm.nih.gov/articles/PMC2580755/) · [Primate localization study](https://pmc.ncbi.nlm.nih.gov/articles/PMC2933341/)

**Identity.** Human RP1L1, UniProt Q8IWN7, sequence version 5 and entry version 159, has 2,400 residues. RefSeq NP_849188.4 matches the complete canonical sequence. The historical study reports polymorphic repeats, so this match establishes the reference used for coordinates. [UniProt](https://www.uniprot.org/uniprotkb/Q8IWN7/entry) · [RefSeq record](evidence/refseq.fa)

| Evidence | Finding | Interpretation |
| --- | --- | --- |
| Human expression | Screening multiple-tissue cDNA panels detected RP1L1 expression only in retina among the tissues examined. The retinal developmental time course in the same publication used mice. | The panel establishes human retinal transcription within its sampling limits. [Primary study, expression results and Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC2580755/) |
| Primate localization | Antibody staining in cynomolgus monkey retinal sections localized RP1L1 to rods and cones. The authors also used peanut agglutinin to mark cones. | The images resolve photoreceptor cell types in macaque tissue. Human families in the study provided genetic evidence. [Primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC2933341/) |
| Mouse retinal and rod physiology | At six months, mice heterozygous at both Rp1 and Rp1L1 had a larger reduction in electroretinogram a-wave amplitude than the sum of the reductions in single heterozygotes (Fig. 5C). Recordings from individual double-heterozygous rods also showed reduced photosensitivity and dark current (Fig. 6 and Table 1). | These comparisons support a genetic interaction affecting rod function. [Mouse physiology study](https://pmc.ncbi.nlm.nih.gov/articles/PMC2748320/) |
| Cellular and retinal association | Reciprocal immunoprecipitation recovered tagged full-length Rp1 with an Rp1L1 N-terminal fragment (residues 1–361) from COS7 lysates (Fig. 7A). In the retinal lysate assay, a GST-tagged fragment of mouse Rp1 (27–365) recovered endogenous Rp1L1 detected by immunoblot (Fig. 7B). | The assays support association in extracts. They leave direct binding between purified, full-length human proteins unresolved. [Biochemical assays and Fig. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC2748320/) · [Citation record](evidence/study.json) |
| Human tissue atlas | HPA ENSG00000183638 lists retina at 41.0 nTPM in the tissue-specific RNA summary. | The bulk RNA value cannot apportion expression between rods and cones. [HPA](https://www.proteinatlas.org/ENSG00000183638) · [Snapshot](evidence/atlas.json) |
| Structure prediction | AF-Q8IWN7-F1 covers residues 1–2400. Mean pLDDT is 38.47, and 85.2% of residues have very low confidence. | Full-length sequence coverage offers little evidence for a specific overall fold here. The canonical model and shorter isoform entry are individually identifiable in the response. [AlphaFold DB](https://alphafold.ebi.ac.uk/entry/Q8IWN7) · [Snapshot](evidence/model.json) |
| Domains | InterPro assigns two doublecortin domains (IPR003533), at residues 29–116 and 147–231. | These are sequence-profile matches. Superfamily annotations in the same response use different boundaries. [InterPro](https://www.ebi.ac.uk/interpro/protein/UniProt/Q8IWN7/) · [Snapshot](evidence/domains.json) |
| Interactions | STRING associates RP1L1 (9606.ENSP00000371923) with MSRA (9606.ENSP00000313921), combined score 0.946. Text mining scores 0.945, coexpression 0.075 and experiments zero. | Direct physical binding remains unverified by this edge. [Scored partner records](evidence/partners.json) |

## Reproduction and review

The [source list](sources.tsv) records seven requests retrieved on 2026-12-06 UTC. Repeat them from this directory and check the returned values:

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

Each of two distinct reviewers records the date, revision and outcome before this dossier counts toward the milestone.

| Reviewer | Date | Revision | Sources checked and discrepancies |
| --- | --- | --- | --- |
| Codex (OpenAI), author re-review | 2026-12-07 | [5e49054fc6b0](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/5e49054fc6b0630e5e7ac10bbfe0de8ab1335a3e) | Replayed all seven source requests and passed the saved and fresh verifiers. Rechecked reduced dark current in the tested mouse double-heterozygous rods and the separate RP1–RP1L1 association experiments in cellular and retinal lysates. [Figs. 6–7 and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC2748320/) |
| | | | |
