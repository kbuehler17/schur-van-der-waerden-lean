# Ancillary files: Schur-van der Waerden numbers SW(t)

SW(t) is the least N such that every red-blue colouring of {1,...,N} has a red solution of
x+y=z (x=y allowed) or a blue t-term arithmetic progression. Variable i true means i is red.

## Quick check (about a minute, Python 3 only)

    sh check_all.sh      # in the top folder of this archive

It (1) regenerates every refuted CNF with `scripts/gen.py` and compares its SHA-256 with
`PROOFS-MANIFEST.txt`, (2) checks every witness colouring, (3) checks the periodic
colourings of Theorem 3, Observation 6 and the Section 4 table, (4) prints the gap table of
Theorem 3, and (5) verifies `SHA256SUMS`.

## Contents

- `scripts/gen.py`: the CNF generator. `python3 scripts/gen.py N t > F.cnf` writes F_{N,t}.
- `scripts/mine.py`: an independently written encoder; it prints the same clause set
  (sorted, one clause per line) for comparison with `gen.py`.
- `scripts/checkmodel.py`: checks a SAT model (DIMACS `v` lines) directly: counts red
  Schur triples and blue t-term progressions. Usage: `python3 scripts/checkmodel.py FILE t`.
- `scripts/check320.py`: the same check for files with lines `i R` / `i B`.
- `scripts/periodic_check.py`: the periodic colourings, including the function `count_bad`
  printed in Appendix A.
- `scripts/gaps29.py`: the gap table L(d) in the proof of Theorem 3.
- `scripts/search.py`, `scripts/brute.py`: the computation of t_min(m) in Section 4
  (`search.py` needs CaDiCaL, path in `$CADICAL`; `brute.py` is an exhaustive search
  without SAT). Their nonexistence answers are not certified.
- `witnesses/sT_M.model`: model of F_{M,T} with M = SW(T) - 1 for T = 3 to 11; also
  `s13_330.model` and `s13_349.model` (t = 13).
- `witnesses/coloring_320.txt`: the t = 12 witness on [320] (lines `i R` / `i B`).
- `witnesses/coloring_330_t13.txt`, `coloring_349_t13.txt`: the t = 13 witnesses as
  R/B strings (position i is the colour of i).
- `moduli/tmin_table.txt`: t_min(m) and a set A for each odd m up to 77, and the best
  modulus for each t from 3 to 30 with A scaled so that 1 is in A.
- `logs/`: checker output. `sT_N.chk` and `sT_N.chkL`: drat-trim (the second run wrote
  the LRAT proof); `sT_N.lratchk`: lrat-check; `sT_N.cake`: cake_lpr. For t = 12:
  `pilot321.log` (CaDiCaL), `check321.log` (drat-trim), `lratcheck321.log`,
  `cake321.log`; `r322.log`, `check322.log` for the auxiliary N = 322 run.
- `PROOFS-MANIFEST.txt`: sizes and SHA-256 of the refuted CNFs and of the DRAT and LRAT
  proofs. These are not in this archive; they are separate files of the same Zenodo record
  (t = 3 to 11 in the proofs archive, t = 12 as n321.cnf, pilot321.drat, pilot321.lrat).
  r322.drat (auxiliary N = 322 run) is kept by the author and not deposited.
- `SHA256SUMS`: hashes of the 68 original ancillary files. `SHA256SUMS-ALL` covers every
  file in this archive.

## Full reproduction of a refutation

Tools: CaDiCaL 3.1.0 (commit e4d9bd9), drat-trim and lrat-check (commit 2e3b2dc),
cake_lpr (commit 033aad5). For t = 12 (about 20 minutes on one core; the DRAT proof is
about 0.4 GB and the LRAT proof about 1.4 GB; cake_lpr used about 4 GB of memory):

    python3 scripts/gen.py 321 12 > n321.cnf
    sha256sum n321.cnf                 # compare with PROOFS-MANIFEST.txt
    cadical n321.cnf p.drat            # expect: s UNSATISFIABLE
    drat-trim n321.cnf p.drat -L p.lrat   # expect: s VERIFIED
    lrat-check n321.cnf p.lrat         # expect: c VERIFIED
    cake_lpr n321.cnf p.lrat           # expect: s VERIFIED UNSAT

For t from 3 to 11 use `gen.py N t` with N = SW(t) (8, 17, 25, 38, 57, 93, 107, 123, 174);
each takes at most about a minute. The lower bound uses the model of `gen.py N-1 t`
(shipped in `witnesses/`), checked by `checkmodel.py`. A fresh proof can differ from the
archived one with the solver build or options; its hash will then differ, but all
checkers must still accept it.
