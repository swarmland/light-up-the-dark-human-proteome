# Human filensin and the processed lens membrane-associated tail

Human filensin (BFSP1) has a 665-residue canonical precursor. UniProt Q12934 sequence version 3 matches RefSeq NP_001186.1 across the full chain. The segment at residues 429–440 is EDVPDGGQISKG. Cleavage after Asp433 exposes Gly434 at the start of the 232-residue tail. The membrane study's abstract uses both D433 and G433. The canonical sequence resolves the discrepancy. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [Membrane study](https://pubmed.ncbi.nlm.nih.gov/37371051/)

| Evidence | Finding |
| --- | --- |
| Human recessive pedigree | In a consanguineous family of Indian origin with developmental cataracts, linkage and sequencing identified a 3,343-bp deletion encompassing exon 6. The authors predicted a frameshift. They reported a maximum LOD of 5.4 and found the deletion absent from 50 controls. [PMID 17225135](https://pubmed.ncbi.nlm.nih.gov/17225135/) |
| Human dominant pedigree | In a five-generation Chinese family with bilateral congenital nuclear cataracts, heterozygous p.Asp348Asn segregated with the phenotype and was absent from 200 unrelated controls. The experiment establishes segregation in this family. Its effect on tail processing remains unresolved. [PMID 24379646](https://pubmed.ncbi.nlm.nih.gov/24379646/) |
| Fragment experiments | Circular dichroism of residues 434–467 showed increased helicity with trifluoroethanol. Recombinant human residues 434–665 and 434–548 bound bilayers made from bovine lens membrane lipids by surface plasmon resonance. EGFP-tagged tail constructs localized to plasma membranes and vesicles in human MCF7 cells. These preparations support membrane association by the tail. How the intact filament presents this segment in native human lens fibers remains open. [Figs. 4–5 and Table 1, PMID 37371051](https://pmc.ncbi.nlm.nih.gov/articles/PMC10297038/) |
| Predicted structure and domains | AlphaFold AF-Q12934-F1 v6 spans 1–665, with mean pLDDT 63.78. This single-chain prediction leaves filament packing unresolved. The InterPro intermediate filament rod match IPR039008 spans 39–320 and the filensin family match IPR042358 spans 1–665. The cleavage site is C-terminal to the rod match. [Model](evidence/model.json) · [InterPro](evidence/domains.json) |
| Expression | HPA ENSG00000125864 classifies bulk tissue RNA as having low tissue specificity. This field provides no lens fiber protein abundance or cleavage measurement. [HPA](evidence/atlas.json) |
| Associations | Human STRING reports BFSP2 at 0.999 combined and 0.869 experimental, and MIP at 0.769 combined and zero experimental. These scores summarize network evidence. The lipid-bilayer assay above directly measured fragment binding to lipid. [STRING](evidence/partners.json) · [Primary study](https://pubmed.ncbi.nlm.nih.gov/37371051/) |

## Reproduction and review

The [seven source queries](sources.tsv) were retrieved on 2026-12-06 UTC. Run `python3 verify.py evidence` here for the saved records. To repeat the live checks, run the following commands from the same directory.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [f3908cc09b28](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/f3908cc09b2808d45cccba8bb93bf9157c3aa358) | The canonical sequence places the cleavage boundary at Asp433–Gly434. Fig. 4 and Table 1 measure binding of two human tail fragments to bovine lens lipids by surface plasmon resonance. [Primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10297038/) |
| | | | |
