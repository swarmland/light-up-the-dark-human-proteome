# TMEM138 Joubert alleles and observed ciliary localization

Human TMEM138 mutations cause Joubert syndrome. In renal cells, TMEM138 and the separately encoded TMEM216 show different endogenous localization and mark distinct but linked vesicle pools. [Lee et al.](https://doi.org/10.1126/science.1213506)

| Evidence | Finding and scope |
| --- | --- |
| Original human allele | The original Joubert study reported homozygous p.His96Arg, including family MTI-002. Archived NM_016464.4 and current NM_016464.5 both verify c.287A>G (CAT to CGT). Both encode NP_057548.1, identical across 162 residues to Q9NPI0 sequence version 1. The primary study also found that His96Arg reduced TMEM138 protein stability in a heterologous assay. [Lee et al.](https://doi.org/10.1126/science.1213506) · [ClinVar allele](https://www.ncbi.nlm.nih.gov/clinvar/variation/31188/) · [ClinGen case mapping](https://search.clinicalgenome.org/kb/gene-validity/CGGV%3Aassertion_c7ebf874-24b0-4566-bc51-8e4dad4b0fb9) · [Archived transcript](evidence/NM_016464.4.gb) · [Current transcript](evidence/NM_016464.5.gb) |
| Ciliary imaging and transport | In mouse IMCD3 cells, endogenous immunostaining detected TMEM138 at both the ciliary axoneme and base, whereas TMEM216 was predominantly at the basal body. Live imaging tracked distinct but physically associated vesicle pools. TRAPPC9 depletion separated the pools in that assay. The data report localization and coordinated vesicle movement. A direct TMEM138–TMEM216 binding interaction would require a separate assay. [Primary study, Figs. 3–4](https://doi.org/10.1126/science.1213506) |
| Human predicted sequence coverage and family | AF-Q9NPI0-F1 v6 covers 1–162 with mean pLDDT 86.56. InterPro maps TMEM138 family IPR024133 to residues 1–161. [UniProt](evidence/identity.json) · [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) |
| Human RNA and association scores | HPA ENSG00000149483 classifies TMEM138 as low tissue specificity by bulk RNA. Human STRING 9606.ENSP00000278826 gives TMEM216 a combined association score of 0.933 and an experimental-channel score of zero. [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [source manifest](sources.tsv) lists 9 requests retrieved on 2026-12-07 UTC. Saved FASTA and GenBank files have trailing whitespace trimmed. Use `python3 verify.py evidence` here to check saved records, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [109f3cf4cc](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/109f3cf4cc99c59970d0b65c3cea0e6d2bee5744) | Replayed nine public records. Verified both His96Arg codons and all 162 residues. Checked the original pedigree, reduced protein stability assay and distinct TMEM138 and TMEM216 localization and live transport observations. |
