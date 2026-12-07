# TTLL5 retinal dystrophy and RPGR glutamylation

Biallelic TTLL5 variants cause retinal dystrophy with cone involvement. Human structural and biochemical work identifies how TTLL5 recognizes the photoreceptor RPGR isoform. Mouse retina experiments measure the loss of RPGR glutamylation when Ttll5 is disrupted. [Human pedigrees](https://pubmed.ncbi.nlm.nih.gov/24791901/) · [Mouse and cell assays](https://pubmed.ncbi.nlm.nih.gov/27162334/) · [Human structure](https://doi.org/10.1083/jcb.202508020)

| Evidence | Finding and scope |
| --- | --- |
| Human retinal families | The original study described five affected people from four families. Two siblings carried homozygous c.1627G>T (p.Glu543Ter), and their unaffected sibling was heterozygous. A separate proband carried homozygous c.1627G>A (p.Glu543Lys). The study numbered alleles on NM_015072.4, whose annotated translation matches the 1,281-residue NP_055887.3 and UniProt Q6EMB2 sequence version 3. The current linked transcript is NM_015072.5. [Original study, Fig. 3 and Table 2](https://discovery.ucl.ac.uk/id/eprint/1430048/1/1-s2.0-S000292971400175X-main.pdf) · [Archived transcript](evidence/historical.gb) · [Current RefSeq protein](evidence/canonical.fa) · [UniProt](evidence/identity.json) |
| Human recognition-domain structure | PDB 9PHH is a 2.80 Å X-ray structure of an engineered fusion of the TTLL5 cofactor-interacting domain (NP_055887.3 residues 658–820) and the RPGR ORF15 basic-domain fragment (NP_001030025.1 residues 1126–1152). The 209-residue deposited chain A also contains one additional N-terminal Ser and a 17-residue linker. The refined model includes TTLL5 residues 659–811 with the 770–782 loop unresolved and RPGR residues 1129–1152. The structure captures substrate recognition by the noncatalytic domain. [Structure study, materials and methods](https://doi.org/10.1083/jcb.202508020) · [Entry](evidence/structure.json) · [Chain](evidence/ttll5-chain.json) · [RPGR RefSeq](evidence/rpgr.fa) |
| Glutamylation and retinal phenotype | In the cotransfection assay, Glu543Lys gave trace glutamylated RPGR signal and Glu543Ter gave none detectable. Trp1118Ter retained RPGR and tubulin glutamylation in that assay. Ttll5 mutant mouse retinas lost detectable RPGR glutamylation, with no marked change in tubulin glutamylation, followed by progressive photoreceptor degeneration and early cone opsin mislocalization. The cell and mouse assays measure outcomes distinct from the human crystal interface. [Mouse and cell study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4889371/) |
| Prediction, domain and expression | Predicted AlphaFold AF-Q6EMB2-F1 v6 spans residues 1–1281 and has mean pLDDT 61.41. InterPro maps the tubulin-tyrosine ligase/polyglutamylase family IPR004344 to 62–407. HPA ENSG00000119685 reports testis-enhanced bulk RNA at 53.7 nTPM. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | The human STRING RPGR edge scores 0.642 combined, 0.640 in text mining and zero in the experimental channel of this snapshot. The structural and substrate studies give separate experimental evidence for TTLL5 recognition of RPGR ORF15. [STRING](evidence/partners.json) · [Structure study](https://doi.org/10.1083/jcb.202508020) |

## Reproduction and review

The [eleven source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved records, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [33511fb30e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/33511fb30eb84ceca6ffb1f7f55bda57a244bbc5) | Replayed eleven requests, checked the complete archived human translation and reconstructed the deposited TTLL5–RPGR fusion from both versioned protein references. Verified the pedigree, resolved crystal regions and substrate assays against primary reports. |
| | | | |
