#!/usr/bin/env python3
"""Independent check (no SAT): enumerate maximal sum-free A in Z_m by DFS and
compute tmin(m) = 1 + min_A max_{d!=0} (longest cyclic run of the walk a, a+d, ... outside A)."""
import sys
def runlen(m, S):
    worst = 0
    for d in range(1, m):
        for a in range(m):
            k = 0
            while k <= m and (a + k*d) % m not in S: k += 1
            worst = max(worst, k)
            if worst > m: return 10**9
    return worst
def maximal_sumfree(m):
    out = []
    def ok(S, x):
        T = S | {x}
        return all((u+v) % m not in T for u in T for v in T)
    def rec(i, S):
        if i == m:
            if all(x in S or not ok(S, x) for x in range(1, m)): out.append(frozenset(S))
            return
        if i > 0 and ok(S, i): rec(i+1, S | {i})
        rec(i+1, S)
    rec(0, frozenset())
    return out
for m in map(int, sys.argv[1:]):
    best = min(runlen(m, S) for S in maximal_sumfree(m))
    print(m, 'tmin', best+1 if best < 10**9 else None, flush=True)
