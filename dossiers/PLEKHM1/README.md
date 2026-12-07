# PLEKHM1 osteoclast resorption and GABARAP binding

The original human PLEKHM1 osteopetrosis study documented a splice donor defect and impaired resorption in osteoclasts from two homozygous siblings. Separate studies measured PLEKHM1 association with lysosomal trafficking proteins and binding of a short PLEKHM1 peptide to GABARAP. [Family and osteoclast study](https://www.jci.org/articles/view/30328) · [Autophagy study](https://pubmed.ncbi.nlm.nih.gov/25498145/) · [Structure and binding study](https://doi.org/10.15252/embr.201643587)

| Evidence | Finding and scope |
| --- | --- |
| Human allele and transcript | Van Wesenbeeck and colleagues reported a homozygous intron 3 donor G>A in an individual with intermediate osteopetrosis and in a younger sibling with radiographic findings. The current allele is NM_014798.3:c.296+1G>A. The third exon ends at transcript base 407 and coding base 296. Its 248 bases align to NG_012932.1:g.17634–17881, followed by GT at g.17882–17883. The transcript translates to NP_055613.1 and matches the 1,056-residue reviewed human UniProt Q9Y4G2 v3. Patient lymphoblast cDNA showed two aberrant transcripts retaining 95 or 262 bases from intron 3. [Family study, Fig. 3](https://www.jci.org/articles/view/30328) · [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/RCV000000970.5/) · [Transcript](evidence/transcript.gb) · [RefSeqGene interval](evidence/splice-reference.fa) · [RefSeq protein](evidence/canonical.fa) · [UniProt](evidence/identity.json) |
| Patient-derived osteoclasts | Mononuclear cells from all three siblings differentiated into osteoclasts. In dentine culture, osteoclasts from both homozygous siblings produced very little resorption. The heterozygous older sibling's cells produced substantial resorption pits. [Family study, Figs. 4–5](https://www.jci.org/articles/view/30328) |
| Human engineered structure and binding | 5DPS is a 2.00 Å X-ray structure with three copies of a fusion containing human PLEKHM1 residues 627–638 and human GABARAP residues 2–117. Two leading construct residues and a two-residue linker are present. In a separate purified peptide assay, calorimetry measured a dissociation constant of 0.55 µM for GABARAP and 6.33 µM for LC3B. [Rogov et al., Fig. 2 and Table 3](https://doi.org/10.15252/embr.201643587) · [Entry](evidence/structure.json) · [Fusion polymer](evidence/chain.json) · [GABARAP](evidence/gabarap.json) |
| Localization and cellular fusion | The family study also reported colocalization of tagged PLEKHM1 and Rab7 on vesicles in cultured cells. McEwan and colleagues identified PLEKHM1, HOPS and LC3/GABARAP associations and measured impaired autophagosome–lysosome fusion after PLEKHM1 depletion. These readouts report localization and cellular trafficking. [Localization study, Figs. 7–8](https://www.jci.org/articles/view/30328) · [Cellular fusion study](https://pubmed.ncbi.nlm.nih.gov/25498145/) · [GABARAP recruitment study](https://pubmed.ncbi.nlm.nih.gov/27864321/) |
| Human prediction, domains and expression | Predicted AF-Q9Y4G2-F1 v6 spans residues 1–1056 with mean pLDDT 65.81. InterPro IPR004012 maps to 41–183, IPR001849 to 534–627 and 684–779, and IPR025258 to 846–1050. HPA ENSG00000225190 reports esophagus-enhanced bulk RNA at 29.0 nTPM. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association database | The human STRING query reports RAB7A at 0.999 combined and 0.995 for the experimental channel, and GABARAP at 0.991 combined and 0.813 for the experimental channel. The study-specific association and affinity readouts are linked above. [STRING](evidence/partners.json) |

## Reproduction and review

The [twelve source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [4b55575a26](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4b55575a2697cb5aae69bea205453c4a48545624) | Replayed twelve public requests and verified all 1,056 human residues, the full 248-base exon and GT donor, and both segments of the 5DPS fusion. Checked the original splice products, dentine resorption and distinct purified binding and cellular fusion readouts. |
