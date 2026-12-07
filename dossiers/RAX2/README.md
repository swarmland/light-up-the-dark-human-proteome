# RAX2 retinal pedigrees and QRX reporter assays

RAX2, called QRX in the original experimental paper, has been implicated in both dominant and recessive inherited retinal disease. The family studies establish which variants occurred with disease. The QRX assays address selected DNA elements and cooperating transcription factors. [Dominant pedigree](https://pmc.ncbi.nlm.nih.gov/articles/PMC7953203/) · [Recessive families](https://pmc.ncbi.nlm.nih.gov/articles/PMC6752271/) · [QRX assays](https://doi.org/10.1093/hmg/ddh117)

| Evidence | Finding and scope |
| --- | --- |
| Dominant inheritance | Three tested relatives with retinal dystrophy carried the heterozygous deletion c.465_475del in a four-generation family. The deletion predicts a frameshift beginning at Ala156. The study reported an electronegative electroretinogram waveform in affected family members and leaves the molecular effect of the altered protein unresolved. [Family study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7953203/) |
| Recessive inheritance | In a cohort of 2,086 people ascertained for inherited retinal disease, five families had biallelic RAX2 variants. These included the recurrent c.335dup frameshift, missense variants and structural deletions. The study used NM_032753 for its variant coordinates. [Recessive study, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC6752271/) |
| DNA binding | Electrophoretic mobility shift and DNase I footprinting assays used a recombinant bovine QRX homeodomain fragment and compared it with mouse Rax. The fragments showed similar binding to Ret-1 and BAT-1 elements of the bovine rhodopsin promoter. Native bovine retinal extract gave a QRX antibody supershift. [Primary study, Figs. 3–4](https://doi.org/10.1093/hmg/ddh117) |
| Reporter and co-precipitation | In transfected human HEK293 cells, QRX increased Ret-1 luciferase activity with CRX and NRL compared with CRX and NRL alone. The stimulation was specific to Ret-1 in this reporter assay. A separate assay co-precipitated tagged human QRX with tagged human CRX. The results identify responses under these assay conditions. [Primary study, Figs. 5–6](https://doi.org/10.1093/hmg/ddh117) |
| Human sequence and structure | UniProt Q96IS3 sequence version 1 matches both human RefSeq protein records NP_116142.1 and NP_001306003.2 across 184 residues. AF-Q96IS3-F1 v6 covers 1–184 with mean pLDDT 69.75. The recessive study’s RAX2/CRX/DNA assembly was a separate homology model. The earlier mobility shift assay reported apparently stronger DNA binding by Arg87Gln in a tagged homeodomain fragment. The later model predicted altered higher-order assembly with little effect on the isolated domain’s DNA binding. These use different readouts on different assemblies. [UniProt](evidence/identity.json) · [RefSeq 1](evidence/canonical.fa) · [RefSeq 2](evidence/alternate.fa) · [AlphaFold](evidence/model.json) · [Homology modeling](https://pmc.ncbi.nlm.nih.gov/articles/PMC6752271/) |
| Domains and expression | InterPro gives the homeodomain IPR001356 at 25–89 and the RAX/RAX2 family match IPR043562 at 19–152. HPA ENSG00000173976 reports retina-enriched bulk RNA at 59.9 nTPM. The atlas value describes mixed tissue. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | STRING gives the RAX paralog edge a 0.946 combined score, with zero in the experimental channel and 0.061 in text mining. The edge is separate from the QRX–CRX co-precipitation measurement. [STRING](evidence/partners.json) |

## Reproduction and review

The [eight source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses. To verify fresh responses, run the commands below.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author re-review | 2026-12-07 | [9c86be254b](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/9c86be254bbbf3afe5fd2454e4f7eecd3bac3f2e) | Eight saved and live records passed. The original reporter assay observed QRX stimulation at Ret-1 with CRX and NRL. The tagged Arg87Gln fragment showed apparently stronger DNA binding in a separate experiment. Later homology modeling examined assembly with CRX and DNA. [QRX assays](https://doi.org/10.1093/hmg/ddh117) · [Assembly model](https://www.nature.com/articles/s41436-018-0345-5) |
| | | | |
