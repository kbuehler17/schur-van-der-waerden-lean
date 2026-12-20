#!/usr/bin/env python3
"""usage: target.py t m0 m1 timeout -- decide (m,t) for odd m in [m0,m1]."""
import sys, json, time
from search import solve, check
t, m0, m1, to = map(int, sys.argv[1:5])
for m in range(m0 | 1, m1 + 1, 2):
    t0 = time.time(); s, A = solve(m, t, to)
    if s == 'SAT': check(m, t, A)
    print(json.dumps({'m': m, 't': t, 'status': s, 'A': A, 'sec': round(time.time()-t0, 1)}), flush=True)
