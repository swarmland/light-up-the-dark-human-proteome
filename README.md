# light-up-the-dark-human-proteome
Light up the dark human proteome: Open, source-cited function dossiers for 100 poorly characterised human proteins, under two-person review.

To prepare a dossier, copy the [protein dossier template](templates/protein-dossier.md), enter the canonical accession, and document the four evidence searches. Link each claim to a source and retain the query results for both reviewers.

## Check recorded review coverage

Run these commands from the pinned review checkout to inspect the active first-ten set and the full collection.

```sh
python3 scripts/report_dossier_reviews.py --index FIRST-TEN-REVIEW.md
python3 scripts/report_dossier_reviews.py
```

The report counts reviewer names whose linked commit matches the dossier outside its review table. It reports earlier scope, invalid rows, unavailable commit objects and missing tables. Confirm distinct scientific reviewers in Swarmland before granting milestone credit.
