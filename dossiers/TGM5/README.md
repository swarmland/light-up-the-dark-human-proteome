# TGM5 activity and acral peeling skin syndrome

Human TGM5 variants segregate with recessive acral peeling skin syndrome. The founding study compared two variants that occurred together, and subsequent patient studies measured epidermal differentiation separately. [Human pedigrees and assay](https://pmc.ncbi.nlm.nih.gov/articles/PMC1285176/) · [Patient skin and keratinocytes](https://pubmed.ncbi.nlm.nih.gov/22622422/)

| Evidence | Finding and scope |
| --- | --- |
| Human segregation | Six affected individuals from two unrelated families were homozygous for both Thr109Met and Gly113Cys on a shared haplotype. The study documented superficial cleavage near the boundary of the granular layer and stratum corneum. A later study reported additional alleles and used activity and splicing assays to assess selected variants. [Founding study, Figs. 1–2 and 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC1285176/) · [Additional alleles](https://pubmed.ncbi.nlm.nih.gov/25644735/) |
| Construct-specific enzyme activity | Normal human epidermal keratinocytes and HEK293 cells received full-length human TGM5 constructs. The assay measured radiolabeled putrescine incorporation into dimethylcasein. Gly113Cys alone and the double mutant abolished activity in this assay, while Thr109Met alone retained activity similar to the reference construct. Casein was the assay substrate. Which epidermal cross-links change in affected skin remains a separate question. [Founding study, Fig. 6](https://pmc.ncbi.nlm.nih.gov/articles/PMC1285176/) |
| Patient skin and keratinocytes | A follow-up study used quantitative PCR, immunoblotting and immunofluorescence to assess patient tissue and keratinocytes. It reported changes in epidermal differentiation markers, including upregulation of corneodesmosin, keratins 1 and 10, involucrin and loricrin. The changes describe abundance and localization in those preparations. Whether the corneodesmosin change reflects direct cross-linking by TGM5 remains unresolved by these measurements. [Patient study](https://pubmed.ncbi.nlm.nih.gov/22622422/) |
| Human sequence and model | All 720 residues of UniProt O43548 sequence version 4 match NP_963925.2 (NM_201631.4), including Thr109 and Gly113. The predicted canonical AlphaFold model AF-O43548-F1 v6 covers residues 1–720 with mean pLDDT 91.5. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domains and expression | InterPro maps the N-terminal domain (IPR001102) to 10–121 and the active-site signature (IPR013808) to 276–293. HPA ENSG00000104055 classifies bulk RNA as tissue enhanced in skin 1 (37.4 nTPM). The atlas value measures bulk RNA, while the patient study separately measures epidermal markers. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING gives corneodesmosin (CDSN) a combined score of 0.736, a text-mining score of 0.727 and an experimental score of zero. The edge is an association record. [STRING](evidence/partners.json) |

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
| Codex (OpenAI), author review | 2026-12-07 | [06c5eef369](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/06c5eef3698f47b2a9349dd0d55ec040f854afb4) | Replayed seven source requests, verified all 720 reference residues, and checked human segregation, the construct-specific activity assay and the scope of the patient tissue results. |
| | | | |
