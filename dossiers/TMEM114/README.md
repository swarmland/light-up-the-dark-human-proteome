# Human TMEM114 and congenital lamellar cataract

The strongest human genetic observation for TMEM114 in the original study was a familial chromosome rearrangement upstream of the coding sequence. Separate experiments measured RNA in developing eyes and protein processing in cultured cells. The specific activity of TMEM114 in human lens cells remains open. [Human family study](https://pubmed.ncbi.nlm.nih.gov/17492639/) · [Expression and processing study](https://pubmed.ncbi.nlm.nih.gov/21689651/)

| Evidence | Observation and scope |
| --- | --- |
| Human genetics | A balanced t(16;22)(p13.3;q11.2) segregated with lamellar cataract. Sequencing placed the chromosome 16 breakpoint in the TMEM114 promoter region, separating it from predicted upstream regulatory sites. The location supports a regulatory hypothesis. In a separate screen of 130 patients, p.Ile35Thr also occurred in a reportedly healthy sibling and p.Phe106Leu in a reportedly healthy mother. These two variants therefore provide weaker segregation evidence. [Family and screening study](https://pubmed.ncbi.nlm.nih.gov/17492639/) |
| Developing eye | The original study localized mouse Tmem114 expression to lens epithelium extending into the transition zone. The later study assayed human developing eye RNA by RT-PCR. A whole-eye RNA signal provides evidence of transcription without identifying the expressing human lens cell type. [Mouse lens study](https://pubmed.ncbi.nlm.nih.gov/17492639/) · [Human eye study](https://doi.org/10.1016/j.febslet.2011.05.060) |
| Protein processing | In canine MDCK II epithelial cells expressing mouse Tmem114, PNGase F digestion and substitutions at mouse Asn54 and Asn88 supported N-linked glycosylation of the recombinant protein. The aligned human residues are Asn55 and Asn89. Glycan occupancy in native human lens tissue remains unresolved. The same paper separately reported an eye-development phenotype in Xenopus tropicalis. [Processing and development study](https://doi.org/10.1016/j.febslet.2011.05.060) |
| Structure and sequence | Human UniProt B3SHH9 sequence version 2 matches RefSeq NP_001139808.1 across 223 residues, including Ile35 and Phe106. AlphaFold AF-B3SHH9-F1 v6 spans 1–223 with mean pLDDT 82.12. This predicted chain supplies no experimental evidence for variant effects. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domains | InterPro assigns IPR004031, the broad PMP-22/EMP/MP20/Claudin group, at 17–207 and the more specific TMEM114/TMEM235 family IPR039951 at 1–223. The intervals are overlapping assignments. Neither establishes tight-junction activity. [InterPro](evidence/domains.json) |
| Expression atlas | HPA ENSG00000232258 classifies bulk RNA as tissue enriched, reporting 15.4 nTPM in seminal vesicle. That panel and the developmental eye RT-PCR experiment refer to different specimens. [HPA](evidence/atlas.json) · [Primary study](https://pubmed.ncbi.nlm.nih.gov/21689651/) |
| Interactions | The human STRING edge to LIM2 scores 0.931 combined, 0.931 in text mining and zero in the experimental channel. It supplies no direct measurement of binding between the two lens proteins. [STRING](evidence/partners.json) |

## Reproduction and review

The [seven database requests](sources.tsv) were retrieved on 2026-12-06 UTC. From this directory run `python3 verify.py evidence` to check the snapshots. Repeat the same checks on live responses with these commands.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [2c8982beacf3](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/2c8982beacf3fe3cefc9c9650ba4b2db3e80c056) | The balanced familial t(16;22) segregated with congenital lamellar cataract. Sequencing mapped the chromosome 16 breakpoint to the TMEM114 promoter region. [Primary family study](https://pubmed.ncbi.nlm.nih.gov/17492639/) |
| | | | |
