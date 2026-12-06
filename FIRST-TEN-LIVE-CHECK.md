# First-ten source repeatability check

The [updated review checkout](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/21a8996e4194cdcf67e94e6f72d06bddaf9e5484) covers 73 records. Only the ODAPH dossier changed after the 72-record revision. Its seven fresh records passed verification from 18:23:29 to 18:23:35 UTC on 2026-12-06, including the staged enamel microscopy study. Git comparison confirmed the other nine dossier trees matched their audited revisions. The [per-file transcript](FIRST-TEN-LIVE-RESULTS.tsv) combines this run with those nine earlier runs.

## Earlier revision with 72 sources

The [updated review checkout](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/f737b0556f5aeee0bd7da593201e8c23e22298ff) covers 72 records. Only the LRMDA tree changed after the 71-record revision. From 18:19:12 to 18:19:17 UTC on 2026-12-06, the LRMDA verifier passed on seven new responses including the PMEL and pH study citation. Git tree comparison confirmed the remaining nine dossiers matched their audited revisions. The [per-file transcript](FIRST-TEN-LIVE-RESULTS.tsv) combines the current LRMDA results with those earlier runs.

## Earlier revision with 71 sources

The [current checkout](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/5f567ccf6ace2a0ebc4fc279aacaec1cccad3ba6) covers 71 records. Only the TCHHL1 tree changed since the 70-record run below. Its complete seven-record manifest was downloaded again between 18:15:29 and 18:15:34 UTC on 2026-12-06. The fresh verifier passed, including the added human keratinocyte study citation. The other nine dossier trees matched the previous revision byte for byte and retain the results from their earlier observation window. The [per-file transcript](FIRST-TEN-LIVE-RESULTS.tsv) combines those nine runs with the new TCHHL1 run.

## Earlier run with 70 responses

All ten verifiers passed on 70 fresh records for [revision 9842d7b](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/9842d7b65bd4c349d9d15bcc2636f130e917d923), including the new TMEM72 study citation. Requests ran from 18:12:20 to 18:13:16 UTC on 2026-12-06. PubMed initially returned HTTP 429 for the FAM83H citation request. Repeating its complete seven-source manifest succeeded. Across the final ten successful runs, 55 responses were byte-identical, 11 differed only in outer whitespace and 4 contained equivalent JSON. The [per-file transcript](FIRST-TEN-LIVE-RESULTS.tsv) includes the successful FAM83H rerun.

## Earlier run with 69 responses

All ten dossier verifiers passed on 69 freshly retrieved records for the [first-ten checkout](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/685af0b0f102e808fe5a285e4aee4ce4eb56b130). The run included both the historical and current KPLCE protein sequences. Between 17:58:05 and 17:58:35 UTC on 2026-12-06, 54 responses matched byte for byte, 11 differed only in outer whitespace and 4 had equivalent JSON contents.

## Earlier run with 68 responses

At the [updated first-ten revision](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/5c34161b948190327ec55196523da0b58ba32a6b), all ten verifiers passed on 68 fresh responses. Requests ran from 17:49:57 to 17:50:27 UTC on 2026-12-06. The two added primary-study citation records for OTOGL and RP1L1 matched byte for byte. Across the ten dossiers, 54 records matched byte for byte, ten FASTA records differed only in outer whitespace, and four JSON responses had equivalent parsed contents.

## Earlier run with 66 responses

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
