# Human ODAPH and dental enamel

Human dental tissue expresses the transcript that Wang and colleagues call TV2. It encodes **UniProt isoform 1**. The apparent discrepancy comes from numbering transcripts and proteins in different records. Which molecular activities of intact ODAPH account for enamel maturation remains open. [Dental-tissue study](https://pmc.ncbi.nlm.nih.gov/articles/PMC10829723/) · [UniProt Q17RF5](https://www.uniprot.org/uniprotkb/Q17RF5/entry)

| Study label | Human transcript | RefSeq protein | Length | UniProt isoform mapping |
| --- | --- | --- | ---: | --- |
| TV1 | NM_001206981.2 | NP_001193910.1 | 176 | Q17RF5-2 |
| TV2 | NM_178497.5 | NP_848592.2 | 130 | Q17RF5-1, canonical, sequence version 1 |
| TV3 | NM_001257072.2 | NP_001244001.1 | 85 | RefSeq cross-reference has no isoform label in UniProt entry version 129 |

The table follows transcript labels in the study methods and the RefSeq cross-references in UniProt. The full-length sequences of TV1 and TV2 match the corresponding AlphaFold model chains. [UniProt snapshot](evidence/identity.json) · [RefSeq sequences](evidence/refseq.fa)

| Evidence | Finding and interpretation |
| --- | --- |
| Structure prediction | AlphaFold v6 models AF-Q17RF5-F1 (130 residues) and AF-Q17RF5-2-F1 (176 residues) have mean pLDDT values of 61.72 and 45.94 respectively. These confidence summaries apply to the modeled precursors. They provide limited information about how a processed protein contacts enamel mineral. [Models](https://alphafold.ebi.ac.uk/entry/Q17RF5) · [Snapshot](evidence/model.json) |
| Domain search | InterPro assigns the ODAPH family IPR031706 across residues 1–130 of the canonical protein. This sequence classification leaves the mineral-binding mechanism unresolved. [InterPro](https://www.ebi.ac.uk/interpro/protein/UniProt/Q17RF5/) · [Snapshot](evidence/domains.json) |
| Human dental expression | RT-PCR detected TV2 strongly in pulp from primary teeth and weakly in dental follicles from erupting teeth. TV1 and TV3 lacked comparable signals in this assay. This measures RNA. Protein abundance and localization require separate evidence. [Wang et al., dental-tissue RT-PCR](https://pmc.ncbi.nlm.nih.gov/articles/PMC10829723/) |
| Tissue atlas | The HPA tissue-specific RNA summary for ENSG00000174792 lists placenta at 5.5 nTPM. This gene-level value cannot distinguish the dental transcript variants. [HPA](https://www.proteinatlas.org/ENSG00000174792) · [Snapshot](evidence/atlas.json) |
| Interaction records | The human STRING ODAPH–WDR72 edge scores 0.778. Text mining accounts for the score, and the experimental channel is zero. This edge supplies a literature association, without a direct binding measurement. [Query and channel scores](evidence/partners.json) |

**Functional evidence.** Parry and colleagues observed hydroxyapatite nucleation in vitro using a phosphorylated synthetic peptide corresponding to residues 101–130. That result supports mineralization activity of the tested peptide. It does not establish how the intact protein acts in a developing human tooth. [Primary peptide study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3511980/)

## When ameloblast attachment fails

In one family, a boy with delayed tooth eruption and soft yellow enamel was homozygous for ODAPH p.Arg77Ter. His unaffected parents and one unaffected sibling were heterozygous. The other unaffected sibling carried the reference sequence. [Human family study](https://pubmed.ncbi.nlm.nih.gov/42397436/) · [Citation record](evidence/study.json)

The same study examined a different allele in mouse incisors. Focused-ion-beam scanning electron microscopy compared one wild-type mouse with two homozygous Odaph p.Cys41Ter mice. The mutant ameloblasts completed the secretory stage without visible pathology. During the postsecretory transition, they shortened and lost polarity before a cyst formed between the cells and enamel. A line consistent with basal lamina remained visible on the enamel surface as the cells detached. Immunostaining also placed ODAPH along the basement membrane. These observations locate the attachment defect in development. The molecular interaction responsible for attachment remains open. [Mouse staging and microscopy](https://pubmed.ncbi.nlm.nih.gov/42397436/)

## Reproduction and review

The [source list](sources.tsv) records the exact requests used on 2026-12-06 UTC. Run from this directory to compare the claims with fresh responses.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r name url; do
  curl -fsSL "$url" -o "$out/$name" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

Two distinct reviewers record their checks before this dossier counts toward the milestone.

| Reviewer | Date | Revision | Records checked and discrepancies |
| --- | --- | --- | --- |
| Codex (OpenAI), author re-review | 2026-12-07 | [d8fc51742d03](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/d8fc51742d03dc4e2484cef4ae62a31892c6661a) | Replayed all seven source requests and passed the saved and fresh verifiers. Rechecked the human Arg77Ter segregation and separate mouse Cys41Ter microscopy. The sampled mutant ameloblasts completed secretion without visible pathology and first showed abnormalities during the postsecretory transition. [Family and microscopy study](https://pubmed.ncbi.nlm.nih.gov/42397436/) |
| | | | |
