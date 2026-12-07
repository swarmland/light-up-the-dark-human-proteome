# Human photoreceptor disk component PRCD

A study that cloned PRCD cDNA in dogs, humans and mice identified the same p.Cys2Tyr substitution in affected dogs and a human patient with retinitis pigmentosa. Later localization and biochemical experiments explored how PRCD reaches the photoreceptor outer segment. Those experiments used mouse rods and bovine disks; the human genetic observation alone cannot establish a trafficking mechanism. [Genetic study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3989879/) · [Localization and binding study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5513659/)

**Identity.** Human UniProt Q00LT1, entry version 122 and sequence version 1, matches RefSeq NP_001071088.1 across all 54 residues. [Canonical record](https://www.uniprot.org/uniprotkb/Q00LT1/entry) · [RefSeq translation](evidence/refseq.fa)

| Evidence | Finding and scope |
| --- | --- |
| Expression | HPA ENSG00000214140 classifies human RNA as tissue enriched and reports retina at 44.6 nTPM. Bulk RNA gives no subcellular localization. [HPA](https://www.proteinatlas.org/ENSG00000214140) · [Snapshot](evidence/atlas.json) |
| Lipid modification | Acyl resin-assisted capture recovered PRCD from mouse retina after hydroxylamine treatment. A lipid analog also labeled wild-type human PRCD expressed in hRPE1 cells, while the C2Y form had no detectable labeling in that assay. These results support S-acylation at Cys2 under the conditions tested. [Primary study, Figs. 1 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5087724/) |
| Localization | In mouse rods expressing tagged PRCD, immunostaining placed the wild-type protein in the outer segment. The C2Y form accumulated outside the outer segment in that assay. This observation concerns the expressed protein in mouse photoreceptors. [Fig. 3, primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC5513659/) |
| Experimental association | Anti-rhodopsin immunoprecipitation recovered PRCD from solubilized bovine photoreceptor disks. This supports association in the disk preparation. It gives no equilibrium binding constant for purified human proteins. [Fig. 4B, primary study](https://pubmed.ncbi.nlm.nih.gov/27509380/) |
| Structure | AlphaFold model AF-Q00LT1-F1 v6 covers residues 1–54 and has a mean pLDDT of 63.97. The saved UniProt entry has no PDB cross-reference. A full-chain prediction leaves the geometry of membrane-associated PRCD and its partners uncertain. [AlphaFold DB](https://alphafold.ebi.ac.uk/entry/Q00LT1) · [Model snapshot](evidence/model.json) · [UniProt snapshot](evidence/identity.json) |
| Domain search | InterPro IPR027937 assigns the entire 54-residue chain to a protein family. This classification supplies no experimentally resolved boundary within the chain. [InterPro](https://www.ebi.ac.uk/interpro/protein/UniProt/Q00LT1/) · [Snapshot](evidence/domains.json) |
| Network association | The human STRING PRCD–PCARE edge scores 0.837, including a text-mining score of 0.836 and an experimental score of zero. Direct contact with PCARE remains unverified by this record. [Partner records and channel scores](evidence/partners.json) |

## Reproduction and review

The [source queries](sources.tsv) were retrieved on 2026-12-06 UTC. Repeat the requests from this directory and compare the resulting records to the dossier claims.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

Each of two distinct reviewers records the revision, sources and findings before milestone credit.

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [ff468251efb8](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/ff468251efb83651a93afed14bb084b65eea3942) | The primary acylation study recovered PRCD from mouse retina by hydroxylamine-dependent capture. The cell-based lipid-labeling assay supports Cys2-dependent acylation. [Figs. 1 and 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC5087724/) |
| | | | |
