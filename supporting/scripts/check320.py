import sys
# Independent check of a colouring file with lines "i R" / "i B": no red x+y=z (x=y allowed), no blue t-term AP.
f=sys.argv[1]; t=int(sys.argv[2]) if len(sys.argv)>2 else 12
col={int(a):c for a,c in (l.split() for l in open(f) if l.strip())}
N=max(col); assert sorted(col)==list(range(1,N+1))
red={i for i in col if col[i]=='R'}; blue=set(col)-red
s=sum(1 for x in red for y in red if x<=y and x+y in red)
ap=sum(1 for a in blue for d in range(1,N) if a+(t-1)*d<=N and all(a+i*d in blue for i in range(t)))
print(f"N={N} red={len(red)} blue={len(blue)} red_schur={s} blue_{t}AP={ap}", "OK" if s==0 and ap==0 else "FAIL")
