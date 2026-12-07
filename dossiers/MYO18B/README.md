# MYO18B congenital myopathy and zebrafish sarcomere assembly

Biallelic MYO18B variants are associated with congenital myopathy. Human biopsy studies describe the clinical tissue phenotype. Zebrafish experiments and recombinant protein assays address the assembly and biochemical roles of Myo18B. [Human biopsy study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5240573/) · [Zebrafish study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5289847/)

| Evidence | Finding and scope |
| --- | --- |
| Human genetics and biopsy | A patient with severe nemaline myopathy and cardiomyopathy carried homozygous c.6496G>T (p.Glu2166Ter), mapped to NM_032608.7 and NP_115997.5. Muscle histology showed nemaline rods. A C-terminal MYO18B antibody detected full-length protein in the age-matched control biopsy, while the patient biopsy lacked that signal. That antibody readout addresses the C-terminal epitope. A later case series reported variation in features among individuals with biallelic MYO18B variants. [Original patient study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5240573/) · [Current variant coordinate](https://search.clinicalgenome.org/kb/gene-validity/CGGV%3Aassertion_00998e50-dd3f-4bfa-8500-34d34980d5c8-2025-04-28T16%3A00%3A00.000Z) · [Follow-up cases](https://pubmed.ncbi.nlm.nih.gov/42766947/) |
| Zebrafish fiber organization | In fast-twitch muscle at 48 hours postfertilization, zebrafish frozen mutants lacked the ordered α-actinin and myosin-heavy-chain striations seen in wild type. Slow-twitch fibers retained striations in the reported comparison. The authors reported no nemaline rods in the fish examined. An independent mutant study found that thick and thin filaments formed but were disorganized in fast muscle. [Frozen mutant study, Fig. 1 and Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC5289847/) · [Independent fast-muscle study](https://pubmed.ncbi.nlm.nih.gov/28104788/) |
| Recombinant protein function | Experiments with recombinant human MYO18B measured actin binding and cross-linking and found no motor ATPase activity under the tested conditions. The readouts provide functional context for the annotated motor-domain family. [Recombinant study](https://pubmed.ncbi.nlm.nih.gov/32877672/) |
| Human sequence and model | UniProt Q8IUG5 sequence version 2 matches all 2,567 residues of NP_115997.5, including Glu2166. The predicted AlphaFold model AF-Q8IUG5-F1 v6 covers residues 1–2,567 with mean pLDDT 59.75. Coverage describes modeled coordinates, while the mean confidence describes the overall prediction. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domain and expression | InterPro annotates the class XVIII myosin motor domain (IPR036064) at 585–1321. HPA ENSG00000133454 labels bulk RNA as tissue enhanced in heart muscle (114.3 nTPM), skeletal muscle (251.6 nTPM) and tongue (51.9 nTPM). [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING assigns MYH7 a combined score of 0.929, a text-mining score of 0.186 and an experimental score of zero on this record. It represents a gene-level association. [STRING](evidence/partners.json) |

## Reproduction and review

The [seven source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses. Repeat on freshly retrieved records with the commands below.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [d8cb87177c](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/d8cb87177ca1ca85fe0c17917559aff223652ba0) | Replayed all seven requests and verified the full sequence and model coverage. Checked the human biopsy, zebrafish muscle preparations, and recombinant assay scope against the primary studies. |
| | | | |
