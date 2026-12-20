from math import gcd
from itertools import combinations
def sumfree(A,m):
    S=set(A); return all((a+b)%m not in S for a in A for b in A)
def g(A,m):
    S=set(A); best=0
    for d in range(1,m):
        for a in range(m):
            r=0
            while r<m and (a+r*d)%m not in S: r+=1
            best=max(best,r)
    return best
A229=[1,11,50,59,72,74,79,81,84,102,104,125,127,145,147,157,167,170,172,179,191,194,203,212,218,225]
print("A229 sumfree",sumfree(A229,229),"g",g(A229,229))
# middle third, odd m
bad=[]
for m in range(3,152,2):
    I=[r for r in range(m) if 3*r>m and 3*r<2*m]+([2*m//3] if m%3==0 else [])
    I=sorted(set(I))
    ok=sumfree(I,m) and g(I,m)==m-len(I) and m-len(I)+1==-(-(2*m+2)//3) and gcd((m-1)//2,m)==1 and ((m-1)//2 in I or m==3)
    if not ok: bad.append(m)
print("middle third failures m<=151:",bad)
# M1743 exhaustive for m=9,15,21: every suitable A (some t<=m) contains a unit
def suitable(A,m):
    return sumfree(A,m) and len(A)>0
for m in (9,15,21):
    units={u for u in range(m) if gcd(u,m)==1}
    cnt=0;viol=0
    for mask in range(1,1<<m):
        A=[i for i in range(m) if mask>>i&1]
        if 0 in A: continue
        if not sumfree(A,m): continue
        if units & set(A): continue
        # no unit: check g(A)<m (i.e., suitable for some t): every step-d cycle meets A
        S=set(A); fine=True
        for d in range(1,m):
            for a in range(m):
                if all((a+i*d)%m not in S for i in range(m)): fine=False;break
            if not fine: break
        cnt+=1
        if fine: viol+=1
    print(m,"unitless sumfree sets",cnt,"suitable among them",viol)
