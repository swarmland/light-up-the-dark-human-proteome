# P4HTM isoforms, HIDEA variants and calcium binding

Biallelic P4HTM variants were reported in HIDEA syndrome. Human P4H-TM has an EF-hand domain within its catalytic region. The soluble human construct binds calcium, and earlier assays measured hydroxylation of a recombinant HIF-1α domain. [Family study](https://pubmed.ncbi.nlm.nih.gov/30940925/) · [Later cohort](https://doi.org/10.1111/cge.14203) · [Structure and calcium study](https://doi.org/10.1074/jbc.RA120.016542) · [Hydroxylation study](https://pubmed.ncbi.nlm.nih.gov/17726031/)

| Evidence | Finding and scope |
| --- | --- |
| Human allele and isoform mapping | Kraatari-Tiri and colleagues reported homozygous NM_177939.3:c.1371G>A (p.Trp457Ter) in an affected individual from a consanguineous family. NM_177939.3 encodes NP_808808.1, identical to reviewed UniProt Q9NXG6 v2 at 502 residues. The 563-residue NM_177938.2 product NP_808807.2 inserts 61 residues after short-form residue 358. The corresponding long-form coordinate is Trp518, and both reference codons are TGG. The same coding substitution projects to c.1554G>A on NM_177938.2. This coordinate projection follows from the saved references. [Cohort, section 3.2 and Fig. 2](https://doi.org/10.1111/cge.14203) · [Short transcript](evidence/short.gb) · [Long transcript](evidence/long.gb) · [UniProt](evidence/identity.json) |
| Human crystal construct | 6TP5 is a 2.25 Å X-ray structure. Both submitted polymer sequences consist of six leading histidines and short-form residues 88–502 with an Ala99Val mismatch to the current reference. This is the deposited sequence range. The clinical paper discusses resolved residues 107–481. The entry records four calcium ions, two Fe(II) ions and two N-oxalylglycine molecules. [Structure study](https://doi.org/10.1074/jbc.RA120.016542) · [Entry](evidence/structure.json) · [Polymer](evidence/chain.json) · [Calcium](evidence/calcium.json) · [Iron](evidence/iron.json) · [Cosubstrate analog](evidence/analogue.json) |
| Measured binding and substrate assays | Isothermal titration calorimetry of soluble P4H-TM reported a calcium dissociation constant of 23 µM using a model with two equivalent sites. An earlier study detected hydroxylation of a recombinant HIF-1α oxygen-dependent degradation domain. The shorter HIF peptides tested did not give the same activity. The physiological substrate scope remains unresolved. [Calcium study, Fig. 4 and Table 2](https://doi.org/10.1074/jbc.RA120.016542) · [Earlier substrate assay](https://pubmed.ncbi.nlm.nih.gov/17726031/) |
| Variant solubility | The 2019 family study reported insoluble products for three distinct variant constructs lacking the transmembrane region after insect-cell expression. The study used gels and immunoblots to assess the recombinant preparations. [Rahikkala et al., Fig. 3](https://doi.org/10.1038/s41436-019-0503-4) |
| Human prediction, domains and tissue | AF-Q9NXG6-F1 v6 covers residues 1–502 with mean pLDDT 81.06. InterPro places IPR002048 at 192–252 and the prolyl-hydroxylase catalytic family IPR044862 at 314–458. HPA ENSG00000178467 reports choroid plexus-enhanced bulk RNA at 161.1 nTPM. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Database association | STRING maps human P4HTM to identifier 9606.ENSP00000341422, which UniProt links to the long form. The EGLN2 association has combined score 0.639 and text-mining score 0.631. [STRING](evidence/partners.json) · [UniProt](evidence/identity.json) |

## Reproduction and review

The [fifteen source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [d7de91fc05](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/d7de91fc0537f5b9b57329812d7e9ce2a810f974) | Replayed fifteen source requests. Verified the complete 502- and 563-residue isoforms, the 61-residue insertion, the clinical TGG-to-TGA codon in both coordinate systems, and both 6TP5 chains plus calcium, Fe(II) and cosubstrate analog. Reviewed the original calorimetry, hydroxylation and variant solubility endpoints. |
