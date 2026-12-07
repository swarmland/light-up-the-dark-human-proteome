# Nyctalopin membrane anchoring and retinal localization

The human NYX precursor (Q9GZU5, entry 189, sequence version 2) matches all 476 residues of RefSeq NP_072089.2. Experiments with expressed human and mouse proteins found different mechanisms of membrane attachment. The accompanying evidence for TRPM1 localization comes from mouse retina. [UniProt](evidence/identity.json) · [RefSeq](evidence/refseq.fa) · [Anchor study](https://pubmed.ncbi.nlm.nih.gov/15905181/) · [Retinal study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3139999/)

| Evidence | Finding |
| --- | --- |
| Human and mouse constructs | In COS-7 cells expressing each species’ nyctalopin, phosphatidylinositol-specific phospholipase D released human nyctalopin from the cell surface, supporting a glycosylphosphatidylinositol (GPI) anchor. Mouse nyctalopin reached the cell surface and remained attached after the same treatment. Biochemical topology assays of the murine protein supported a single transmembrane segment. [Figure 5, comparative study](https://pubmed.ncbi.nlm.nih.gov/15905181/) · [Mouse topology study](https://pubmed.ncbi.nlm.nih.gov/22485138/) |
| Mouse retina | Immunostaining showed TRPM1 loss from dendritic tips of rod and cone bipolar cells in Nyx-deficient retina. TRPM1 signal remained in bipolar cell bodies. This observation links mouse nyctalopin to channel localization. [Figure 3, primary imaging study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3139999/) |
| Human model | AlphaFold AF-Q9GZU5-F1 v6 covers the 476-residue precursor, with mean pLDDT 81.88. The output provides no measurement of attachment chemistry in mature retinal cells. [Model](evidence/model.json) |
| Domain | InterPro reports nine IPR003591 typical leucine-rich repeat matches. The first spans 80–103 and the last 296–319. A separate C-terminal cysteine-rich flanking region (IPR000483) spans 331–382. [InterPro matches](evidence/domains.json) |
| Expression | HPA ENSG00000188937 reports tissue RNA as undetected and gives no tissue-specific nTPM value. The bulk result leaves expression in rare retinal cell populations unresolved. [Human Protein Atlas](evidence/atlas.json) |
| Interaction | The human STRING NYX–TRPM1 association scores 0.956 combined, 0.956 for text mining and zero for experiments. The records above give the assay and specimen for the localization evidence. [STRING channels](evidence/partners.json) |

## Reproduction and review

Run from this directory. The [six source queries](sources.tsv) were retrieved on 2026-12-06 UTC. Verify saved evidence with `python3 verify.py evidence`. To compare live database records, use:

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [be4ece248b04](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/be4ece248b0451a920ee94b30ad18afbffe7038a) | The comparative cell assay supported GPI anchoring for expressed human nyctalopin. The mouse construct still reached the cell surface and showed a different response to phospholipase treatment. [Fig. 5](https://doi.org/10.1093/hmg/ddi194) |
| | | | |
