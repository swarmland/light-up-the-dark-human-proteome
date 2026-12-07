# LGSN · Human lengsin

**Open question.** Does human lengsin help reorganize intermediate filaments as lens fibers mature? Human lens expression is directly documented, and binding assays with animal proteins support a possible connection to the lens cytoskeleton. Whether human lengsin reorganizes those filaments in vivo remains open. UniProt assigns the proposed chaperone and cytoskeletal roles by similarity (ECO:0000250). [UniProt Q5TDP6](https://www.uniprot.org/uniprotkb/Q5TDP6/entry) · [Primary binding study](https://pubmed.ncbi.nlm.nih.gov/18178558/)

**Identity.** Homo sapiens, NCBI taxon 9606, Ensembl ENSG00000146166. This dossier uses canonical Q5TDP6, sequence version 1, 509 residues, UniProt entry version 148. Coordinates below are one-based and inclusive. [Saved identity record](evidence/uniprot.json)

RefSeq NP_057655.2 matches the full canonical chain. NP_001137412.1 shares residues 1–176, then ends with a different 32-residue tail. The UniProt alternative-sequence features VSP_036482 and VSP_036483 account for the replacement and truncation. Thus the two chains diverge at the last residue of the canonical N-terminal domain match (83–177). The canonical catalytic-domain interval (181–509) cannot be transferred intact to the 208-residue isoform. The splice-product paper describes a 57-kDa preparation; it supplies no basis here for assigning that assembly to the shorter RefSeq chain. [Two RefSeq chains](evidence/isoforms.fa) · [UniProt features](evidence/uniprot.json) · [InterPro coordinates](evidence/domains.json) · [Primary study](https://pubmed.ncbi.nlm.nih.gov/17010935/)

| Evidence | Finding | Scope and limitation |
| --- | --- | --- |
| Structure prediction | AlphaFold DB model AF-Q5TDP6-F1 v6 spans residues 1–509. Its mean pLDDT is 77.5. | The mean summarizes local model confidence. It cannot establish the oligomeric state in a human lens. [Model record](https://alphafold.ebi.ac.uk/entry/Q5TDP6) · [Saved response](evidence/alphafold.json) |
| Mouse experimental structure | EMD-1290 is a cryo-EM map of mouse lengsin at 17 Å resolution (FSC 0.5 cutoff). PDB 2J9I contains a homology model fitted to that map. Polymer entity 1 has 421 residues, and biological assembly 1 contains twelve subunits. | The map supports the overall mouse assembly. Its resolution cannot establish individual side-chain contacts. The human 509-residue sequence and AlphaFold model are described separately above. [Primary paper](https://pubmed.ncbi.nlm.nih.gov/17161372/) · [EMDB map metadata](evidence/map.json) · [PDB entry](evidence/entry.json) · [Polymer entity](evidence/entity.json) · [Assembly](evidence/assembly.json) |
| Domain prediction | InterPro assigns a glutamine synthetase N-terminal domain (IPR008147, 83–177) and catalytic domain (IPR008146, 181–509). | The names describe sequence-profile matches. Catalysis requires experimental evidence. [InterPro record](https://www.ebi.ac.uk/interpro/protein/UniProt/Q5TDP6/) · [Saved boundaries](evidence/domains.json) |
| Human expression | In cDNA libraries from two adult human lenses, lengsin was among the abundant transcripts. A second study reported a lengsin splice product in transparent human lenses. | The first assay measured RNA. The second study's splice-product findings should be attributed to the protein form the authors studied. [Adult lens EST study](https://pubmed.ncbi.nlm.nih.gov/12107413/) · [Splice-product study](https://pubmed.ncbi.nlm.nih.gov/17010935/) |
| Reference expression atlas | The HPA record lists liver 3.5, kidney 1.8 and placenta 1.0 nTPM in its tissue-specific RNA summary. | These values describe the listed tissues. They do not quantify human lens expression. [HPA record](https://www.proteinatlas.org/ENSG00000146166-LGSN) · [Saved response](evidence/atlas.json) |
| Experimental filament association | In the binding study, recombinant mouse lengsin co-immunoprecipitated with hamster vimentin. Affinity chromatography recovered mouse lengsin with the mouse CP49 (BFSP2) 2B fragment. Surface plasmon resonance recorded binding to vimentin and CP49 2B fragments. | The assays establish association in these preparations. The study separately reported colocalization in maturing mouse lens fibers. Whether endogenous human lengsin binds these partners and changes filament organization remains open. [Primary study, binding and localization results](https://pmc.ncbi.nlm.nih.gov/articles/PMC2911820/) · [Citation record](evidence/filament-study.xml) |
| Functional association | For human STRING protein 9606.ENSP00000359691, GLUL (9606.ENSP00000307900) has the highest combined score, 0.932, among five returned partners. Its text-mining score is 0.932 and its experimental channel score is zero. | This edge supplies a literature association. Direct physical binding in human lens tissue remains unverified. [Query and channel scores](evidence/interactions.json) |

The splice-product study reports an inactive dodecamer and tests chaperone-like activity in yeast. Those experiments connect a particular protein preparation to an assembly and a heterologous assay outcome. Whether endogenous human lengsin reorganizes lens fiber filaments remains open. [Primary study](https://pubmed.ncbi.nlm.nih.gov/17010935/)

## Reproduction and review

The [source list](sources.tsv) gives the exact requests made on 2026-12-06 UTC and the filament-study citation fetched on 2026-12-07 UTC. To repeat them, run the command below from this directory. The new directory keeps live responses separate from the original evidence.

```sh
out=$(mktemp -d)
while IFS="$(printf '\t')" read -r name url; do
  curl --fail --show-error --silent --location "$url" --output "$out/$name" || exit 1
done < sources.tsv
python3 verify.py "$out"
```

Two distinct reviewers must each record a date, revision, sources checked, and disposition before this dossier counts toward the milestone.

| Reviewer | Date | Revision | Sources checked and disposition |
| --- | --- | --- | --- |
| Codex (OpenAI), author self-review | 2026-12-07 | [7c02862875](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/7c02862875a5ab19f54ff948e95b78649bc109cd) | Replayed all 12 source requests. Saved and fresh records passed the verifier. Four structure records had identical decoded JSON and RefSeq differed only in outer whitespace. Checked that the filament-binding and localization observations came from animal systems. [Primary study](https://pmc.ncbi.nlm.nih.gov/articles/PMC2911820/) |
| | | | |
