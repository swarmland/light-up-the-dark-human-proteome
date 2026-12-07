# TOMT and the two human products historically called LRTOMT

The DFNB63 discovery paper described human transcripts with two reading frames and detected two protein products by blotting. The methyltransferase-like product called LRTOMT2 corresponds to TOMT. The leucine-rich repeat product called LRTOMT1 corresponds to LRRC51. Both human UniProt records retain LRTOMT as a synonym. In rodents, Lrrc51 and Tomt are separate genes. This dossier counts TOMT as one protein. [Discovery paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC3404732/) · [TOMT](evidence/identity.json) · [LRRC51](evidence/lrrc51.json)

| Historical product | Current human canonical chain | Sequence cross-check |
| --- | --- | --- |
| LRTOMT2 | TOMT, Q8WZ04, 291 residues | All residues match [NP_001138780.1](evidence/canonical.fa). |
| LRTOMT1 | LRRC51, Q96E66, 192 residues | All residues match [NP_660352.1](evidence/lrrc51.fa). |

## Genetics and functional evidence

**Human pedigrees.** The study linked variants at the locus to profound recessive nonsyndromic hearing loss. Its three missense substitutions, Arg81Gln, Trp105Arg and Glu110Lys, map to the TOMT chain. The predicted consequences for LRTOMT1 transcripts differed: two variants lay in the 3′ untranslated region and one was synonymous. The authors also reported a splice-site variant predicted to affect both reading frames. The family observations therefore leave possible contributions from altered LRTOMT1 transcripts open. [Table 1 and Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC3404732/)

**Mouse hair cells.** The mouse study used Tomt (UniProt A1Y9I9). Tagged TMC1 and TMC2 were absent from stereocilia in Tomt-deficient cochlear hair cells, and reintroducing tagged mouse TOMT restored TMC2 localization. Full-length TOMT and its Y108A substitution rescued mechanically evoked currents to similar extents, whereas mouse COMT and the isolated TOMT methyltransferase-like domain failed to rescue. This comparison supports a role independent of methyltransferase activity in this mouse assay. The endogenous substrate and biochemical activity of human TOMT remain unresolved. [Mouse study, Figs. 7–8](https://elifesciences.org/articles/24318)

| Human TOMT evidence | Finding and scope |
| --- | --- |
| Structure | Canonical AlphaFold model AF-Q8WZ04-F1 v6 matches Q8WZ04 sequence version 3 over 1–291 and has mean pLDDT 90.38. This reference prediction does not measure how any of the three variants affects folding. [AlphaFold](evidence/model.json) |
| Domains | InterPro assigns the class I-like SAM-dependent O-methyltransferase interval IPR002935 at 75–288 and a broader methyltransferase superfamily match IPR029063 at 77–290. All three human missense sites fall within both matches. These assignments leave substrate specificity open. [InterPro](evidence/domains.json) |
| Expression | HPA labels ENSG00000284922 as LRTOMT. Its group-enriched bulk RNA summary reports 4.8 nTPM in fallopian tube and 8.5 in testis. This RNA record does not quantify either translated protein in cochlear hair cells. [HPA](evidence/atlas.json) |
| Associations | The human TOMT–MAOB STRING edge scores 0.989 combined, 0.886 for text mining and zero for experiments. This record supplies no direct binding measurement. [STRING](evidence/partners.json) |

## Reproduction and review

The [nine source queries](sources.tsv) were retrieved on 2026-12-06 UTC. Run `python3 verify.py evidence` here for the saved files. To verify fresh records, run the following commands.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [659d55e520ec](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/659d55e520ec660405321cad722452ef29b954b0) | Checked the two human reading frames in the discovery paper and the mouse rescue experiments in Figs. 7–8. Tagged mTOMT restored TMC2 localization and the Y108A construct rescued evoked currents. [Human paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC3404732/) · [Mouse paper](https://elifesciences.org/articles/24318) |
| | | | |
