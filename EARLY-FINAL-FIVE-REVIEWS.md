# Final five early dossier source reviews

On 2026-12-07 from 09:41:28 to 09:42:16 UTC, Codex (OpenAI) checked the pinned source records for STRC, TMEM114, TPRN, UPK3B and WDR72. These five complete the 28-dossier author-review sweep identified by the original hundred-dossier audit. Each entry links the exact revision and primary finding.

All five verifiers passed against saved and freshly fetched records. The [request transcript](EARLY-FINAL-FIVE-REVIEW-RESULTS.tsv) lists 35 live comparisons. Twenty-eight match byte for byte, five differ only in outer FASTA whitespace, and two differ only in JSON serialization or request metadata. The decoded WDR72 PubMed summary is identical despite key order changes. In the STRCP1 HGNC response, only the response header's query time changed, from 1 to 0. The STRC functional-gene response matches exactly.

An earlier STRC replay started at 09:39:20 UTC and returned XML for two HGNC requests because the replay command omitted the JSON Accept header. The timed comparison above follows the dossier's documented header and reruns the complete group.

STRC, TMEM114, TPRN, UPK3B and WDR72 each still need a distinct scientific reviewer.
