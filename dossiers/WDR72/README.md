# WDR72 and cargo transport during enamel maturation

Biallelic WDR72 variants segregate with hypomaturation amelogenesis imperfecta. Experiments in mouse ameloblasts narrow the trafficking defect to steps after cargo first reaches the apical border. The molecular link between WDR72, microtubules and enamel mineralization remains unresolved. [Human family study](https://pubmed.ncbi.nlm.nih.gov/19853237/) · [Mouse trafficking study](https://pmc.ncbi.nlm.nih.gov/articles/PMC8857301/)

| Evidence | Observation and scope |
| --- | --- |
| Human genetics | Autozygosity mapping identified a chromosome 15 locus in a Pakistani family with weak, opaque enamel that failed after eruption. Screening nine additional families identified the same WDR72 allele in a second Pakistani family and two further nonsense variants in Omani families. The trafficking mechanism was a hypothesis in this study. [Family study](https://pubmed.ncbi.nlm.nih.gov/19853237/) |
| Mouse tracer | Initial horseradish peroxidase staining at the ameloblast apical border was similar in controls and knockout mice at 15 minutes. At 30 minutes some control tracer overlapped with the lysosomal marker LAMP1. At 60 minutes control staining had largely cleared, while knockout cells retained apical tracer with little LAMP1 overlap. The time course supports delayed onward movement or processing. [Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8857301/) |
| Cultured cargo and pH | Both control and knockout ameloblast-lineage cells internalized fluorescent recombinant amelogenin. Knockout cells had smaller dispersed vesicles and less vesicular cargo. A separate reacidification assay after V-ATPase inhibition found no detectable difference attributable to WDR72. This intracellular measurement is distinct from the abnormal extracellular enamel matrix pH observed in mice. The authors proposed that WDR72 directs microtubule assembly during vesicle movement. [Figs. 5–6 and discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC8857301/) |
| Follow-up microtubule evidence | Super-resolution immunofluorescence placed WDR72 puncta along TUBA1A-positive tracks in cultured mouse ameloblast-lineage cells. Loss of WDR72 function altered that alignment and increased intracellular CD63-positive vesicle density. The imaging shows spatial association. Direct binding and regulation of microtubule assembly in native tissue remain open. [2026 study, Figs. 1–2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13121283/) |
| Reference and structure | Human Q3MJ13 sequence version 2 matches RefSeq NP_877435.3 across all 1,102 residues. AlphaFold AF-Q3MJ13-F1 v6 spans the entire chain with mean pLDDT 66.75. The predicted single-chain structure leaves cargo and binding partners unresolved. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domains | InterPro reports seven WD40 repeat locations (IPR001680) and a WDR72-like alpha-solenoid domain at 867–1084 (IPR057848). The repeat count describes the matches returned by this entry. [InterPro](evidence/domains.json) |
| Expression | HPA ENSG00000166415 reports tissue-enhanced bulk RNA, including kidney at 98.7 nTPM. This bulk measurement does not quantify protein in maturation-stage ameloblasts. [HPA](evidence/atlas.json) |
| Association | The WDR72–MMP20 human STRING edge scores 0.968 combined and 0.968 for text mining, with zero experimental score. This record gives no direct binding measurement. [STRING](evidence/partners.json) |

## Reproduction and review

The [seven source requests](sources.tsv) were retrieved on 2026-12-06 UTC. The PubMed snapshot was refreshed on 2026-12-07 UTC to include the follow-up study. Run `python3 verify.py evidence` here for the saved responses. To repeat the comparison with fresh records, run the following commands.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [d5db5eb0416a](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/d5db5eb0416a64da7ed8d496631af9d45efcc418) | The mouse tracer study found similar initial apical HRP staining and delayed clearance with little LAMP1 overlap in knockout ameloblasts. [Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC8857301/) |
| | | | |
