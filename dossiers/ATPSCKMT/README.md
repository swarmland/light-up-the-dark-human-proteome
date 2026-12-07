# ATPSCKMT and ATP synthase c-subunit methylation

Human ATPSCKMT, originally named FAM173B, is required for c-subunit trimethylation in the studied cells. The mapped lysine uses mature c-subunit numbering. Assembly and respiration experiments measured downstream changes after loss of ATPSCKMT. [Human enzyme study](https://doi.org/10.1074/jbc.RA118.005473) · [Comparative methylation study](https://doi.org/10.1074/mcp.M114.047456)

| Evidence | Finding and scope |
| --- | --- |
| Human enzyme and substrate references | Reviewed human Q6P4H8 sequence version 2 and NP_954584.2 match across 233 residues. The paper numbers the control substitution as Glu117Ala on the enzyme. Reviewed human ATP5MC1 annotates a 75-residue mature chain (precursor residues 62–136) and trimethylation at precursor Lys104. The three versioned c-subunit precursor records share the same 75-residue C-terminal sequence. Mature Lys43 is Lys104 in NP_001002027.1, Lys125 in NP_001002031.1, and Lys110 in NP_001002258.1. The mass-spectrometry peptide shared by the mature chains does not distinguish which precursor produced it. [Enzyme UniProt](evidence/identity.json) · [Enzyme RefSeq](evidence/canonical.fa) · [ATP5MC1 UniProt](evidence/atp5mc1.json) · [ATP5MC1 RefSeq](evidence/atp5mc1.fa) · [ATP5MC2 RefSeq](evidence/atp5mc2.fa) · [ATP5MC3 RefSeq](evidence/atp5mc3.fa) |
| Site-specific mass spectrometry | In human HAP1 cells the mature peptide from the wild-type line carried trimethylated Lys43 and the ATPSCKMT knockout peptide lacked the modification. Wild-type human enzyme restored trimethylation. Glu117Ala did not restore it under the same test conditions. The C. elegans homolog Y39A1A.21 also restored methylation when expressed in human knockout cells. [Małecki et al., Figs. 2–3](https://doi.org/10.1074/jbc.RA118.005473) |
| Assembly and respiration | Native gel and immunoblot analysis of human HAP1 mitochondria found more c-subunit signal in smaller complexes after ATPSCKMT loss, while most signal still migrated with a larger putative ATP synthase complex. Human HAP1 cells deficient in ATPSCKMT generated less ATP in the permeabilized-cell assay and had lower basal and ATP-linked oxygen consumption. Reduced respiration was also measured in mouse Neuro2a cells after loss of the ortholog. [Małecki et al., Figs. 4–5](https://doi.org/10.1074/jbc.RA118.005473) |
| Human prediction and domains | Predicted AF-Q6P4H8-F1 v6 covers residues 1–233 with mean pLDDT 81.94. InterPro reports FAM173A/B IPR026170 at 32–219 and the S-adenosylmethionine-dependent methyltransferase superfamily IPR029063 at 55–215. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) |
| Tissue RNA and association database | HPA ENSG00000150756 reports low tissue specificity in bulk RNA. Human STRING gives CMBL a combined score of 0.883, with 0.881 from text mining and zero for the experimental channel. ATP synthase c-subunit methylation is evidenced separately by the site-specific assay above. [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [eleven source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [12a5e2a3c3](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/12a5e2a3c3d5508c9367ea6b9406e83bde141edb) | Replayed eleven exact source requests, matched the full 233-residue human enzyme, and verified the three mappings of mature Lys43. Checked the HAP1 mass spectrometry and complementation, and the separate native-assembly, ATP generation and respiration measurements. |
