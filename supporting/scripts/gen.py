import sys
N=int(sys.argv[1]);t=int(sys.argv[2]);C=[]
for x in range(1,N+1):
    for y in range(x,N-x+1):
        C.append([-x,-y,-(x+y)] if x!=y else [-x,-2*x])
for a in range(1,N+1):
    for d in range(1,N):
        if a+(t-1)*d>N:break
        C.append([a+i*d for i in range(t)])
print("p cnf",N,len(C))
for c in C:print(*c,0)
