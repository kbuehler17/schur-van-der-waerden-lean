#!/usr/bin/env python3
"""Compile tmin(m) from res_*.jsonl and bound(t) = max m(t-1)+1 over m with tmin(m) <= t."""
import json, glob
tmin, part = {}, {}
for f in sorted(glob.glob('res_*.jsonl')):
    for l in open(f):
        r = json.loads(l)
        if 'tmin' in r: tmin[r['m']] = (r['tmin'], r['A'])
        else: part[r['m']] = max(r['unsat'])  # tmin > this
print('m  tmin  A')
for m in sorted(tmin): print(m, tmin[m][0], tmin[m][1])
for m in sorted(part):
    if m not in tmin: print(m, '>', part[m])
print('\nt  best_m  bound  bound_from_29  SW(t)_known  A(scaled, 1 in A)')
SW = {3:8,4:17,5:25,6:38,7:57,8:93,9:107,10:123,11:174,12:321,13:'>=350'}
for t in range(3, 31):
    c = [m for m in tmin if tmin[m][0] <= t]
    if not c: continue
    m = max(c); A = tmin[m][1]
    from math import gcd
    u = [a for a in A if gcd(a, m) == 1]
    if u:  # scale A by u^{-1} so that 1 is red: the colouring then works on [m(t-1)+1]
        inv = pow(u[0], -1, m); A1 = sorted(a*inv % m for a in A); b = m*(t-1)+2
    else: A1 = A; b = m*(t-1)+1
    print(t, m, b, 29*(t-1)+2 if t >= 12 else '-', SW.get(t, ''), A1)
