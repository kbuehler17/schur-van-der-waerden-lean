# v6 recheck: jswiergo table set p=53 (t=20), plus +2 scaled versions of his four sets
def count_bad(n,t,red):
    red=set(red); schur=sum(x+y in red for x in red for y in red if x<=y)
    ap=sum(red.isdisjoint(range(a,a+t*d,d)) for d in range(1,(n-1)//(t-1)+1) for a in range(1,n-(t-1)*d+1))
    return schur,ap
rows=[(20,23,{r for r in range(23) if 23/3<r<46/3}),(20,53,{3,4,10,15,22,23,31,39,50,51}),
      (21,59,{1,6,15,23,26,31,33,36,40,44,47,58}),(28,89,{1,10,13,24,28,30,32,36,39,50,53,57,59,61,65,76,79,88})]
for t,p,A in rows:
    n=p*(t-1); r=[x for x in range(1,n+1) if x%p in A]
    a=min(A); inv=pow(a,-1,p); B={(x*inv)%p for x in A}
    r2=[x for x in range(1,n+2) if x%p in B]
    print(t,p,'plain [%d]'%n,count_bad(n,t,r),'scaled [%d]'%(n+1),count_bad(n+1,t,r2))
