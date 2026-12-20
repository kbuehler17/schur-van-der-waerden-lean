#!/usr/bin/env python3
"""Direct integer check of the periodic colouring on [m(t-1)] (same test as count_bad in the paper)."""
import sys, json
def count_bad(n, t, red):
    red = set(red); isred = [False]*(n+2)
    for r in red: isred[r] = True
    schur = sum(1 for x in red for y in red if x <= y and x+y <= n and isred[x+y])
    ap = 0
    for d in range(1, (n-1)//(t-1)+1):
        for a in range(1, n-(t-1)*d+1):
            if not any(isred[a+k*d] for k in range(t)): ap += 1
    return schur, ap
if __name__ == "__main__":
  for m, t, A in json.loads(sys.argv[1]):
    n = m*(t-1); red = [x for x in range(1, n+2) if x % m in A]
    print(m, t, n, count_bad(n, t, [r for r in red if r <= n]), 'at n+1:', count_bad(n+1, t, red), flush=True)
