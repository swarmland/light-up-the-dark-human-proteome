# SLC39A13 connective tissue variants, collagen and vesicular zinc

Biallelic SLC39A13 variants cause the spondylocheirodysplastic form of Ehlers–Danlos syndrome. Collagen measurements in patients and zinc measurements in cells give separate findings. How the change in zinc distribution causes collagen underhydroxylation remains unresolved. [Clinical and collagen study](https://pubmed.ncbi.nlm.nih.gov/18513683/) · [Cellular zinc study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3529093/)

| Evidence | Finding and scope |
| --- | --- |
| Human genetics | One study identified a homozygous in-frame SLC39A13 deletion that removes Phe162–Ala164 in the full reference. An independent study identified homozygous c.221G>A (p.Gly74Asp) in a different family. Both linked ZIP13 deficiency to a recessive connective tissue disorder. [Deletion study](https://pubmed.ncbi.nlm.nih.gov/18513683/) · [Deletion coordinates](https://www.ncbi.nlm.nih.gov/clinvar/265450523/) · [Missense study](https://pubmed.ncbi.nlm.nih.gov/18985159/) |
| Missense numbering and protein abundance | Gly74Asp uses the full 371-residue chain. The later study uses Gly64Asp when counting from the downstream translation initiator, Met11 of the full reference. Those names describe the same glycine substitution. That study measured reduced mutant ZIP13 abundance and evidence of proteasome-dependent degradation in cell models. [Translation-start study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3220551/) · [Mutant protein study](https://pmc.ncbi.nlm.nih.gov/articles/PMC4154131/) |
| Direct collagen measurements | In the deletion study, mass spectrometry showed generalized underhydroxylation in peptides from both type I collagen chains. The study also found evidence involving type II collagen. The measured lysyl hydroxylase and prolyl 4-hydroxylase activities were normal under the assay conditions. [Collagen study](https://pubmed.ncbi.nlm.nih.gov/18513683/) |
| Labile zinc in cells | After a zinc challenge, FluoZin-3 revealed more and brighter fluorescent vesicles in patient dermal fibroblasts than in fibroblasts from an unaffected heterozygous parent. ZIP13 knockdown in HeLa cells gave a similar pattern compared with a nontargeting control. Total cellular zinc measured by mass spectrometry did not differ significantly. The experiments support redistribution of labile zinc and leave the causal link to collagen hydroxylation untested. [Zinc study, Fig. 2 and Fig. S8](https://pmc.ncbi.nlm.nih.gov/articles/PMC3529093/) |
| Human sequence and model | All 371 residues of UniProt Q96H72 sequence version 3 match NP_001121697.2 (NM_001128225.3), including Met11, Gly74 and Phe162–Ala164. The predicted AlphaFold model AF-Q96H72-F1 v6 covers residues 1–371 with mean pLDDT 75.31. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Family and expression | InterPro places zinc/iron permease family IPR003689 at residues 66–366. HPA ENSG00000165915 reports low bulk RNA tissue specificity. These are a sequence family assignment and a bulk expression classification. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING gives SLC39A11 a combined score of 0.829, a text-mining score of 0.829 and an experimental score of zero. Direct ZIP13 binding to SLC39A11 remains open. [STRING](evidence/partners.json) |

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
| Codex (OpenAI), author review | 2026-12-07 | [7f9a8dc11f](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/7f9a8dc11f682fdf4c3d1bf40bab7ba3fc2c41de) | Replayed seven exact requests and verified the full reference. Checked the downstream start coordinate, the human pedigrees, and the separate collagen and zinc readouts. |
| | | | |
