# Human taperin and the stereocilia pivot

Human genetic evidence links TPRN, originally C9orf75, to recessive hearing loss at the DFNB79 locus. Direct evidence that taperin can bundle actin comes from experiments with purified mouse protein. The assays below establish different parts of that connection. [Family study](https://pubmed.ncbi.nlm.nih.gov/20170899/) · [Actin study](https://pubmed.ncbi.nlm.nih.gov/40471101/)

| Evidence | Observation and scope |
| --- | --- |
| Human families | Targeted capture and sequencing of the DFNB79 interval identified the C9orf75 nonsense allele c.1056G>A in family PKDF741. Sequencing the other linked families identified c.1244delC, c.44_54dup and c.42_52del in PKDF517, PKDF280 and PKDF1129, respectively. The study reported these positions on NM_001128228.1, whose predicted protein starts 61 residues later than the current 711-residue reference. In the same paper, antibody staining localized the protein at the tapered base of stereocilia in mouse cochlea. [Discovery study](https://pubmed.ncbi.nlm.nih.gov/20170899/) |
| Mouse tissue | Taperin-deficient mice developed progressive hearing loss, stereocilia retraction and fusion, and distorted rootlets. TRIOBP-5 and ANKRD24 were progressively lost from mechanosensory rows. These tissue observations describe the phenotype of protein loss. [Mouse study](https://pubmed.ncbi.nlm.nih.gov/40471101/) |
| Biochemistry | Negative-stain electron microscopy showed flexible actin bundles with purified full-length mouse taperin. In fluorescence imaging and low-speed co-sedimentation, the mouse 1–170 and 1–300 fragments also bundled actin, with stronger cross-linking for the full-length protein. The experiments used mouse RefSeq NP_780495.2. Bundling by the human alleles remains unmeasured. [Purified-protein study, Figs. 3 and 5](https://doi.org/10.1083/jcb.202408026) |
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
| Codex (OpenAI), author review | 2026-12-07 | [7cc128150f74](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/7cc128150f746be6062d0e3ed34e6d6c50914df8) | Purified tagged full-length mouse taperin produced F-actin bundles in vitro. Negative-stain electron microscopy and low-speed co-sedimentation provide complementary readouts. [Figs. 3 and 5](https://doi.org/10.1083/jcb.202408026) |
| | | | |
