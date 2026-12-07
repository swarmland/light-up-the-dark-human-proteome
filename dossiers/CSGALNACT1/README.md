# CSGALNACT1 activity, skeletal dysplasia and mouse cartilage

Human biallelic cases link CSGALNACT1 deficiency to mild skeletal dysplasia. The measured transferase activity and mouse cartilage findings provide separate lines of evidence about chondroitin sulfate synthesis. How the mouse growth plate changes translate to human cartilage remains open. [Human cases and assays](https://pmc.ncbi.nlm.nih.gov/articles/PMC7027858/) · [Mouse cartilage study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037693/)

| Evidence | Finding and scope |
| --- | --- |
| First human case | An infant with disproportionate short stature, joint laxity and radiographic skeletal dysplasia carried a large intragenic deletion and Pro384Arg on different alleles. The recombinant Arg384 protein had reduced GalNAc-transferase activity. The study reported no detectable difference in its fibroblast proteoglycan synthesis comparison or its urinary glycosaminoglycan comparison. [Original case and activity study](https://pubmed.ncbi.nlm.nih.gov/27599773/) |
| Independent human cases | A separate report described a juvenile patient with mild skeletal dysplasia and joint laxity who was homozygous for a frameshift. A later study reported two additional patients and found that Asp432Tyr and Asn264Ser reduced transferase activity in lysates of HEK293T cells expressing soluble tagged constructs, using chondroitin or a glucuronic acid derivative as acceptors. The same study detected fewer chondroitin/dermatan sulfate chain stubs in fibroblasts from two patients, including the original Pro384Arg case. That assay measures a different endpoint from the original bulk comparison. [Frameshift case](https://pubmed.ncbi.nlm.nih.gov/31325655/) · [Additional cases and assays, Fig. 3 and Fig. S3](https://pmc.ncbi.nlm.nih.gov/articles/PMC7027858/) |
| Mouse growth plate and chondroitin sulfate | Compared with wild-type littermates, knockout mice had shorter, disorganized columns of chondrocytes in tibial growth plates at two weeks and less extracellular matrix in the proliferative zone of embryonic day 18.5 humerus cartilage. Cartilage from newborn knockout mice contained about half the normal amount of chondroitin sulfate and had similar chain lengths. [Mouse study, Figs. 3–5](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037693/) |
| Mouse aggrecan | Immunostaining in embryonic day 18.5 humerus cartilage showed reduced aggrecan and link protein 1 signals. In tibial cartilage, the immunoblot showed a shift toward a processed aggrecan core-protein band, while Acan and Hapln1 transcript levels were similar across genotypes. The blot measures the relative abundance of steady-state products. [Mouse study, Figs. 6–7](https://pmc.ncbi.nlm.nih.gov/articles/PMC3037693/) |
| Human sequence and model | UniProt Q8TDX6 sequence version 2 matches all 532 residues of NP_060841.5 (NM_018371.5), including Asn264, Pro384 and Asp432. The predicted AlphaFold model AF-Q8TDX6-F1 v6 covers residues 1–532 and has mean pLDDT 87.25. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domain and expression | InterPro places the chondroitin N-acetylgalactosaminyltransferase match IPR008428 at 254–507 and the broader sugar-transferase match IPR029044 at 250–531. HPA ENSG00000147408 reports thyroid-enhanced bulk RNA with 70.7 nTPM in thyroid gland. The atlas value measures sampled adult tissue RNA. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING gives B3GAT3 a combined score of 0.967, a database score of 0.900 and an experimental score of zero. The edge supports investigating a pathway association. Direct physical binding remains open. [STRING](evidence/partners.json) |

## Reproduction and review

The [seven source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses. Repeat on freshly retrieved records with the commands below.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [cc45299cbf](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/cc45299cbf60ede60147d5e43f05394ce4100835) | Replayed seven source requests, checked all 532 residues, and verified the activity, tissue and developmental claims against the four primary papers. |
| | | | |
