# CLMP in congenital short bowel and model intestinal motility

Human biallelic CLMP variants are associated with congenital short-bowel syndrome. Zebrafish knockdown produced intestinal shortening, while the mouse knockout exposed a defect in coordinated intestinal movement with comparable newborn bowel length. The models identify different measurable consequences of reduced CLMP. [Original human and zebrafish study](https://pubmed.ncbi.nlm.nih.gov/22155368/) · [Mouse knockout study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5894946/)

| Evidence | Finding and scope |
| --- | --- |
| Human genetics | The original case series identified homozygous or compound heterozygous CLMP variants in patients with congenital short bowel, including homozygous Val124Asp in one patient. The follow-up study independently screened new congenital short-bowel cases and identified additional CLMP variants. [Discovery study](https://pubmed.ncbi.nlm.nih.gov/22155368/) · [Val124Asp case record](https://www.ncbi.nlm.nih.gov/clinvar/variation/50386/) · [Follow-up screening](https://pubmed.ncbi.nlm.nih.gov/27352967/) |
| Zebrafish development | The discovery study reported a shortened intestine and loss of detectable midintestinal goblet cells following embryonic zebrafish clmp knockdown. A later zebrafish study reported reduced intestinal length and gastrointestinal movement after embryonic clmp knockdown. These assays concern the fish developmental model. [Discovery study](https://pubmed.ncbi.nlm.nih.gov/22155368/) · [Later knockdown study](https://pubmed.ncbi.nlm.nih.gov/39763071/) |
| Mouse anatomy and movement | Small and large intestines dissected at postnatal day 0.5 had comparable absolute lengths in knockout and wild-type littermates. Mature knockout mice showed abnormal intestinal positioning. In organ-bath recordings at postnatal days 40–44, isolated knockout duodenum and jejunum had substantially reduced movement amplitude. [Mouse study, Fig. 1 and Methods](https://pmc.ncbi.nlm.nih.gov/articles/PMC5894946/) |
| Mouse smooth muscle | Calcium imaging in intestinal smooth muscle showed less coordinated transients after CLMP loss. Immunoblotting detected reduced connexin 43 and connexin 45 in intestinal smooth muscle, and staining showed fewer connexin 43 puncta in the duodenal circular layer. These are measurements of signal coordination and protein abundance or localization. Direct CLMP–connexin binding remains open. [Mouse study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5894946/) |
| Human sequence and model | All 373 residues of UniProt Q9H6B4 sequence version 1 match NP_079045.1 (NM_024769.5), including Val124. The predicted AlphaFold model AF-Q9H6B4-F1 v6 covers residues 1–373 with mean pLDDT 76.75. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domains and expression | InterPro maps two immunoglobulin-like domains (IPR007110) to 29–116 and 135–224 and places the CLMP family match (IPR042454) at 1–373. HPA ENSG00000166250 reports low bulk RNA tissue specificity. The atlas does not resolve embryonic intestinal cell types. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING gives occludin (OCLN) a combined score of 0.611, a text-mining score of 0.596 and an experimental score of zero. This record reports an association. Direct binding remains open. [STRING](evidence/partners.json) |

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
| Codex (OpenAI), author review | 2026-12-07 | [0f4084099c](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/0f4084099c535351350372b9ecd47f83e75ffb1c) | Replayed seven source requests and compared the 373 reference residues. Checked the human genetics and separated the fish length phenotype from mouse length, motility and connexin measurements. |
| | | | |
