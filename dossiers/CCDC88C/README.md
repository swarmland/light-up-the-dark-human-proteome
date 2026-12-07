# CCDC88C hydrocephalus and the DAPLE Dishevelled-binding tail

Recessive CCDC88C variants cause congenital hydrocephalus. A reported last-exon frameshift removes the native C-terminal motif that mediates binding to the Dishevelled PDZ domain in biochemical assays. [Drielsma et al.](https://doi.org/10.1136/jmedgenet-2012-101190) · [Direct binding study](https://doi.org/10.1016/j.isci.2020.100859)

| Evidence | Finding and scope |
| --- | --- |
| Human family and exact consequence | Drielsma et al. reported a homozygous last-exon deletion in a consanguineous family with fetal hydrocephalus. Archived NM_001080414.2 and current NM_001080414.4 both verify c.5841_5842del (p.Glu1949GlyfsTer26), including the two deleted bases and stop at the 26th altered codon. Both encode NP_001073883.2, identical to reviewed Q9P219 sequence version 3 over 2,028 residues. The variant is predicted to replace the native sequence from residue 1949 onward and remove the Gly2026–Cys2027–Val2028 tail. [Drielsma et al.](https://pubmed.ncbi.nlm.nih.gov/23042809/) · [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/variation/39862/) · [Archived transcript](evidence/NM_001080414.2.gb) · [Current transcript](evidence/NM_001080414.4.gb) · [UniProt](evidence/identity.json) |
| Independent tail-binding assay | In vitro pull-down assays tested purified Dishevelled PDZ domain against recombinant DAPLE C terminus, comparing wild-type DAPLE with a construct lacking its PDZ-binding motif. Binding depended on the C-terminal motif. These assays used defined constructs. The effect of the patient allele on native protein abundance or binding in affected tissue requires separate measurement. [Tyrosine-based signals study, Fig. 5B–D](https://doi.org/10.1016/j.isci.2020.100859) · [Aznar et al.](https://doi.org/10.7554/eLife.07091) |
| Human prediction and annotated regions | AF-Q9P219-F1 v6 predicts residues 1–2028 with mean pLDDT 64.44. InterPro maps the calponin homology domain IPR001715 to residues 11–131 and HOOK N-terminal entry IPR043936 to 17–161. The sequence and binding experiment provide the tail evidence. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) |
| Tissue RNA and human association evidence | HPA ENSG00000015133 reports low tissue specificity in bulk RNA. Human STRING 9606.ENSP00000374507 lists DVL1 with combined score 0.923 and experimental-channel score 0.488. [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [nine requests](sources.tsv) were retrieved on 2026-12-07 UTC. Saved FASTA and GenBank responses have trailing whitespace trimmed. Run `python3 verify.py evidence` to verify archived records or run the commands below for a fresh replay.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [5e928f98df](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/5e928f98df7da8e506375edd5a0a5287b5f3ec9a) | Replayed nine sources, matched all 2,028 residues and verified the 26th altered codon is a stop on both reference versions. Checked the human family finding against the independent tail-deletion pulldown experiments. |
