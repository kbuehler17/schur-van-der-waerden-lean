# direct check: colouring of [N], red iff n mod p in A; count red Schur (x=y allowed), blue t-APs
def check(N,t,red):
    R=set(red); s=0
    for x in R:
        for y in R:
            if x<=y and x+y<=N and (x+y) in R: s+=1
    b=0
    for a in range(1,N+1):
        if a in R: continue
        for d in range(1,(N-a)//(t-1)+1):
            if all((a+i*d) not in R for i in range(t)): b+=1; break
    return s,b
def per(N,p,A): return [n for n in range(1,N+1) if n%p in A]
rows=[(20,23,set(r for r in range(23) if 23/3<r<46/3)),
      (21,59,{1,6,15,23,26,31,33,36,40,44,47,58}),
      (15,41,{3,7,11,12,13,28,29,30,34,38}),
      (28,89,{1,10,13,24,28,30,32,36,39,50,53,57,59,61,65,76,79,88})]
for t,p,A in rows:
    N=p*(t-1)
    print(t,p,N,check(N,t,per(N,p,A)), "N+1:",check(N+1,t,per(N+1,p,A)))
R349=[int(x) for x in "4 10 17 25 28 30 33 39 41 46 48 54 57 59 62 68 70 75 77 83 86 88 91 97 99 104 106 112 115 117 120 126 128 133 135 141 144 146 149 155 157 162 164 170 173 175 178 184 186 191 193 199 202 204 207 213 215 220 222 228 231 233 236 242 244 249 251 257 260 262 265 271 273 278 280 286 289 291 294 300 302 307 309 315 320 323 331 338".split()]
print("jswiergo 349:",len(R349),check(349,13,R349))
