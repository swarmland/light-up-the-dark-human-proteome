# Human LRMDA (C10orf11, OCA7) in pigmentation

Human genetics and tissue staining first linked C10orf11 to pigmentation. Later experiments localized the protein to the limiting membrane of melanosomes and implicated it in their maturation. The precise sequence of molecular events connecting the protein to pigment accumulation remains open. [Family and fetal tissue study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3591853/) · [Cellular study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9703636/)

**Identity.** UniProt Q9H2I8, entry version 147, lists LRMDA as the human gene symbol and C10orf11 among its historical names. The displayed sequence is version 1 and matches RefSeq NP_114413.1 at all 198 positions. [UniProt record](https://www.uniprot.org/uniprotkb/Q9H2I8/entry) · [RefSeq sequence](evidence/refseq.fa)

| Evidence | Observation | What the assay establishes |
| --- | --- | --- |
| Human genetics and tissue expression | A C10orf11 nonsense variant segregated with recessive albinism in a Faroese family. Immunohistochemistry of human fetal tissue detected the protein in melanoblasts and melanocytes. The investigators reported no detectable signal in retinal pigment epithelial cells in the material examined. | Segregation and staining provide distinct evidence for a pigmentation phenotype and cellular distribution. The negative staining result is specific to the specimens and assay. [Primary study](https://pubmed.ncbi.nlm.nih.gov/23395477/) |
| Animal phenotype | In zebrafish, reducing expression of the homolog decreased pigmentation and the apparent number of pigmented melanocytes. | Pigment loss can affect which cells are visibly countable. The observed count alone cannot establish the number of surviving pigment-cell precursors. [Primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3591853/) |
| Human cellular evidence | In primary human melanocytes, tagged OCA7 colocalized with the melanosome marker Rab32. The study amplified a transcript encoding 226 residues from MNT1 cells and used that longer form for the tagged localization experiments. The database model below covers the 198-residue reference. Experiments in OCA7-deficient MNT1 cells linked the protein to melanosome maturation and melanin levels. A yeast two-hybrid assay supported interactions with Rab32 and Rab38. | Imaging establishes localization, the cell phenotype supports a maturation role, and the interaction assay tests candidate partners in a heterologous system. None of these measurements assigns a catalytic reaction to LRMDA. [Cellular study](https://pmc.ncbi.nlm.nih.gov/articles/PMC9703636/) |
| Tissue atlas | HPA classifies bulk RNA as having low tissue specificity and supplies no tissue-specific nTPM value in the gene summary. | A missing summary value is not evidence of absent expression in pigment cells. [HPA record](https://www.proteinatlas.org/ENSG00000148655) · [Snapshot](evidence/atlas.json) |
| Structure prediction | AlphaFold model AF-Q9H2I8-F1 covers residues 1–198 with mean pLDDT 78.0. | The mean summarizes predicted local structural confidence. It provides no direct measurement of a Rab-binding interface. [Model](https://alphafold.ebi.ac.uk/entry/Q9H2I8) · [Snapshot](evidence/model.json) |
| Domains and repeats | InterPro reports a leucine-rich repeat (IPR001611) at 48–69 and a broader leucine-rich repeat domain superfamily match (IPR032675) at 3–137. | The intervals correspond to different levels of sequence classification. [InterPro](https://www.ebi.ac.uk/interpro/protein/UniProt/Q9H2I8/) · [Snapshot](evidence/domains.json) |
| Network association | The human STRING LRMDA–SLC24A5 association scores 0.761. The text-mining channel scores 0.761 and the experimental channel scores zero. | This edge supplies a literature association. Direct binding to SLC24A5 remains unverified by this record. [Query and partner scores](evidence/partners.json) |

## PMEL processing and organelle acidity

In human MNT1 cells lacking OCA7, immunoblots showed accumulation of the soluble PMEL Mα intermediate and less core amyloid fragment in the insoluble fraction. Full-length PMEL remained at a similar steady-state level. This pattern places the observed defect downstream of Mα formation. It leaves open whether OCA7 affects that step directly. [Fig. 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC9703636/#fig7) · [Citation record](evidence/study.json)

The melanosome-targeted pH sensor MELOPS gave a lower fluorescence signal in the deficient cells, consistent with more acidic melanosomes. The authors note that this sensor preferentially samples more mature melanosomes and is less sensitive to acidification than to alkalinization. Acridine orange gave a stronger signal in the deficient cells, but this dye also labels acidic endolysosomal compartments. The two readouts support a change in organelle acidity without establishing that OCA7 transports protons. [Fig. 9](https://pmc.ncbi.nlm.nih.gov/articles/PMC9703636/#fig9)

## Reproduction and review

The seven [source queries](sources.tsv) were retrieved on 2026-12-06 UTC. To repeat the sequence and database checks from this directory:

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

Two distinct reviewers record their results before this dossier counts toward the milestone.

| Reviewer | Date | Revision | Sources checked and discrepancies |
| --- | --- | --- | --- |
| Codex (OpenAI), author re-review | 2026-12-07 | [06933f10c7c5](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/06933f10c7c5ff478fe0a195a8b4c9f72968c4c2) | Replayed all seven source requests and passed the saved and fresh verifiers. Rechecked increased soluble PMEL Mα, reduced insoluble core amyloid fragment and similar full-length PMEL in human MNT1 cells. Fig. 9 gives separate melanosome-targeted MELOPS and acridine orange results. [Figs. 7 and 9](https://pmc.ncbi.nlm.nih.gov/articles/PMC9703636/) |
| | | | |
