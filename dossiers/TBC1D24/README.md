# TBC1D24 hearing-loss families and the Skywalker lipid-binding pocket

Human family studies linked biallelic TBC1D24 variants to recessive nonsyndromic deafness. Experiments using the fruit fly ortholog Skywalker identified a phosphoinositide-binding pocket and measured how specific substitutions alter binding. [Human DFNB86 study](https://pmc.ncbi.nlm.nih.gov/articles/PMC3882911/) · [Skywalker study](https://pubmed.ncbi.nlm.nih.gov/27669036/)

| Evidence | Finding and scope |
| --- | --- |
| Human recessive deafness | Rehman and colleagues reported homozygous c.208G>T (p.Asp70Tyr) in families PKDF799 and DEM4221 and homozygous c.878G>C (p.Arg293Pro) in DEM4476 on NM_001199107.1 and NP_001186036.1. The 559-residue protein matches UniProt Q9ULP9 sequence version 2 and is linked to current NM_001199107.2. The 553-residue NP_065756.1 (NM_020705.3) lacks canonical residues 322–327 and retains Asp70 and Arg293. [DFNB86 study, Fig. 2 and Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC3882911/) · [UniProt](evidence/identity.json) · [559-residue reference](evidence/canonical.fa) · [553-residue reference](evidence/short.fa) |
| Fly structure | PDB 5HJQ is a 2.30 Å X-ray structure of the Drosophila melanogaster Skywalker N-terminal construct in complex with inositol 1,4,5-trisphosphate (I3P). The 376-residue deposited chain A consists of 23 additional N-terminal residues followed by Q9VIH7 residues 1–353. The entry reports 284 modeled polymer residues. [Skywalker study, Fig. 3 and Table 1](https://pubmed.ncbi.nlm.nih.gov/27669036/) · [Fly sequence](evidence/fly.json) · [Entry](evidence/structure.json) · [Chain](evidence/chain.json) · [Ligand](evidence/ligand.json) |
| Fly lipid binding and variant correspondence | Skywalker residues 1–353 associated with liposomes containing phosphoinositides phosphorylated at position 4 or 5. The fly Arg335Pro substitution, corresponding to human Arg293Pro, weakened lipid binding in the reported comparison. The structural study places fly Arg335 at the pocket with the bound headgroup. It maps human Asp70 to fly Asp109, a separate position on the protein surface. The lipid measurements used fly protein. [Skywalker study, Figs. 2–3](https://cris.vub.be/ws/files/75031909/Fischer_L_thy_Paesmans_et_al_NSMB_2016_accepted_preprint.pdf) |
| Human model, domain and expression | Predicted human AlphaFold AF-Q9ULP9-F1 v6 spans canonical residues 1–559 with mean pLDDT 84.12. InterPro maps the Rab-GAP-TBC domain IPR000195 to residues 42–259 and the TLDc domain IPR006571 to 340–554. HPA ENSG00000162065 reports low bulk RNA tissue specificity. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Associations | Human STRING gives ARF6 a combined score of 0.945, an experimental-channel score of 0.457 and a text-mining score of 0.901. A separate study co-immunoprecipitated tagged TBC1D24 and ARF6 after coexpression in COS-7 cells. This establishes assay-specific association. [STRING](evidence/partners.json) · [Co-immunoprecipitation study](https://pmc.ncbi.nlm.nih.gov/articles/PMC2933335/) |

## Reproduction and review

The [twelve source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved responses, or run these commands to check freshly retrieved records.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [fb98a5fc3f](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/fb98a5fc3f3df713536e55dafd0feadfadf98961) | Replayed twelve source requests, compared both human isoforms and reconstructed the entire deposited Skywalker chain. Checked the three DFNB86 families, the 5HJQ ligand and the lipid-binding and co-immunoprecipitation assays against their primary sources. |
| | | | |
