# Human taperin and the stereocilia pivot

Human genetic evidence links TPRN, originally C9orf75, to recessive hearing loss at the DFNB79 locus. Direct evidence that taperin can bundle actin comes from experiments with purified mouse protein. The assays below establish different parts of that connection. [Family study](https://pubmed.ncbi.nlm.nih.gov/20170899/) · [Actin study](https://pubmed.ncbi.nlm.nih.gov/40471101/)

| Evidence | Observation and scope |
| --- | --- |
| Human families | Sequencing the DFNB79 interval identified a nonsense variant in C9orf75 in one consanguineous family. The other three linked families carried three further frameshift alleles. In the same paper, antibody staining localized the protein at the tapered base of stereocilia in mouse cochlea. [Discovery study](https://pubmed.ncbi.nlm.nih.gov/20170899/) |
| Mouse tissue | Taperin-deficient mice developed progressive hearing loss, stereocilia retraction and fusion, and distorted rootlets. TRIOBP-5 and ANKRD24 were progressively lost from mechanosensory rows. These tissue observations describe the phenotype of protein loss. [Mouse study](https://pubmed.ncbi.nlm.nih.gov/40471101/) |
| Biochemistry | Purified full-length mouse taperin cross-linked filamentous actin into flexible bundles. The study attributed bundling activity to the N-terminal region. It did not directly measure bundling by human taperin in the four pedigrees. [Purified-protein study](https://pubmed.ncbi.nlm.nih.gov/40471101/) |
| Human reference structure | UniProt Q4KMQ1 sequence version 2 matches NP_001121700.2 across 711 residues. Canonical AlphaFold model AF-Q4KMQ1-F1 v6 covers 1–711 with mean pLDDT 54.44. This prediction provides limited support for the shape of an actin-bound interface. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domain assignments | InterPro reports a phostensin/taperin N-terminal domain at 8–87 (IPR025903) and a PP1-binding domain match at 469–597 (IPR025907). The first interval annotates the human sequence. Its boundaries alone cannot define the mouse fragment sufficient for bundling. [InterPro](evidence/domains.json) |
| Expression | HPA ENSG00000176058 reports enhanced tissue RNA, including pancreas at 89.1 nTPM. This bulk measurement leaves cochlear hair-cell protein abundance unresolved. [HPA](evidence/atlas.json) |
| Associations | The human STRING TPRN–CLIC5 edge scores 0.999 combined, 0.999 for experiments and 0.556 for text mining. The record gives no binding affinity or specific contact between purified human proteins. [STRING](evidence/partners.json) |

## Reproduction and review

The [seven source queries](sources.tsv) were retrieved on 2026-12-06 UTC. Run `python3 verify.py evidence` here for the saved records. To repeat the checks against fresh responses, use the following commands.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| | | | |
| | | | |
