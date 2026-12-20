# Proof files

The `t12-proofs` GitHub release is a backup of the 19 gzip pieces for `pilot321.drat` and `pilot321.lrat`. Copy `../cnf/n321.cnf` into the directory containing the release assets before following `REJOIN.txt`. `PIECES-SHA256.txt` lists the SHA-256 checksums for the pieces and CNF. The paper's Zenodo archive DOI is [10.5281/zenodo.25464329](https://doi.org/10.5281/zenodo.25464329); the verified proof files are available through GitHub. Appendix B of the [v11 paper](../paper/schur-van-der-waerden-numbers-v11.pdf) records their sizes and SHA-256 checksums.

The nine t=3–11 proof sets are backed up in the same GitHub release as `sw-proofs-t3-11-v2-part1.zip` and `sw-proofs-t3-11-v2-part2.zip`. These are two complete ZIP archives, not files to concatenate. Extract both into the same folder, then run `sha256sum -c SHA256SUMS` there to check all 27 files.
