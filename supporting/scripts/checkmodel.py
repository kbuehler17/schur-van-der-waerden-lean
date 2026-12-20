import sys
# independent check: red (var true) has no x+y=z (x=y allowed), blue has no t-term AP
f,t=sys.argv[1],int(sys.argv[2]); lits=[int(x) for l in open(f) if l.startswith('v') for x in l.split()[1:]]
red={l for l in lits if l>0}; N=max(abs(l) for l in lits if l)
blue=set(range(1,N+1))-red
bad=sum(1 for x in red for y in red if x<=y and x+y in red)
ap=sum(1 for a in blue for d in range(1,N) if a+(t-1)*d<=N and all(a+i*d in blue for i in range(t)))
print(f,"N=",N,"red",len(red),"schur",bad,"blueAP",ap)
