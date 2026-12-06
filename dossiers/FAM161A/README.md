# FAM161A in the photoreceptor connecting cilium

The human canonical chain Q3B820-1 (UniProt entry 148, sequence version 2) matches the 660 residues of RefSeq NP_115556.2. The mouse structural studies help interpret the human localization result. They leave the structural consequences in human photoreceptors open. [UniProt](evidence/identity.json) · [RefSeq](evidence/refseq.fa)

| Evidence | Observation |
| --- | --- |
| Human tissue | Antibody imaging of unfixed human retinal sections placed FAM161A in the ciliary region joining the inner and outer photoreceptor segments. A separate study localized it at the base of the connecting cilium in human, rat and mouse. [PMID 22791751](https://pubmed.ncbi.nlm.nih.gov/22791751/) · [PMID 22940612](https://pubmed.ncbi.nlm.nih.gov/22940612/) |
| Mouse ultrastructure | In mouse retinal tissue, expansion microscopy linked Fam161a disruption to loss of the inner scaffold and spreading of ciliary microtubule doublets before outer-segment collapse. The temporal observations concern the mouse model. [PMID 35709082](https://pmc.ncbi.nlm.nih.gov/articles/PMC9202906/) |
| Human expression | The Human Protein Atlas classifies FAM161A tissue RNA as enriched in retina, at 26.9 nTPM. Bulk RNA gives no subcellular coordinates. [HPA ENSG00000170264](evidence/atlas.json) |
| Structure | AlphaFold DB returns three model records. The canonical AF-Q3B820-F1 v6 spans 1–660, with mean pLDDT 66.38 and 29.7% of residues in the very-low-confidence bin. This single-chain prediction leaves contacts within the ciliary scaffold unresolved. [Model records](evidence/model.json) |
| Domain search | InterPro assigns the FAM161A/B family IPR019579 to residues 235–576. This is a sequence-family match. A minimal scaffold-binding fragment has yet to be established by this evidence. [InterPro](evidence/domains.json) |
| Network | Human STRING associates FAM161A with CCT2 at 0.937 combined, including coexpression 0.823, database 0.615 and experiments 0. These scores supply no direct binding measurement. [STRING channels](evidence/partners.json) |

## Reproduction and review

Run from this directory. The [six source queries](sources.tsv) were retrieved on 2026-12-06 UTC. Verify saved evidence with `python3 verify.py evidence`. To compare live database records, use:

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| | | | |
| | | | |
