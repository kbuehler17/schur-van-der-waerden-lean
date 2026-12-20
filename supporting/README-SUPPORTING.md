# Supporting materials for "Schur-van der Waerden numbers" (paper version 10)

Kevin Buehler, supported by AI. Assembled 20 Dec 2026.

## What is here

- Everything of the paper's ancillary bundle (README.md, check_all.sh, scripts/, witnesses/,
  moduli/, logs/, PROOFS-MANIFEST.txt, SHA256SUMS), unchanged from the draft v4 bundle except one new
  witness file (below) and the notes in README.md and PROOFS-MANIFEST.txt on where the
  proofs are deposited (SHA256SUMS updated for those two files). Its README and check_all.sh still use the theorem numbers of paper v4.
  `sh check_all.sh` passes on this copy: check_all.log (CNF hashes, witnesses, periodic
  colourings, gap table, SHA256SUMS of the original files).
- `witnesses/coloring_349_t13_jswiergo_red.txt` (new): the 88 red points of the t = 13 witness
  on [1,349] posted by the GitHub user jswiergo. A second witness, independent of our
  `coloring_349_t13.txt` (86 red). Checked by `checks/chk.py`: 0 red Schur triples, 0 blue
  13-term progressions.
- `checks/` (new): rechecks made for paper v6 and v7 (unchanged since).
  - `chk.py`, `chk.log`: the jswiergo table sets (t = 15, 21, 28 for p = 41, 59, 89), the
    middle third for p = 23 (t = 20), and the jswiergo 349 colouring.
  - `chk53.py`, `chk53.log`: the table rows t = 20 (p = 23 and p = 53), 21, 28, each plain and
    with the +2 scaling of Theorem 3.
  - `m1743_44.py`, `m1743_44.log`: Proposition 10 (middle third suitable for every odd
    m <= 151), Proposition 9 (no suitable set without a unit for m = 9, 15, 21), and the set
    A229 modulo 229 (sum-free, g = 45) used in the remark on jswiergo's moduli.
- `mod29/` (new): the search behind the optimality statements for modulus 29 and the
  t_min table (search.py, brute.py, table.py, target.py, intcheck.py, odd.sh; raw results
  *.jsonl; summaries results.md, table.txt). search.py needs CaDiCaL (path in $CADICAL). Its
  nonexistence answers are CaDiCaL verdicts without checked refutations, as the paper says.
- `runs-small/` (new): CaDiCaL output for the t = 3 to 11 instances (N - 1 SAT, N UNSAT) and
  summary.txt. The matching drat-trim, lrat-check and cake_lpr logs are in logs/.
- `paper/`: the paper, version 10 (PDF and LaTeX source) these files support, with the two
  files the source reads, `r349.inc` and `hashes-v9.inc`. Compile in `paper/` with
  `pdflatex schur-van-der-waerden-numbers-v10.tex` (run twice).

## Proofs (separate files in the same record)

- The CNFs with their DRAT and LRAT proofs for t = 3 to 11 are in the proofs archive.
- For t = 12: `n321.cnf`, `pilot321.drat`, `pilot321.lrat` (about 1.8 GB).
- Sizes and SHA-256 of all of them are in PROOFS-MANIFEST.txt and Appendix B of the paper.
  `r322.drat` (auxiliary N = 322 run) is kept by the author and not deposited; N = 322
  follows from N = 321.

## Check

    sh check_all.sh                  # about a minute
    cd checks && python3 chk.py && python3 chk53.py && python3 m1743_44.py

`SHA256SUMS-ALL` lists every file in this bundle.
