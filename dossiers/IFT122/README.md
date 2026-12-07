# IFT122 cranioectodermal dysplasia and patient cilium measurements

Recessive IFT122 variants cause cranioectodermal dysplasia. The original CED-01 family links a conserved valine substitution to abnormal primary cilium morphology in cultured patient cells. [Walczak-Sztulpa et al.](https://doi.org/10.1016/j.ajhg.2010.04.012)

| Evidence | Finding and scope |
| --- | --- |
| Human allele and isoforms | The CED-01 family carried homozygous p.Val553Gly with segregation. NM_052985.4 confirms c.1658T>G, while the corresponding allele on canonical NM_052989.3 is c.1505T>G (p.Val502Gly). The change is GTG to GGG in both. The longer protein has an additional 51 residues after canonical residue 91. Canonical NP_443715.1 matches reviewed human Q9HBG6 sequence version 2 across 1,241 residues. [Original family, Fig. 2B](https://doi.org/10.1016/j.ajhg.2010.04.012) · [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/RCV000004898/) · [Longer transcript](evidence/NM_052985.4.gb) · [Canonical transcript](evidence/NM_052989.3.gb) |
| Human fibroblast microscopy | Compared with controls, the discovery study observed reduced ciliation frequency and shorter cilia in patient fibroblasts, using acetylated tubulin imaging. Follow-up studies in other families reported concordant defects in ciliogenesis. These cultured-cell measurements address cilium formation and morphology. [Primary study](https://doi.org/10.1016/j.ajhg.2010.04.012) · [Independent study](https://doi.org/10.1002/mgg3.44) |
| Human IFT-A structure | The 3.50 Å IFT-A cryo-EM structure 8BBE includes human IFT122 chain C in author identifiers. Its entity maps to all 1,241 canonical residues, with ambiguous X entries at 208–213. Val502 is specified in the entity sequence. AF-Q9HBG6-F1 v6 spans 1–1241 with mean pLDDT 82.88. [Cryo-EM study](https://doi.org/10.1016/j.cell.2022.11.010) · [RCSB entry](evidence/structure.json) · [Chain](evidence/chain.json) · [AlphaFold](evidence/model.json) |
| Human family, RNA and association | InterPro maps IFT122 family IPR039857 to 1–1239 and second beta-propeller IPR056152 to 356–609. HPA ENSG00000163913 reports testis-enhanced bulk RNA at 44.2 nTPM. Human STRING 9606.ENSP00000296266 lists IFT43 with combined and experimental-channel scores of 0.999. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [source manifest](sources.tsv) lists 11 requests retrieved on 2026-12-07 UTC. Saved FASTA and GenBank files have trailing whitespace trimmed. Use `python3 verify.py evidence` here to check saved records, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [99ad1b3f6a](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/99ad1b3f6a2337878238d2ceb3bce9e66c53ef4a) | Replayed eleven public sources. Verified the 1,241-residue reference, Val502 and Val553 isoform coordinates, and the 8BBE human entity mapping. Checked the CED-01 fibroblast ciliation and cilium length results. |
