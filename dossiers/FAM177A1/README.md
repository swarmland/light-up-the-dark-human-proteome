# FAM177A1 deficiency and Golgi organization

Human biallelic FAM177A1 loss-of-function variants cause a neurodevelopmental disorder. Tagged protein imaging places FAM177A1 at the Golgi in several experimental preparations. In human HeLa cells, loss of FAM177A1 delays Golgi reassembly after brefeldin A washout. [Human and zebrafish study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11451386/) · [Golgi study](https://pmc.ncbi.nlm.nih.gov/articles/PMC11451052/)

| Evidence | Finding and scope |
| --- | --- |
| Human genetics and patient cells | Kohler and colleagues reported five individuals from three unrelated families with biallelic predicted loss-of-function variants. In family A, long-read sequencing resolved the two deletions, and RNA sequencing showed exon 3 spliced into downstream PPP2R3C. A western blot of fibroblast-derived induced pluripotent stem cells from the two siblings showed loss of detectable FAM177A1 compared with a healthy donor. [Clinical study, Table 1 and Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11451386/) |
| Human protein sequence and clinical numbering | The 213-residue UniProt Q8N128 sequence version 1 matches NP_001275951.1 (NM_001289022.3). The clinical study numbers variants against NP_775878.2 (NM_173607.5), whose deposited sequence has 236 residues and a 23-residue N-terminal extension. The clinical Ile70, Glu90 and Trp123 correspond to Ile47, Glu67 and Trp100 on Q8N128. [UniProt](evidence/identity.json) · [213-residue RefSeq](evidence/canonical.fa) · [236-residue clinical RefSeq](evidence/clinical.fa) · [Clinical study, Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC11451386/) |
| Localization | Human FAM177A1–GFP overlapped with the trans-Golgi marker GalT in African green monkey COS7 cells. Tagged human FAM177A1 and tagged zebrafish Fam177a1a each overlapped with GM130 in zebrafish embryos imaged at 12 hours post-fertilization. In human HeLa cells, tagged FAM177A1 was imaged relative to GM130 and TGN46. These are localization measurements of expressed tagged protein. [Clinical study, Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC11451386/) · [Golgi study, Fig. 2 and Fig. S2](https://pmc.ncbi.nlm.nih.gov/articles/PMC11451052/) |
| Golgi recovery and VPS13B | At five hours after brefeldin A washout, roughly half of HeLa cells lacking either FAM177A1 or VPS13B had reassembled the Golgi, compared with fewer than 30% lacking both. Super-resolution imaging detected nearby pools of the tagged proteins. Together the experiments support a functional association. Direct binding and a specific biochemical activity for FAM177A1 remain unresolved. Zebrafish lacking both Fam177a1 paralogs showed comparable gross GM130 morphology to wild type in the embryonic preparation examined. [Golgi study, Figs. 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC11451052/) · [Clinical study, Fig. 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC11451386/) |
| Models, family and expression | Predicted AlphaFold models AF-Q8N128-F1 v6 and AF-Q8N128-2-F1 v6 cover their respective full 213- and 236-residue chains, with mean pLDDT 63.44 and 61.56. InterPro maps the FAM177 family IPR028260 to canonical residues 12–203. HPA ENSG00000151327 reports low bulk RNA tissue specificity. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Database association | Human STRING assigns the VPS13B edge a combined score of 0.711, an experimental-channel score of 0.636 and a text-mining score of 0.220. [STRING](evidence/partners.json) |

## Reproduction and review

The [eight source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses, or follow these commands to check freshly retrieved records.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [aa170b0d17](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/aa170b0d1784d6a9ff2ed5ebe5f61cbc8567f6cf) | Replayed all eight requests, aligned both human RefSeq chains and matched each to its AlphaFold entry. Checked the patient blot, the tagged localization preparations and the single- and double-knockout recovery comparisons against the primary papers. |
| | | | |
