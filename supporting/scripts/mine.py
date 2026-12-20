import sys
# independent: S = red-Schur clauses (x<=y, x+y<=N), A = blue t-AP clauses
N,t=int(sys.argv[1]),int(sys.argv[2])
cl=set()
for z in range(2,N+1):
    for x in range(1,z//2+1):
        y=z-x
        cl.add(frozenset([-x,-y,-z]))
for d in range(1,N):
    for a in range(1,N-(t-1)*d+1):
        cl.add(frozenset(a+i*d for i in range(t)))
for c in sorted(tuple(sorted(c)) for c in cl): print(*c)
