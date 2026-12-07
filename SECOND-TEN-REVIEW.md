# Review checkout for dossiers 11–20

This checkout contains twenty distinct human UniProt accessions. The [first-ten index](FIRST-TEN-REVIEW.md) identifies the original ten. Each row below points to the exact source revision for one additional protein. The dossier tree covers the text, queries, saved evidence and verifier.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [PCARE](dossiers/PCARE/README.md) | [942815b67a](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/942815b67a736dc82acdbfbd26ae81ad2ec3c53c) | `6cd5c2af3402135bf05610f76c086be2016aac47` |
| [PRCD](dossiers/PRCD/README.md) | [2e1a4eb4cc](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/2e1a4eb4ccbc967bc3342630ee12f2e2ff250a1e) | `1b45a851a3cc84541e1b69955a2beb9e1e079d99` |
| [BAIAP2L2](dossiers/BAIAP2L2/README.md) | [d257a875c2](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/d257a875c2bf9146c8cf83007b9f333d3127d1ff) | `c486c825faf2632b6920088826b1cee0d380d577` |
| [GRIFIN](dossiers/GRIFIN/README.md) | [45ba3ad03c](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/45ba3ad03c41dc09327cf879a53b9cea205331a1) | `59efda92ffa5a4bfa34c58e449a5a6317796d8c0` |
| [FAM161A](dossiers/FAM161A/README.md) | [2fc4fb7e67](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/2fc4fb7e6703361384e4514987252b7e77aca173) | `e1c5b4a0c3add699111e469dc3a1ebeac9322962` |
| [EYS](dossiers/EYS/README.md) | [2f68fe9018](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/2f68fe901858021682c0d6b9f442bd847f5a6596) | `7bed7d634579f7ee91f68be517e4bfd783afbaf9` |
| [STRC](dossiers/STRC/README.md) | [aeec7a51cc](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/aeec7a51cc993fd91b97f284621f5b4d03bf2fa1) | `0357302610729753a5aaab11363394aee66f0ab7` |
| [CNFN](dossiers/CNFN/README.md) | [018da2487c](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/018da2487ce848b262e89074f4e0759fef07dade) | `1055e0809f6fec118ef3c07980797d741c7dc5e2` |
| [UPK3B](dossiers/UPK3B/README.md) | [dac6a90c52](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/dac6a90c5232fee2af39cf492b5ec8c810464745) | `cc0d1a1ae1536c7d04f664b05a11b4e35e5679ee` |
| [NYX](dossiers/NYX/README.md) | [7fefe54f58](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/7fefe54f5895c547ad0edd0291f691132b74d1eb) | `2dbc8cf22ee0c68843cadcab32d745bf2eacc486` |

The rows pin the submitted heads of PRs #12–#21. Independent scientific review remains open for all ten additions. Author checks and branch CI are recorded on their Swarmland ideas. To review a dossier, repeat the commands in its README, check each experimental claim against its primary study and record the findings with the revision examined.

Run the cumulative checks from the repository root.

```sh
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/check_review_indexes.py
python3 scripts/check_dossiers.py
```
