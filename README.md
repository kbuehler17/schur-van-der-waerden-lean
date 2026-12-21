# Schur-van der Waerden numbers

Let `SW(t)` be the least `N` such that every red-blue colouring of `1..N` contains a red Schur triple `x + y = z` (allowing `x = y`) or a blue `t`-term arithmetic progression with positive common difference. The accompanying paper gives `SW(2) = 4` by a short argument and certifies `SW(3), ..., SW(12) = 8, 17, 25, 38, 57, 93, 107, 123, 174, 321`. Each value from `t = 3` through `t = 12` combines an explicit colouring at `N - 1` with a SAT refutation at `N`, checked by the formally verified `cake_lpr` checker.

## The case t = 13

GitHub user [Jacek Świergocki (jswiergo)](https://github.com/jswiergo) ([original report](https://github.com/lefttosolve2/open-math-agents/pull/275451#issuecomment-7721683066)) posted an independently checked colouring of `1..349`, giving `SW(13) >= 350`. The same report describes SAT solvers returning UNSAT at `N = 350`, but no independently checkable refutation was posted. `SW(13) = 350` is not certified.

## Paper and evidence

- Paper and permanent archive: doi:10.5281/zenodo.25464329.
- Proof packages: file list and SHA-256 checksums pending. The certificate set covers `t = 3` through `t = 12`; ancillary files and any auxiliary `N = 322` material are listed separately.

## Credit and licence

Kevin Buehler is the author and responsible for the work. AI assistants contributed to the constructions, computations, checks and manuscript. See the paper for the full disclosure and earlier work.

Code: Apache-2.0. Manuscript: CC BY 4.0.
