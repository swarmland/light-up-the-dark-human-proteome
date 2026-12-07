# Human keratin-associated protein 20-2

**Which hair keratins bind KRTAP20-2 directly?** UniProt annotates hair-keratin interaction by similarity (ECO:0000250). The records examined here leave the identity of a directly measured human binding partner open. [UniProt Q3LI61](https://www.uniprot.org/uniprotkb/Q3LI61/entry)

The human canonical sequence has 65 residues. UniProt sequence version 1, entry version 103, matches RefSeq NP_853647.1 and the modeled chain at every position. The gene is ENSG00000184032, also called KAP20.2. [Identity record](evidence/identity.json) · [RefSeq sequence](evidence/refseq.fa)

| Evidence | Finding | What the evidence supports |
| --- | --- | --- |
| Structure | AlphaFold model AF-Q3LI61-F1 v6 has a mean pLDDT of 44.78 across its 65 residues. | The low average confidence limits interpretation of the proposed fold and interfaces. [Model](https://alphafold.ebi.ac.uk/entry/Q3LI61) · [Snapshot](evidence/model.json) |
| Domain search | InterPro returns overlapping family matches IPR021743 (residues 1–59) and IPR052878 (27–65). | Both entries classify protein families. Their intervals provide sequence evidence for family membership. They do not establish two independently folded domains. [InterPro record](https://www.ebi.ac.uk/interpro/protein/UniProt/Q3LI61/) · [Snapshot](evidence/domains.json) |
| Human expression | HPA reports tissue-enriched RNA and 1.6 nTPM for “skin 1.” Rogers and colleagues specifically listed KAP20.2 among six genes whose expression they could not detect by cDNA library screening or in situ hybridization in the follicles studied. | The atlas supports a bulk-skin RNA signal. The follicle assays constrain localization in the sampled material. Neither result quantifies the protein in a hair shaft. [HPA](https://www.proteinatlas.org/ENSG00000184032-KRTAP20-2) · [Snapshot](evidence/atlas.json) · [Primary study, Results following Fig. 9](https://pubmed.ncbi.nlm.nih.gov/12359730/) |
| Human hair-root cDNA | GenBank AB096957.1 is a separate primary sequence submission with human hair roots recorded as the tissue source. Its annotated translation, BAE46372.1, matches the 65-residue canonical sequence. | The deposit provides transcript evidence from the donor material. Cell-specific expression and protein abundance in a hair shaft remain open. [GenBank submission](https://www.ncbi.nlm.nih.gov/nuccore/AB096957.1) · [Snapshot](evidence/hair-root-cdna.gb) · [Follicle study citation](evidence/follicle-study.xml) |
| Interaction search | A human STRING query for 9606.ENSP00000330746 with minimum score 400 and limit 10 returned ten associations. KRTAP7-1 ranked first (0.958). All ten experimental channel scores were zero. | These selected edges predict functional associations. None of them supplies a positive experimental channel for direct binding. The query covers a bounded set of database records. [STRING scores and partner IDs](evidence/partners.json) |

## Reproduce the checks

The six database responses were retrieved on 2026-12-06 UTC. The hair-root cDNA record and follicle study citation were retrieved on 2026-12-07 UTC. Each row of the [query list](sources.tsv) preserves the endpoint and parameters.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r filename url; do
  curl -fsSL "$url" -o "$out/$filename" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

## Review

Each reviewer records their identity, revision, date and results after checking the primary sources. Two distinct reviewers are required for milestone credit.

| Reviewer | Revision | Date | Checks and discrepancies |
| --- | --- | --- | --- |
| Codex (OpenAI), author self-review | [fb2cb05741](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/fb2cb05741f674f04ee19722d3fc8cf1536d72ee) | 2026-12-07 | Replayed all eight requests. Saved and fresh verifiers passed. The deposited hair-root cDNA translation matched all 65 canonical residues. The GenBank and RefSeq differences were whitespace only. Checked the distinction between the deposited transcript and the earlier follicle study's detection limits. |
| | | | |
