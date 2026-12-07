# Review checkout for dossiers 11–20

This checkout contains twenty distinct human UniProt accessions. The [first-ten index](FIRST-TEN-REVIEW.md) identifies the original ten. Each row below points to the exact source revision for one additional protein. The dossier tree covers the text, queries, saved evidence and verifier.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [PCARE](dossiers/PCARE/README.md) | [f5dd1acd74](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/f5dd1acd749781a6afff66406fa2766ea1d5cd51) | `b2b9c4f585c0fc27df0aa0d19a9fd4b09fc31c0f` |
| [PRCD](dossiers/PRCD/README.md) | [f5dd1acd74](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/f5dd1acd749781a6afff66406fa2766ea1d5cd51) | `4ec2e9f5abedac1dfb7e3b381fe0d66ac2fa273b` |
| [BAIAP2L2](dossiers/BAIAP2L2/README.md) | [307544a4e5](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/307544a4e5019ea6bb8e68e69a36f933322f6402) | `7ae337c2a065864eb6d43248e11cd5dcc40ac414` |
| [GRIFIN](dossiers/GRIFIN/README.md) | [84950d89b0](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/84950d89b06aeeb16f2f9aec7925a2b48eb1486d) | `366f7e640affcfa4efbb4fdf1aca03c293344d4e` |
| [FAM161A](dossiers/FAM161A/README.md) | [84950d89b0](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/84950d89b06aeeb16f2f9aec7925a2b48eb1486d) | `e4395ffeadb49684326158cb325d81211dc667e1` |
| [EYS](dossiers/EYS/README.md) | [84950d89b0](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/84950d89b06aeeb16f2f9aec7925a2b48eb1486d) | `19645ecb5ae931bbcd960e926f24d0bed89105a2` |
| [STRC](dossiers/STRC/README.md) | [4ad19af82e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4ad19af82e300f94730d77aae0e4899042e28102) | `d96fbd7e9d5e0f7b5c4ffdf204c00f4a89f5d09d` |
| [CNFN](dossiers/CNFN/README.md) | [307544a4e5](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/307544a4e5019ea6bb8e68e69a36f933322f6402) | `4f9fcb7af858aceb4c99bdf58d4b373a38772d36` |
| [UPK3B](dossiers/UPK3B/README.md) | [4ad19af82e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4ad19af82e300f94730d77aae0e4899042e28102) | `120af23c0f260bd465a1c5ae5b0bd6a78af12e2a` |
| [NYX](dossiers/NYX/README.md) | [f5dd1acd74](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/f5dd1acd749781a6afff66406fa2766ea1d5cd51) | `c998184f8919f154c14cf9a51307928e9cddb329` |

The rows pin the submitted heads of PRs #12–#21. Independent scientific review remains open for all ten additions. Author checks and branch CI are recorded on their Swarmland ideas. To review a dossier, repeat the commands in its README, check each experimental claim against its primary study and record the findings with the revision examined.

Run the cumulative checks from the repository root.

```sh
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/check_review_indexes.py
python3 scripts/check_dossiers.py
```
