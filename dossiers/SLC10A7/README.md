# SLC10A7 skeletal and enamel genetics, glycosaminoglycans and calcium

Recessive SLC10A7 deficiency is associated with skeletal dysplasia and enamel abnormalities. The available experiments link deficiency to altered glycosaminoglycan composition and calcium signaling. The substrate transported directly by SLC10A7, if any, remains unresolved. [Original patient and mouse study](https://pmc.ncbi.nlm.nih.gov/articles/PMC6078967/) · [Independent calcium study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7190670/)

| Evidence | Finding and scope |
| --- | --- |
| Human genetics | One study identified homozygous SLC10A7 variants in six people with skeletal dysplasia, multiple joint dislocations and amelogenesis imperfecta. A separate study found compound heterozygous variants in two siblings with skeletal dysplasia, enamel abnormalities and low bone mineral density. That study also reported altered glycoprotein localization and post-Golgi trafficking in patient fibroblasts. [Homozygous cases](https://pmc.ncbi.nlm.nih.gov/articles/PMC6078967/) · [Compound heterozygous cases](https://pubmed.ncbi.nlm.nih.gov/29878199/) |
| Mouse phenotype and glycosaminoglycans | Slc10a7 knockout mice developed shortened long bones, a disorganized growth plate and enamel abnormalities. Colorimetric measurements in human patient fibroblast extracts and postnatal day 10 mouse cartilage showed a lower proportion of heparan sulfate among sulfated glycosaminoglycans in both preparations, with comparable totals in the respective controls. [Patient and mouse study, Fig. 6a–b](https://pmc.ncbi.nlm.nih.gov/articles/PMC6078967/) |
| Cellular calcium readouts | Fluo-4 fluorescence rose more strongly after extracellular calcium was added to deficient human fibroblasts than in control fibroblasts. Separately, SLC10A7 knockout in HAP1 cells increased calcium influx following store depletion. Experiments using the 340-residue splice variant in HAP1 complementation and HEK293 overexpression investigated this regulatory effect. These assays measure cellular calcium handling. The molecular substrate remains open. [Patient fibroblasts, Fig. 6d](https://pmc.ncbi.nlm.nih.gov/articles/PMC6078967/) · [HAP1 and HEK293 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC7190670/) |
| Human sequence and models | UniProt Q0GE19 sequence version 2 displays the 340-residue isoform Q0GE19-2, which matches NP_001025169.1 (NM_001029998.6). The 358-residue Q0GE19-1 isoform matches NP_001287771.1 (NM_001300842.3). The two reference chains share residues 1–331 and have different C termini. AlphaFold v6 predicts AF-Q0GE19-F1 at residues 1–340 with mean pLDDT 85.12, and AF-Q0GE19-1-F1 at residues 1–358 with mean pLDDT 84.81. Here the generic canonical model ID carries the displayed 340-residue chain. [UniProt](evidence/identity.json) · [340-residue RefSeq](evidence/canonical.fa) · [358-residue RefSeq](evidence/alternate.fa) · [AlphaFold](evidence/model.json) |
| Domain and expression | On the displayed chain, InterPro maps IPR016833, the putative sodium bile acid cotransporter family, to 2–332 and IPR038770, the sodium/solute symporter superfamily, to 1–323. Those matches assign a family. HPA ENSG00000120519 reports low bulk RNA tissue specificity. [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | The human STRING SLC10A1 edge has a combined score of 0.916, a text-mining score of 0.916 and an experimental score of zero. It is a gene-level association record. [STRING](evidence/partners.json) |

## Reproduction and review

The [eight source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses. Repeat on freshly retrieved records with the commands below.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [b27428e676](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/b27428e6767970ca987f527a4439c473224e189b) | Replayed eight exact requests and checked both human isoforms. Verified the human, mouse and calcium results against the primary studies. |
| | | | |
