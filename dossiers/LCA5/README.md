# Lebercilin and transport through photoreceptor cilia

Human genetic evidence links LCA5 to early retinal disease. Experiments in cultured cells and mouse retina address how lebercilin participates in transport through the cilium connecting the inner and outer segments of a photoreceptor. [Primary study records](evidence/studies.xml)

| Evidence | Finding |
| --- | --- |
| Human families | Five families with Leber congenital amaurosis had homozygous nonsense or frameshift variants in LCA5. In a sixth family, investigators found no detectable LCA5 transcript. [Family study](https://pubmed.ncbi.nlm.nih.gov/17546029/) |
| Protein associations in cells | Affinity proteomics in HEK293T cells recovered intraflagellar transport proteins with lebercilin. Two disease-associated forms lost the reported association. Co-purification leaves unresolved which contacts are direct. [Primary experiment](https://www.jci.org/articles/view/45627) |
| Mouse photoreceptors | Inactivation of Lca5 altered opsin distribution and impaired light-dependent arrestin translocation. These observations support a role in transport through the connecting cilium. The experiments did not measure direct lebercilin binding to opsin or arrestin. [Mouse study](https://pubmed.ncbi.nlm.nih.gov/21606596/) |
| Sequence and predicted structure | Human UniProt Q86VQ0 sequence version 2 matches RefSeq NP_859065.2 over 697 residues. AlphaFold AF-Q86VQ0-F1 v6 covers residues 1–697 with mean pLDDT 63.22. The single-chain model leaves the transport complex interface unresolved. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domains | InterPro places the lebercilin domain IPR028933 at residues 100–292 and the broader lebercilin-like family entry IPR026188 at 1–696. [InterPro](evidence/domains.json) |
| Expression | HPA reports low tissue specificity for bulk RNA from ENSG00000135338. This measure does not provide a photoreceptor-specific abundance. [HPA](evidence/atlas.json) |
| Network | STRING reports a human OFD1 association for ENSP00000376686 with combined score 0.893 and experimental channel 0.456. The database score describes a different observation from the IFT co-purification experiment. [STRING](evidence/partners.json) |

## Reproduction and review

The [seven source queries](sources.tsv) were retrieved on 2026-12-06 UTC. Run `python3 verify.py evidence` from this directory to check the saved records. To repeat on fresh responses, run the following commands.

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
