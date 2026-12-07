# PLS1 hearing pedigrees and stereocilia filament packing

Heterozygous PLS1 alleles segregate with dominant nonsyndromic hearing loss in several families. Imaging of mouse vestibular stereocilia shows that removing plastin-1 changes the spacing and order of actin filaments. The packing changes caused by individual human variants remain open. [Human pedigrees](https://pubmed.ncbi.nlm.nih.gov/31397523/) · [Mouse stereocilia](https://pmc.ncbi.nlm.nih.gov/articles/PMC5119939/)

| Evidence | Finding and scope |
| --- | --- |
| Human dominant pedigrees | A study of Hungarian Roma families reported heterozygous Leu363Phe in a family with dominant hearing impairment. A separate study reported Phe128Ser, Leu238Arg and Glu269Lys in three unrelated families with dominant nonsyndromic hearing loss. [Leu363Phe pedigree](https://pmc.ncbi.nlm.nih.gov/articles/PMC6777543/) · [Three-family study](https://pubmed.ncbi.nlm.nih.gov/31397523/) |
| Glu269Lys segregation and mechanism | A separate Turkish family carried the same Glu269Lys allele. The study proposed a less stable interaction between plastin-1 and beta-actin (ACTB) from comparative structure models. The segregation data support the allele association. The change in binding remains a model prediction. [Turkish pedigree and modeling](https://onlinelibrary.wiley.com/doi/10.1111/cge.13626) |
| Mouse vestibular filament packing | In transverse transmission electron micrographs of mouse utricular hair-cell stereocilia, Fourier analysis showed regular hexagonal actin packing in Pls1 knockout samples. Wild-type samples showed ring-like patterns consistent with disordered packing. The knockout filaments were more closely spaced than those in wild type. The comparison tests loss of plastin-1 in mouse vestibular tissue. [Mouse study, Fig. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC5119939/pdf/#page=8) |
| Human sequence and model | All 629 residues of UniProt Q14651 sequence version 2 match NP_001138791.1 (NM_001145319.2), including Phe128, Leu238, Glu269 and Leu363. The AlphaFold prediction AF-Q14651-F1 v6 covers residues 1–629 with mean pLDDT 87.31. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domain and expression | InterPro maps an EF-hand domain pair (IPR011992) to 4–95 and four calponin homology domains (IPR001715) to 122–238, 266–376, 395–504 and 516–625. HPA ENSG00000120756 labels bulk RNA as intestine-enriched (296.8 nTPM). This atlas measurement does not resolve inner-ear protein localization. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | The human STRING FSCN2 edge has combined score 0.885, text-mining score 0.453 and zero experimental score. This record gives an association score. Direct binding remains open. [STRING](evidence/partners.json) |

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
| Codex (OpenAI), author review | 2026-12-07 | [3aae765464](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/3aae765464ea29c821a50d04533aec3203276915) | Replayed seven source requests, checked all 629 residues, and verified the pedigrees, Glu269Lys modeling and mouse utricle measurements against the primary studies. |
| | | | |
