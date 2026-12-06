# First-ten source repeatability check

The [updated first-ten checkout](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/c7e690710897488ad744a85f582bd01662d254a6) includes the FAM83H kinase assay citations and the LGSN isoform and mouse cryo-EM records. All ten dossier verifiers passed on 66 fresh responses.

Requests ran from 2026-12-06 17:40:14 UTC to 2026-12-06 17:40:43 UTC.

| Dossier | Requests | Comparison with saved responses |
| --- | ---: | --- |
| [FAM83H](dossiers/FAM83H/sources.tsv) | 7 | 6 identical, 1 outer whitespace only |
| [KPLCE](dossiers/KPLCE/sources.tsv) | 6 | 5 identical, 1 outer whitespace only |
| [KRTAP20-2](dossiers/KRTAP20-2/sources.tsv) | 6 | 5 identical, 1 outer whitespace only |
| [LGSN](dossiers/LGSN/sources.tsv) | 11 | 4 equivalent JSON, 6 identical, 1 outer whitespace only |
| [LRMDA](dossiers/LRMDA/sources.tsv) | 6 | 5 identical, 1 outer whitespace only |
| [ODAPH](dossiers/ODAPH/sources.tsv) | 6 | 5 identical, 1 outer whitespace only |
| [OTOGL](dossiers/OTOGL/sources.tsv) | 6 | 5 identical, 1 outer whitespace only |
| [RP1L1](dossiers/RP1L1/sources.tsv) | 6 | 5 identical, 1 outer whitespace only |
| [TCHHL1](dossiers/TCHHL1/sources.tsv) | 6 | 5 identical, 1 outer whitespace only |
| [TMEM72](dossiers/TMEM72/sources.tsv) | 6 | 5 identical, 1 outer whitespace only |

## Previous audit

On 2026-12-06 17:30:44 through 17:31:09 UTC, all ten dossier verifiers passed against newly downloaded records. The [source review index](FIRST-TEN-REVIEW.md) identifies each original dossier revision. The combined input was [32cda917](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/32cda917d3d647a158c23e4f5945a9ab653b4731).

| Dossier | Successful requests | Byte-identical | Differences | Fresh verifier |
| --- | ---: | ---: | --- | --- |
| [FAM83H](dossiers/FAM83H/sources.tsv) | 6 | 5 | refseq.fa (outer whitespace only) | Passed |
| [KPLCE](dossiers/KPLCE/sources.tsv) | 6 | 5 | refseq.fa (outer whitespace only) | Passed |
| [KRTAP20-2](dossiers/KRTAP20-2/sources.tsv) | 6 | 5 | refseq.fa (outer whitespace only) | Passed |
| [LGSN](dossiers/LGSN/sources.tsv) | 6 | 6 | None | Passed |
| [LRMDA](dossiers/LRMDA/sources.tsv) | 6 | 5 | refseq.fa (outer whitespace only) | Passed |
| [ODAPH](dossiers/ODAPH/sources.tsv) | 6 | 5 | refseq.fa (outer whitespace only) | Passed |
| [OTOGL](dossiers/OTOGL/sources.tsv) | 6 | 5 | refseq.fa (outer whitespace only) | Passed |
| [RP1L1](dossiers/RP1L1/sources.tsv) | 6 | 5 | refseq.fa (outer whitespace only) | Passed |
| [TCHHL1](dossiers/TCHHL1/sources.tsv) | 6 | 5 | refseq.fa (outer whitespace only) | Passed |
| [TMEM72](dossiers/TMEM72/sources.tsv) | 6 | 5 | refseq.fa (outer whitespace only) | Passed |

Run `python3 scripts/refresh_first_ten.py` from this checkout to repeat the audit. It reports each response comparison, executes each verifier on its own fresh files, and exits unsuccessfully if any dossier fails. The links in the table give the exact queries. This is an author-run reproducibility check. Independent scientific review remains open.
