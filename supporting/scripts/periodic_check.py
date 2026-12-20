#!/usr/bin/env python3
"""Check the periodic colourings of the paper (Theorem 3, Proposition 6 / Observation, Section 4 table).

For (m, t, A) with 1 in A: colour n red iff n mod m lies in A. Checks
  (i)  A is sum-free mod m (x = y allowed),
  (ii) every cyclic t-term progression with step d != 0 mod m meets A,
  (iii) count_bad on [m(t-1)+1] is (0, 0)   (so SW(t) >= m(t-1)+2),
  (iv) count_bad on [m(t-1)+2] is nonzero  (Remark 4).
count_bad is the function printed in Appendix A of the paper."""

def count_bad(n, t, red):
    red = set(red)
    assert red <= set(range(1, n + 1))
    schur = sum(x + y in red for x in red for y in red if x <= y)
    ap = sum(red.isdisjoint(range(a, a + t*d, d))
             for d in range(1, (n - 1)//(t - 1) + 1)
             for a in range(1, n - (t - 1)*d + 1))
    return schur, ap

def check(m, t, A):
    A = set(a % m for a in A)
    assert 1 in A
    sumfree = all((x + y) % m not in A for x in A for y in A)
    hits = all(any((a + k*d) % m in A for k in range(t)) for d in range(1, m) for a in range(m))
    n = m*(t - 1) + 1
    ok_n = count_bad(n, t, [x for x in range(1, n + 1) if x % m in A])
    bad_n1 = count_bad(n + 1, t, [x for x in range(1, n + 2) if x % m in A])
    good = sumfree and hits and ok_n == (0, 0) and bad_n1 != (0, 0)
    print(f"m={m} t={t} |A|={len(A)} sumfree={sumfree} meets_all_APs={hits} "
          f"[{n}]:{ok_n} [{n+1}]:{bad_n1} bound SW({t})>={n+1} {'OK' if good else 'FAIL'}")
    return good

def largest_prime_le(t):
    return max(p for p in range(2, t + 1) if all(p % q for q in range(2, p)))

if __name__ == "__main__":
    B29 = [1, 3, 7, 12, 17, 22, 26, 28]  # = 6A mod 29, A = {2,5,6,14,15,23,24,27}
    table = {15: (41, [1, 4, 10, 16, 18, 23, 25, 31, 37, 40]),
             16: (53, [1, 3, 5, 9, 16, 23, 30, 37, 44, 48, 50, 52]),
             19: (59, [1, 5, 12, 18, 21, 27, 34, 38, 41, 49, 57]),
             20: (73, [1, 4, 6, 9, 16, 24, 27, 35, 38, 46, 49, 57, 64, 67, 69, 72]),
             23: (77, [1, 6, 11, 18, 30, 32, 34, 42, 47, 55, 57, 59, 71])}
    ok = True
    for t in (12, 13, 14):
        ok &= check(29, t, B29)
    for t, (m, A) in table.items():
        ok &= check(m, t, A)
    for t in list(range(3, 15)) + [20, 31]:
        ok &= check(largest_prime_le(t), t, [1])
    print("ALL OK" if ok else "SOME CHECK FAILED")
