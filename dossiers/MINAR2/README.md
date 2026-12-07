# Human MINAR2 and cholesterol accessibility in zebrafish hair bundles

Human MINAR2 variants segregate with recessive sensorineural hearing loss. Mouse studies tracked stereocilia changes and hearing over time. Zebrafish studies measured how a cholesterol-sensitive probe was distributed in hair bundles. [Human and mouse study](https://pubmed.ncbi.nlm.nih.gov/35727972/) · [Zebrafish study](https://elifesciences.org/articles/80865)

| Evidence | Finding and scope |
| --- | --- |
| Human pedigrees | The first study reported 13 affected people in four families, carrying alleles c.144G>A (p.Trp48Ter), c.412_419delCGGTTTTG (p.Arg138ValfsTer10) or c.393G>T. A splice assay showed that c.393G>T disrupted a splice donor. A later report identified homozygous p.Lys107Ter in one affected proband. That proband’s affected sibling was untested. [Four-family study](https://pubmed.ncbi.nlm.nih.gov/35727972/) · [Later family report](https://pmc.ncbi.nlm.nih.gov/articles/PMC12549799/) |
| Mouse hearing and morphology | Minar2 loss-of-function mice showed progressive sensorineural hearing loss and fewer stereocilia in the shortest row of outer hair cells, followed by loss of hair cells at later ages. The mouse data connect MINAR2 to hair-bundle maintenance. [Mouse study](https://pubmed.ncbi.nlm.nih.gov/35727972/) |
| Zebrafish cholesterol accessibility | D4H-mCherry imaging showed weaker stereociliary signal in minar2 mutant larvae than in controls. The probe reports accessible cholesterol on the cytosolic membrane leaflet. The fluorescence readout leaves total cholesterol abundance, direct transport by MINAR2 and human hair-bundle cholesterol unresolved. [Zebrafish study, Fig. 4](https://elifesciences.org/articles/80865/figures#fig4) |
| Human reference and structure | Human UniProt P59773 sequence version 2 matches NP_001244237.1 over 190 residues. AF-P59773-F1 v6 covers residues 1–190 with mean pLDDT 62.38. This is a prediction for the reference chain. [UniProt](evidence/identity.json) · [RefSeq](evidence/canonical.fa) · [AlphaFold](evidence/model.json) |
| Domains | InterPro reports IPR009626 at 47–186 and the related family entry IPR039706 at 46–190. These overlapping sequence matches leave molecular activity open. [InterPro](evidence/domains.json) |
| Expression | HPA ENSG00000186367 classifies bulk RNA as tissue enriched and reports 33.0 nTPM in skeletal muscle. The bulk atlas result gives no hair-cell-specific protein measurement. [HPA](evidence/atlas.json) |
| Association | STRING reports a human GRXCR2 edge with combined score 0.619, text-mining score 0.598 and experimental score zero. The record provides no direct contact measurement. [STRING](evidence/partners.json) |

## Reproduction and review

The [seven source requests](sources.tsv) pin the database and literature inputs. The PubMed snapshot was refreshed on 2026-12-07 UTC to include the later human report. Run `python3 verify.py evidence` here to test the saved records. To repeat those checks on fresh responses, run the commands below.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [f3d5daa3e7](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/f3d5daa3e73d32ef673c02a7c10105cb5ab9bf5d) | Replayed seven source requests, compared the UniProt and RefSeq chains, and checked human ascertainment and zebrafish probe interpretation against the primary papers. |
| | | | |
