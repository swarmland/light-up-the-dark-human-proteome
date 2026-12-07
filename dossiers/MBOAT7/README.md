# MBOAT7 neurodevelopmental genetics and phosphatidylinositol acylation

Biallelic human MBOAT7 variants segregate with a neurodevelopmental disorder. The human cryo-EM structure and purified activity assays supply separate evidence for the enzyme's phosphatidylinositol remodeling function. [Johansen et al.](https://doi.org/10.1016/j.ajhg.2016.07.019) · [Structural and biochemical study](https://doi.org/10.1038/s41467-023-38932-5)

| Evidence | Finding and scope |
| --- | --- |
| Human family and isoforms | The original Egyptian family carried homozygous c.126_145del (p.Leu43HisfsTer69) in affected members with intellectual disability. NM_024298.5 encodes NP_077274.3, identical across 472 residues to reviewed Q96N66 sequence version 2. On the 399-residue NM_001146056.3/NP_001139528.1 isoform, the identical 20 deleted bases map to c.34_53del and produce p.Pro12ThrfsTer27. [Original pedigree](https://doi.org/10.1016/j.ajhg.2016.07.019) · [ClinVar](https://www.ncbi.nlm.nih.gov/clinvar/variation/268111/) · [472-residue transcript](evidence/NM_024298.5.gb) · [399-residue transcript](evidence/NM_001146056.3.gb) · [UniProt](evidence/identity.json) |
| Human cryo-EM coverage | PDB 8ERC is a 3.70 Å structure of human MBOAT7. Its chain A entity sequence matches all 472 canonical residues, followed by a 12-residue construct extension. The entry reports 441 modeled polymer residues. [RCSB structure](evidence/structure.json) · [RCSB chain mapping](evidence/chain.json) |
| Direct biochemical activity | Purified human MBOAT7 produced phosphatidylinositol using lyso-PI and arachidonoyl-CoA. The study reported an approximate maximal rate of 300 pmol/min/μg for its purified preparation, with apparent substrate Kms of 26 μM for lyso-PI and 46 μM for arachidonoyl-CoA. These assay conditions establish enzyme activity in vitro. The human pedigree establishes clinical segregation. [Structural study, Supplementary Fig. 1](https://doi.org/10.1038/s41467-023-38932-5) |
| Human prediction, family, tissue RNA and associations | Predicted AF-Q96N66-F1 v6 matches canonical residues 1–472 with mean pLDDT 92.0. InterPro maps IPR004299 to 102–377 and IPR049941 to 5–458. HPA ENSG00000125505 classifies MBOAT7 as adrenal-enhanced in bulk RNA at 127.7 nTPM. Human STRING 9606.ENSP00000245615 lists LCLAT1 at combined score 0.937 and experimental-channel score zero. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) · [STRING](evidence/partners.json) |

## Reproduction and review

The [eleven requests](sources.tsv) were retrieved on 2026-12-07 UTC. The saved FASTA and GenBank files have trailing whitespace trimmed. Check saved responses with `python3 verify.py evidence` or run the commands below for a fresh replay.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [7d2c8c8935](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/7d2c8c8935bae30783c96b8a4c154222e461dac3) | Replayed eleven sources and matched all 472 canonical residues. The same 20-base deletion produces distinct frameshift coordinates on the two transcripts. Verified 8ERC and the separate formation of PI in purified-enzyme assays. |
