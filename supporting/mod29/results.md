# Is 29 optimal? Periodic lower bounds for SW(t) (2026-12-13)

## Conclusion
- For t = 12 and t = 13, modulus 29 is the best choice: for t = 12 over every modulus (since SW(12) = 321 exactly), and for t = 13 over every m <= 125.
- For t >= 15, larger moduli beat 29: 41 at t = 15 and 53 at t = 16.
- Two improvements to Theorem 3 of the paper follow:
  1. **Plus one.** Scale A by a unit so that 1 is red (6A for m = 29). Then the colouring is admissible on [m(t-1)+1], so SW(t) >= m(t-1)+2. For m = 29 this gives SW(t) >= 29(t-1)+2 for t >= 12. That is exactly SW(12) = 321 and exactly the SAT bound SW(13) >= 350. It explains the "exceeds 29(t-1) by one" pattern of the SAT witnesses.
  2. **Quadratic growth.** For any odd prime p <= t, take A = {1} mod p. A is sum-free, and every t-term AP with step d not 0 mod p covers all residues. So SW(t) >= p(t-1)+2 with p the largest prime <= t, giving SW(t) >= (1-o(1)) t^2. Hence SW(t)/t is unbounded, which answers open question 3 and strengthens the liminf remark in question 2.
- The construction also reproduces SW(t) exactly for t = 3, 4, 8, 12, and comes within 3 of it for every other t <= 11 except t = 5 (22 vs 25) and t = 10 (119 vs 123).

## Setup
- For a modulus m and a set A in Z_m: colour n red iff n mod m is in A.
- Requirements:
  - A must be sum-free mod m (x = y allowed).
  - Every cyclic t-term AP a, a+d, ..., a+(t-1)d with d != 0 mod m must meet A.
- tmin(m) is the least t for which such an A exists.
- With 1 in A, the colouring is admissible on [m(t-1)+1] for all t >= tmin(m).

## Method and checks
- `search.py`: for each m, tests t = 2, 3, ... with CaDiCaL (tools/cadical) until SAT. Every SAT model is re-checked in Python.
- `brute.py`: an independent exhaustive enumeration of maximal sum-free sets, with no SAT. It agrees with search.py on tmin for all odd m from 5 to 25 and for m = 29.
- `intcheck.py` and `intcheck_scaled.txt`: integer-level check, the same test as count_bad in the paper. Each table entry for t <= 20 is admissible on [bound-1], and the same colouring fails at [bound].
- `prime_singleton_check.txt`: A = {1} checked for p = t in {3, 5, 7, 11, 13, 31}.
- Even m is impossible: one gets 4 | m => contradiction, and m = 2 mod 4 => A = odd residues, which misses the even coset under d = 2. The SAT runs confirm this for even m <= 30.
- UNSAT results are CaDiCaL verdicts with no DRAT proof checked.

## tmin(m), exact for odd m <= 77 (table.txt)

| m | 3 | 5 | 7 | 9 | 11 | 13 | 15 | 17 | 19 | 21 | 23 | 25 | 27 | 29 | 31 | 33 | 35 | 37 | 39 | 41 | 43 | 45 | 47 | 49 | 51 | 53 | 55 | 57 | 59 | 61 | 65 | 67 | 71 | 73 | 77 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| tmin | 3 | 4 | 6 | 7 | 8 | 8 | 11 | 11 | 12 | 15 | 14 | 16 | 19 | 12 | 16 | 23 | 20 | 16 | 27 | 15 | 16 | 31 | 19 | 19 | 35 | 16 | 22 | 39 | 19 | 20 | 24 | 20 | 20 | 20 | 23 |

- Not resolved: m = 63 and 69 (tmin > 40), and m = 75 (tmin > 30).
- Targeted runs found no A for:
  - t = 13, odd m from 79 to 125;
  - t = 14, odd m from 79 to 99;
  - t = 16, odd m from 79 to 87.

## Best bound by t (from m <= 77 plus the targeted runs)

| t | best m | SW(t) >= | 29(t-1)+2 | known SW(t) |
|---|---|---|---|---|
| 11 | 17 | 172 | - | 174 |
| 12 | 29 | 321 | 321 | 321 (optimal over all m) |
| 13 | 29 | 350 | 350 | >= 350 (optimal for m <= 125) |
| 14 | 29 | 379 | 379 | (optimal for m <= 99) |
| 15 | 41 | 576 | 408 | |
| 16 | 53 | 797 | 437 | |
| 19 | 59 | 1064 | 524 | |
| 20 | 73 | 1389 | 553 | |
| 23 | 77 | 1696 | 640 | |

- Rows from t = 15 on are valid lower bounds, but only the best for m <= 77; m >= 79 was not scanned there.
- The sets A (scaled so that 1 is in A) are in table.txt.
- Heuristic or unproved parts:
  - optimality of these rows beyond the scanned m;
  - the growth rate of tmin(m), which is roughly 15 to 24 for m between 40 and 77 and suggests superlinear growth of SW(t).
