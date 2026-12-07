# VMA12 glycosylation disorder and the yeast V-ATPase assembly intermediate

Human VMA12, formerly TMEM199, is associated with a recessive glycosylation disorder. Patient fibroblasts provide a functional glycosylation readout. Experimental structural evidence for its ortholog comes from a yeast V-ATPase assembly intermediate. [Human clinical and cell study](https://pubmed.ncbi.nlm.nih.gov/26833330/) · [Yeast assembly study](https://pubmed.ncbi.nlm.nih.gov/36724250/)

| Evidence | Finding and scope |
| --- | --- |
| Human variants and reference | Jansen and colleagues reported two siblings homozygous for c.20C>A (Ala7Glu), one compound heterozygote with c.40G>C (Ala14Pro) and c.376-1G>A, and a fourth participant homozygous for c.92G>C (Arg31Pro). Archived NM_152464.2 translates to the 208-residue NP_689677.1 sequence, identical to UniProt Q8N511 version 1 and linked to current NM_152464.3. [Original study, Fig. 2 and Table 1](https://pure.rug.nl/ws/portalfiles/portal/67723696/1_s2.0_S0002929715005066_main.pdf) · [Archived transcript](evidence/historical.gb) · [RefSeq protein](evidence/canonical.fa) · [UniProt](evidence/identity.json) |
| Patient glycosylation and localization | The original study reported abnormal transferrin glycosylation and reduced Golgi fluorescence from metabolically labeled sialic acids in patient fibroblasts. Wild-type TMEM199 restored the fluorescence readout in fibroblasts from F1-II2 compared with empty vector. In a separate preparation, overexpressed V5-tagged human TMEM199 overlapped with ER-to-Golgi intermediate compartment and COPI markers in HeLa cells. [Original study, Figs. 3–4](https://pure.rug.nl/ws/portalfiles/portal/67723696/1_s2.0_S0002929715005066_main.pdf) |
| Human cell HIF1α | The Miles study observed stabilization of HIF1α in aerobic conditions after disrupting human TMEM199. Adding iron citrate reduced HIF1α accumulation in the mixed knockout cell population in the reported immunoblot. This experiment measures iron-sensitive HIF1α turnover in cells. [Human cell study, Figs. 2 and 9](https://elifesciences.org/articles/22693/figures) |
| Yeast assembly structure | The 2.60 Å 8EAS map and model (EMD-27984) show a Saccharomyces cerevisiae Vₒ assembly intermediate bound to Vma12p and Vma22p. Deposited chain B is 147 positions long, with yeast P32341 residues 1–108 followed by 39 positions with unassigned identity. The yeast study used a tagged preparation and describes contacts with the assembly complex. [Yeast study, Fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC9963935/) · [Entry](evidence/structure.json) · [Chain](evidence/chain.json) · [Yeast UniProt](evidence/yeast.json) |
| Human prediction, family and expression | Predicted AF-Q8N511-F1 v6 spans residues 1–208 with mean pLDDT 80.38. InterPro assigns the Vma12 assembly factor family IPR021013 to 1–207. HPA ENSG00000244045 lists TMEM199 and the VMA12 synonym and reports low bulk RNA tissue specificity. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | In human STRING, the CCDC115 edge has combined score 0.999, experimental-channel score 0.995 and text-mining score 0.772. The HIF1α study reports a human association between these proteins in cell-based experiments. [STRING](evidence/partners.json) · [Human cell study, Fig. 2](https://elifesciences.org/articles/22693/figures) |

## Reproduction and review

The [eleven source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved records, or use these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [5534dd0ffc](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/5534dd0ffc38c4e430fb545ce0fdacaff1e19d0a) | Replayed eleven requests and checked the archived human translation, three clinical residue sites and yeast 8EAS chain B with its unassigned positions. Checked the patient fibroblast rescue, HeLa localization and human HIF1α readout against their primary studies. |
| | | | |
