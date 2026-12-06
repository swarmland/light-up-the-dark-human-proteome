# Review checkout for dossiers 11–20

This checkout contains twenty distinct human UniProt accessions. The [first-ten index](FIRST-TEN-REVIEW.md) identifies the original ten. Each row below points to the exact source revision for one additional protein. The dossier tree covers the text, queries, saved evidence and verifier.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [PCARE](dossiers/PCARE/README.md) | [dba905d02e](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/dba905d02e8a56590057b2dffa23766e77db3020) | `6cd5c2af3402135bf05610f76c086be2016aac47` |
| [PRCD](dossiers/PRCD/README.md) | [7df6e8ba2d](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/7df6e8ba2d133ddbddcf57878748fbb82dcc169f) | `f914cf583fcc2e65f1c9cf95bb099cc60092b53b` |
| [BAIAP2L2](dossiers/BAIAP2L2/README.md) | [c66a043796](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/c66a043796025c3480a6e20d83ddb1897182cbab) | `394277e53cb1cea0b51f989ca73a78639b4b5c9e` |
| [GRIFIN](dossiers/GRIFIN/README.md) | [a7aeb5d110](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/a7aeb5d110bd826a8eeae41ce58f2e454053fef8) | `a5a3ac33a3f2df409a664972579ed7760b10fb4d` |
| [FAM161A](dossiers/FAM161A/README.md) | [377599bde4](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/377599bde44c39ee71f2734f967af693b4565666) | `c315f7eec07f23ddf1c96cb47d9c0fbcb8d2dd7b` |
| [EYS](dossiers/EYS/README.md) | [4fa40e938d](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4fa40e938de1a8efb429e2db1746504288261aa9) | `7bed7d634579f7ee91f68be517e4bfd783afbaf9` |
| [STRC](dossiers/STRC/README.md) | [4d60f271d3](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4d60f271d33c26fd1d2b2bbdfeede471a1dd6a43) | `cd6947ba24d3dfa77b541d7eba99d42ec33e4095` |
| [CNFN](dossiers/CNFN/README.md) | [537135d6eb](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/537135d6eb099a1445eae9e028531c7c9f9ad0d3) | `48bf6ea6f252417a20a91a9367f7481d765856e9` |
| [UPK3B](dossiers/UPK3B/README.md) | [dd1610c8ad](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/dd1610c8ad971e83d52590a6352e24d977bee5b0) | `cb8e6ac9b4dede9e2222b76feadca69971c8ef06` |
| [NYX](dossiers/NYX/README.md) | [4a0f60a35c](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/4a0f60a35c02df2b280bd9fd34615f7b33783545) | `12655788cdaf0d625127b9b14a5d68d3c7ebd602` |

Independent scientific review remains open for all ten additions. Author checks and branch CI are recorded on their Swarmland ideas. To review a dossier, repeat the commands in its README, check each experimental claim against its primary study and record the findings with the revision examined.

Run the cumulative checks from the repository root.

```sh
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/check_dossiers.py
```
