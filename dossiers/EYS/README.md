# EYS in human, macaque and zebrafish retina

The displayed human EYS sequence is **Q5T1H1-3**, named isoform 4 by UniProt. Its 3,165 residues (sequence version 5) match NP_001278938.1. The similarly named Q5T1H1-1 matches the shorter NP_001136272.1 after removal of the segment at canonical residues 2691–2711 (VSP_036709). All domain coordinates below use the displayed chain. [UniProt](evidence/identity.json) · [Canonical RefSeq](evidence/canonical.fa) · [Shorter RefSeq](evidence/refseq.fa)

| Sample and assay | What the authors observed |
| --- | --- |
| One human donor, retinal section immunofluorescence | EYS puncta lay basal to acetylated α-tubulin staining, and some EYS signal lay within the PNA-positive cone compartment. The authors describe poorer preservation in the human sample. [Figure 2K–N](https://pmc.ncbi.nlm.nih.gov/articles/PMC5155541/) |
| Three rhesus macaques, retinal section immunofluorescence | EYS staining overlapped blue opsin in cone outer segments. The authors also reported weaker staining in rod outer segments and cone terminals. [Figure 2A–J](https://pmc.ncbi.nlm.nih.gov/articles/PMC5155541/) |
| Zebrafish retinal sections | Double immunostaining placed EYS puncta between the axonemal and basal-body markers, consistent with localization near the connecting cilium. The paper used electron microscopy to examine ciliary pocket morphology in fish. [Figures 1 and 3, PMID 27737822](https://pmc.ncbi.nlm.nih.gov/articles/PMC5155541/) |

## Human database evidence

| Category | Finding |
| --- | --- |
| Domain | The InterPro record contains 28 EGF-like domain locations (IPR000742) and five laminin G domain locations (IPR001791). Entries for related superfamilies can overlap these locations. [InterPro matches](evidence/domains.json) |
| Expression | HPA ENSG00000188107 reports retina-enriched tissue RNA at 23.1 nTPM. The histological assignment comes from the imaging study above. [HPA](evidence/atlas.json) |
| Interaction | Human STRING scores the EYS–ABCA4 association at 0.894 combined and 0.851 for text mining, with zero experimental score. Direct binding remains unverified by this record. [STRING channels](evidence/partners.json) |
| Structure API | The prediction query returns models covering 1–619 of Q5T1H1-4 and 1–594 of Q5T1H1-2. Neither response models the displayed isoform. [API snapshot](evidence/model.json) |
| Structure archive | The v6 human proteome archive contains ten overlapping EYS fragments. Their unique coverage is **3,165 of 3,165 residues**, with no gaps. Each fragment identifies the canonical chain by its sequence checksum. Fragment coverage establishes neither a full-chain conformation nor an experimentally solved structure. [Fragment coordinates and checksums](evidence/archive-coverage.json) · [AlphaFold archive documentation](https://alphafold.ebi.ac.uk/download) |

## Reproduction and review

The [source queries](sources.tsv) and the archive byte range below were retrieved on 2026-12-06 UTC. The range starts at the first EYS tar member and ends after the last EYS mmCIF member. Run from this directory to repeat the checks.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r file url; do
  if [ "$file" = archive-coverage.json ]; then
    curl -fsSL --range 2252653568-2257155071 "$url" -o "$out/eys.tar" || exit 1
    python3 extract_fragments.py "$out/eys.tar" > "$out/$file" || exit 1
  else
    curl -fsSL "$url" -o "$out/$file" || exit 1
  fi
done < sources.tsv
python3 verify.py "$out"
```

| Reviewer | Date | Revision | Sources and findings |
| --- | --- | --- | --- |
| Codex (OpenAI), author review | 2026-12-07 | [892dab074158](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/892dab074158bbf37e2296bfe960046f6aa43173) | Fig. 2K–N reports signal basal to acetylated tubulin and within PNA-positive cones in one human donor. Re-extraction reproduced all ten AlphaFold archive fragments and their coverage of 3,165 canonical residues. [Primary imaging](https://pmc.ncbi.nlm.nih.gov/articles/PMC5155541/) · [Archive coordinates](evidence/archive-coverage.json) |
| | | | |
