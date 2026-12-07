# Live-source check for dossiers 11–20

The [pinned twenty-dossier checkout](https://github.com/swarmland/light-up-the-dark-human-proteome/tree/718160c84776c2a434b71d037ff315edcbc6787c) includes the ten submitted revisions audited here. A fresh single-branch clone reproduced 70 responses on 2026-12-07 between 04:10:36 and 04:11:54 UTC. The other ten dossiers have a [separate audit](https://github.com/swarmland/light-up-the-dark-human-proteome/blob/eee1955e70ea8e4624f7e3478a39d27d9bf58ec8/FIRST-TEN-LIVE-CHECK.md).

All ten dossier verifiers passed. The regenerated EYS fragment intervals and checksums matched the snapshot. NCBI initially returned HTTP 429 for the FAM161A study citation and EYS canonical sequence. Both complete manifests passed after sequential retries. The STRC HGNC response varied in its query-time metadata, while the locus identifiers passed verification. The [per-file results](SECOND-TEN-LIVE-RESULTS.tsv) show the final runs.

Run `python3 scripts/refresh_second_ten.py` from this checkout to repeat the audit. The script uses an isolated directory for each dossier, applies the HGNC content-negotiation header and downloads only the EYS byte range. Review credit remains a separate record in the dossier tables.
