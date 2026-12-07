# Review checkout for dossiers 71–80

This checkout combines the [first seventy](SEVENTH-TEN-REVIEW.md) with ten additional human protein dossiers. Each row pins its merged source revision and dossier tree.

| Dossier | Source revision | Dossier tree |
| --- | --- | --- |
| [NACC1](dossiers/NACC1/README.md) | [11759ba5da](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/11759ba5dac5d5a7c58c36f58c1121bace28ff73) | `d220e3e9d9b103562f1e08a700f318e86472ccc2` |
| [P4HTM](dossiers/P4HTM/README.md) | [041bd36140](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/041bd361401fd87538edfda8779a032f6582781c) | `5a2d016ff7b581fb7b16a4d42d1e96048e545ba4` |
| [PLEKHM1](dossiers/PLEKHM1/README.md) | [559c050c92](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/559c050c922d0360c07fedef1e69538c4cf7457e) | `c587a8295ee0aafc74b08b1dc76105b148a4ae7c` |
| [SLC25A46](dossiers/SLC25A46/README.md) | [c31c1567c1](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/c31c1567c15948fc8368e04b45798c07a3a0d7d3) | `dc1cbab281d3d6a5130b620cdbd783b2622bc975` |
| [ATPSCKMT](dossiers/ATPSCKMT/README.md) | [0c359371c0](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/0c359371c0d2cb137185423e0f21d8ee45042628) | `d50f808605aa2b91c7ca43efa8c692d4ec2efcae` |
| [KIFBP](dossiers/KIFBP/README.md) | [0c891d3aac](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/0c891d3aac06ba3948257731f2f48d9ce85c8008) | `52d00d874cea0249afaee64d3914fb89b56b7c58` |
| [CCDC47](dossiers/CCDC47/README.md) | [f6c1e6e365](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/f6c1e6e36592211141c832de10f1bb1bd3e0981b) | `99b2351cdb797b755bcf172d1068c28836522979` |
| [CRIPT](dossiers/CRIPT/README.md) | [1a08657ca6](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/1a08657ca6b1ee38579435bcc506afa730789890) | `b8f652fa3122180e5ee137a484b7a499ce59c508` |
| [SERAC1](dossiers/SERAC1/README.md) | [0bcc5512c8](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/0bcc5512c85c0e3bf0cf1fbbb36c1327a34f1f27) | `769e183fd9f303305ab6f0cb2da4e4c8b14d4072` |
| [TMEM63A](dossiers/TMEM63A/README.md) | [3921b4ed26](https://github.com/swarmland/light-up-the-dark-human-proteome/commit/3921b4ed26ed4e558a7ec7226bb21d9aacea3cd4) | `4989491861877d80e1e839c7cfa464b13b559f32` |

## Human accessions

| Dossier | UniProt accession |
| --- | --- |
| NACC1 | Q96RE7 |
| P4HTM | Q9NXG6 |
| PLEKHM1 | Q9Y4G2 |
| SLC25A46 | Q96AG3 |
| ATPSCKMT | Q6P4H8 |
| KIFBP | Q96EK5 |
| CCDC47 | Q96A33 |
| CRIPT | Q9P021 |
| SERAC1 | Q96JX3 |
| TMEM63A | O94886 |

## Verification and review

Run these commands from the repository root.

```sh
python3 -m unittest discover -s scripts -p 'test_*.py' -v
python3 scripts/check_review_indexes.py
python3 scripts/check_dossiers.py
python3 scripts/refresh_first_ten.py --index EIGHTH-TEN-REVIEW.md
```

Record scientific review in the dossier table with the reviewed revision and findings. Each candidate needs two distinct reviewers for milestone credit.
