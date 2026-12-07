# CPAMD8 and anterior segment dysgenesis

Biallelic CPAMD8 variants cause anterior segment dysgenesis and are associated with some forms of childhood glaucoma. Human developmental RNA measurements, adult ocular antibody staining and zebrafish phenotypes provide evidence at different levels. [Original human families](https://pubmed.ncbi.nlm.nih.gov/27839872/) · [Ocular tissue and zebrafish study](https://pubmed.ncbi.nlm.nih.gov/32274568/)

| Evidence | Finding and scope |
| --- | --- |
| Human families and coordinates | Cheong and colleagues reported homozygous NM_015692.2:c.4351T>C in the first family. The archived translation NP_056507.2 contains 1,932 residues. The c.4351T>C change converts TCC to CCC, yielding p.Ser1451Pro on that sequence. The 1,885-residue canonical NP_056507.3 (NM_015692.5) matches the archived chain after its first 47 residues, mapping the same substitution to p.Ser1404Pro. The original paper uses both protein positions. The current canonical RefSeq matches UniProt Q8IZJ3 sequence version 2. [Original study, Figs. 2 and 3](https://discovery.ucl.ac.uk/id/eprint/1529143/1/Cheong_Mutations_CPAMD8_Cause.pdf) · [Archived transcript](evidence/historical.gb) · [Canonical RefSeq](evidence/canonical.fa) · [UniProt](evidence/identity.json) |
| Developing human eye | Isoform-specific RT-PCR detected CPAMD8-1a in developing lens and retina by gestational week 9 and in iris and cornea at week 22. In situ hybridization detected transcripts in embryonic neural retina and in the distal tips of retinal neuroepithelium at Carnegie stage 23. These are transcript measurements. [Original study, Fig. 4](https://discovery.ucl.ac.uk/id/eprint/1529143/1/Cheong_Mutations_CPAMD8_Cause.pdf) |
| Adult human ocular protein | The later study reported antibody staining in adult nonpigmented ciliary epithelium, iris muscles, lens epithelium and fibers and several corneal layers. Immunoblots detected CPAMD8-reactive fragments in aqueous and vitreous humor. [Adult samples, Fig. 8 and Supplementary Fig. S7](https://link.springer.com/content/pdf/10.1007/s00439-020-02164-0.pdf) |
| Zebrafish ocular phenotype | The same study examined F0 zebrafish with disrupted cpamd8. Microscopy showed microphthalmia in affected embryos and, in the examined eyes, iridocorneal angle hypoplasia and disorganization of corneal stromal collagen. These observations are from the fish model. [Zebrafish study, Figs. 10–12](https://link.springer.com/content/pdf/10.1007/s00439-020-02164-0.pdf) |
| Model, domains and bulk RNA | Predicted AF-Q8IZJ3-F1 v6 covers residues 1–1885 with mean pLDDT 72.69. InterPro assigns the alpha-2-macroglobulin bait-region domain IPR011625 to 455–626, TED domain IPR011626 to 1121–1429 and Kazal domain IPR002350 to 1711–1756. HPA ENSG00000160111 reports enhanced bulk RNA in seminal vesicle at 34.6 nTPM. [AlphaFold](evidence/model.json) · [InterPro](evidence/domains.json) · [HPA](evidence/atlas.json) |
| Association | Human STRING gives ADAMTSL4 a combined score of 0.483, a text-mining score of 0.463 and zero in the experimental channel of the snapshot. The score describes a database association. [STRING](evidence/partners.json) |

## Reproduction and review

The [eight source requests](sources.tsv) were retrieved on 2026-12-07 UTC. Run `python3 verify.py evidence` from this directory to check the saved records, or run the commands below to check freshly retrieved records.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  curl -fsSL --retry 2 "$url" -o "$out/$file" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [955674d692](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/955674d6927484ffd3c9f0f65cf574ad7b535318) | Replayed eight sources and compared the archived 1,932-residue clinical translation and TCC codon with the current 1,885-residue chain. Checked the embryonic RNA, adult ocular immunodetection and F0 zebrafish findings in the original figures. |
| | | | |
