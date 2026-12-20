#!/usr/bin/env python3
"""For modulus m and progression length t: is there A subset Z_m, sum-free
(x+y=z with x=y allowed, all mod m), meeting every cyclic t-term AP
a, a+d, ..., a+(t-1)d with d != 0 mod m?  If so, colouring n red iff n mod m in A
is admissible on [m(t-1)+1] once A is scaled by a unit so that 1 is in A,
so SW(t) >= m(t-1)+2 (see the paper).  Decided by CaDiCaL (path in $CADICAL)."""
import subprocess, sys, os, json, tempfile
CAD = os.environ.get('CADICAL', 'cadical')

def cnf(m, t):
    cl = set()
    for x in range(m):
        for y in range(x, m):
            z = (x + y) % m
            cl.add(tuple(sorted({-(x+1), -(y+1), -(z+1)})))
    for d in range(1, m):
        for a in range(m):
            cl.add(tuple(sorted({(a + k*d) % m + 1 for k in range(t)})))
    return cl

def solve(m, t, timeout):
    cl = cnf(m, t)
    with tempfile.NamedTemporaryFile('w', suffix='.cnf', delete=False) as f:
        f.write(f'p cnf {m} {len(cl)}\n')
        for c in cl: f.write(' '.join(map(str, c)) + ' 0\n')
        fn = f.name
    try:
        r = subprocess.run([CAD, '-q', '-t', str(timeout), fn], capture_output=True, text=True)
    finally:
        os.unlink(fn)
    if r.returncode == 10:
        lits = [int(v) for line in r.stdout.splitlines() if line.startswith('v') for v in line.split()[1:]]
        A = sorted(v-1 for v in lits if v > 0)
        return 'SAT', A
    if r.returncode == 20: return 'UNSAT', None
    return 'UNKNOWN', None

def check(m, t, A):
    S = set(A)
    assert all((x+y) % m not in S for x in S for y in S)
    for d in range(1, m):
        for a in range(m):
            assert any((a+k*d) % m in S for k in range(t)), (d, a)

if __name__ == '__main__':
    m0, m1, tmax, to = map(int, sys.argv[1:5])
    for m in range(m0, m1+1):
        rec = {'m': m, 'unsat': [], 'unknown': []}
        for t in range(2, tmax+1):
            s, A = solve(m, t, to)
            if s == 'SAT':
                check(m, t, A); rec['tmin'] = t; rec['A'] = A; break
            rec['unsat' if s == 'UNSAT' else 'unknown'].append(t)
        print(json.dumps(rec), flush=True)
