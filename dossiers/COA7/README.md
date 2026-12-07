# COA7 patient respiratory-chain deficiency and the human crystal

Human COA7 deficiency was first reported in a patient with mitochondrial leukoencephalopathy and isolated cytochrome c oxidase deficiency. Later work resolved the structure and assayed heme binding and disulfide reduction in vitro. [Patient study](https://doi.org/10.1136/jmedgenet-2016-104194) · [Structural and biochemical study](https://doi.org/10.1073/pnas.2110357119)

| Evidence | Finding and scope |
| --- | --- |
| Human segregation and reference | Martinez Lyons et al. identified paternal c.410A>G (p.Tyr137Cys) and maternal c.287+1G>T in the proband. At codon 137, c.410A>G changes TAC to TGC on the archived NM_023077.2 and current NM_023077.3 records. Both encode NP_075565.2, which matches the 231-residue human UniProt Q96BR5 sequence version 2. [Patient study](https://pubmed.ncbi.nlm.nih.gov/27683825/) · [Archived transcript](evidence/NM_023077.2.gb) · [Current transcript](evidence/NM_023077.3.gb) · [RefSeq](evidence/canonical.fa) · [UniProt](evidence/identity.json) |
| Complex IV activity and rescue | The patient had isolated cytochrome c oxidase deficiency in skeletal muscle and cultured skin fibroblasts. Wild-type COA7 restored oxidase amount and activity in complemented patient fibroblasts. A separate study found that COA7-deficient cultured cells failed to progress through early complex IV assembly. [Patient study, Fig. 2](https://doi.org/10.1136/jmedgenet-2016-104194) · [Assembly study](https://doi.org/10.1073/pnas.2110357119) |
| Experimental human structure | PDB 7MQZ is a 2.39 Å human COA7 X-ray structure. Chain A entity residues 6–236 match all 231 human reference residues, with a five-residue construct extension at the N terminus. The deposited entry reports coordinates for 209 polymer residues. [RCSB](evidence/structure.json) · [SIFTS and chain record](evidence/chain.json) |
| In vitro heme and redox readouts | Formosa et al. measured heme binding to purified COA7. Spectroscopy recorded oxidation of Fe(II)-heme-COA7 when incubated with oxidized SCO1 or SCO2 and the study supported disulfide reduction in vitro. The redox state of individual partners in patient tissue would require its own direct measurement. [Formosa et al.](https://doi.org/10.1073/pnas.2110357119) |
| Prediction and protein family | Predicted AF-Q96BR5-F1 v6 covers 1–231 with mean pLDDT 95.31. The five InterPro IPR006597 Sel1-like repeats span 34–66, 68–104, 108–146, 147–183 and 184–219. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) |
| RNA and interaction database | HPA ENSG00000162377 classifies COA7 as having low tissue specificity in bulk RNA. Human STRING 9606.ENSP00000360593 gives SCO1 a combined association score of 0.730 and experimental-channel score of 0.371. [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [eleven source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Saved GenBank and FASTA records have trailing whitespace trimmed. Run `python3 verify.py evidence` here to check saved responses, or run these commands to check fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [10c6fcdc8d](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/10c6fcdc8dce132c4a28427f43beae5ab53260ea) | Replayed eleven sources, confirmed all 231 human residues and both Tyr137Cys codons, and mapped the 7MQZ construct. Reviewed cellular respiratory and assembly measurements separately from purified heme and disulfide assays. |
