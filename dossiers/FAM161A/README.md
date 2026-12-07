# FAM161A in the photoreceptor connecting cilium

The human canonical chain Q3B820-1 (UniProt entry 148, sequence version 2) matches the 660 residues of RefSeq NP_115556.2. The mouse structural studies help interpret the human localization result. They leave the structural consequences in human photoreceptors open. [UniProt](evidence/identity.json) · [RefSeq](evidence/refseq.fa)

| Evidence | Observation |
| --- | --- |
| Human tissue | Antibody imaging of unfixed human retinal sections placed FAM161A in the ciliary region joining the inner and outer photoreceptor segments. A separate study localized it at the base of the connecting cilium in human, rat and mouse. [PMID 22791751](https://pubmed.ncbi.nlm.nih.gov/22791751/) · [PMID 22940612](https://pubmed.ncbi.nlm.nih.gov/22940612/) |
| Mouse ultrastructure | In Fam161a tm1b homozygous mouse retina, expansion microscopy showed a transient POC5-positive scaffold at postnatal days 7–10, followed by scaffold loss and spreading of ciliary microtubule doublets. Rhodopsin signal progressively declined from postnatal day 30 as outer-segment discs became disorganized. The temporal observations concern the mouse model. [PMID 35709082](https://pmc.ncbi.nlm.nih.gov/articles/PMC9202906/) |
| Human expression | The Human Protein Atlas classifies FAM161A tissue RNA as enriched in retina, at 26.9 nTPM. Bulk RNA gives no subcellular coordinates. [HPA ENSG00000170264](evidence/atlas.json) |
| Structure | AlphaFold DB returns three model records. The canonical AF-Q3B820-F1 v6 spans 1–660, with mean pLDDT 66.38 and 29.7% of residues in the very-low-confidence bin. This single-chain prediction leaves contacts within the ciliary scaffold unresolved. [Model records](evidence/model.json) |
| Domain search | InterPro assigns the FAM161A/B family IPR019579 to residues 235–576. This is a sequence-family match. A minimal scaffold-binding fragment has yet to be established by this evidence. [InterPro](evidence/domains.json) |
| Experimental association | In COS-7 cell lysates, tagged full-length FAM161A and its C-terminal fragment recovered tagged lebercilin by GST pull-down. A reciprocal pull-down recovered both FAM161A constructs with GST-lebercilin. These assays support an association using expressed constructs. Their result does not identify the stoichiometry of the native photoreceptor scaffold. [Fig. 7, PMID 22940612](https://doi.org/10.1093/hmg/dds368) |
| Network | Human STRING associates FAM161A with CCT2 at 0.937 combined, including coexpression 0.823, database 0.615 and experiments 0. These scores supply no direct binding measurement. [STRING channels](evidence/partners.json) |

## Reproduction and review

Run from this directory. The [source queries](sources.tsv) include six records from 2026-12-06 UTC and the [study citations](evidence/studies.json) from 2026-12-07 UTC. Verify saved evidence with `python3 verify.py evidence`. To compare live database records, use:

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [1ffb48495bcf](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/1ffb48495bcf37a44e7c1b68e62273f5dcb3ecfd) | Immunofluorescence on unfixed human retinal sections localized FAM161A to the narrow ciliary region between photoreceptor inner and outer segments. [Primary localization study](https://pubmed.ncbi.nlm.nih.gov/22791751/) |
| | | | |
