"""Phase V checks: parity-word matrices, cycle closure, prime resonance, rotation, admissibility, zero sets.
Exact integer arithmetic. Generalised map: x even -> x/2 ; x odd -> (3x+b)/2, b odd."""
import itertools, math, random, sys
from sympy import factorint
def CD(w,b):
    C=0;n=0;k=0
    for a in w:            # letters applied in order; C_{w1}=3C+b*2^n, C_{w0}=C
        if a: C=3*C+b*2**n; k+=1
        n+=1
    return C,n,k
def C_closed(w,b):         # sum over odd positions j: b*3^{#odd after j}*2^{j-1}
    n=len(w); s=0
    for j,a in enumerate(w):
        if a: s+=b*3**sum(w[j+1:])*2**j
    return s
def matrix(w,b):
    M=[[1,0],[0,1]]
    for a in w:
        A=[[3,b],[0,2]] if a else [[1,0],[0,2]]
        M=[[sum(A[i][t]*M[t][j] for t in range(2)) for j in range(2)] for i in range(2)]
    return M
def realorbit(x,w,b):      # real integer dynamics; returns (ok, final) ok=False if parity mismatch
    for a in w:
        if (x%2)!=a: return False,None
        x=(3*x+b)//2 if a else x//2
    return True,x
# 1. recurrence = closed formula = matrix entry; worked example
assert CD([1,1,1,0,0],1)[0]==19 and matrix([1,1,1,0,0],1)==[[27,19],[0,32]]
for b in (1,-1,3,5):
    for n in range(0,13):
        for w in itertools.product((0,1),repeat=n):
            C,nn,k=CD(w,b); assert C==C_closed(w,b); M=matrix(w,b); assert M==[[3**k,C],[0,2**n]]
print("recurrence, closed form, matrix product agree (b=1,-1,3,5; n<=12)")
# 2. fixed-point criterion D|C  <=>  integer periodic point with that exact word (admissibility automatic)
for b in (1,-1,3):
    bad=0; found=0; tested=0
    for n in range(1,19):
        for w in itertools.product((0,1),repeat=n):
            C,_,k=CD(w,b); D=2**n-3**k; tested+=1
            if D==0: continue
            if C%D==0:
                x=C//D; ok,y=realorbit(x,w,b); found+=1
                if not(ok and y==x): bad+=1
            else:
                pass
    print(f"b={b}: words tested {tested}, D|C words {found}, failures of 'D|C => genuine cycle with this word': {bad}")
# converse: genuine integer periodic point with word w implies D|C (by definition) -- check on small x
for b in (1,-1,3):
    cnt=0
    for x in range(-60,61):
        y=x; w=[]
        for _ in range(40):
            a=y%2; w.append(a); y=(3*y+b)//2 if a else y//2
            if y==x:
                C,n,k=CD(w,b); D=2**n-3**k
                assert C==D*x; cnt+=1; break
    print(f"b={b}: {cnt} periodic points found among |x|<=60; each has D*x=C")
# 3. enumerate D|C words, group into cycles (primitive words, up to rotation)
def primitive(w):
    n=len(w); return all(w!=w[d:]+w[:d] for d in range(1,n) if n%d==0 and False) and all(not(n%d==0 and w==w[:d]*(n//d)) for d in range(1,n))
for b in (1,-1,3):
    cyc={}
    for n in range(1,23):
        for w in itertools.product((0,1),repeat=n):
            w=list(w)
            if not primitive(w): continue
            C,_,k=CD(w,b); D=2**n-3**k
            if D!=0 and C%D==0 and all(w<=w[d:]+w[:d] for d in range(n)):
                x=C//D
                orb=[];y=x
                for a in w: orb.append(y); y=(3*y+b)//2 if a else y//2
                cyc[tuple(w)]=sorted(orb)
    print(f"b={b}: primitive cycles (n<=22):",[(''.join(map(str,w)),o) for w,o in cyc.items()])
# 4. rotation invariance of divisibility test + exact relation
bad=0
for b in (1,-1,3):
  for n in range(1,15):
    for w in itertools.product((0,1),repeat=n):
        w=list(w); C,_,k=CD(w,b); D=2**n-3**k
        w2=w[1:]+w[:1]; C2,_,_=CD(w2,b)
        if w[0]==1: rel=(2*C2==3*C+b*D)
        else: rel=(2*C2==C)
        if not rel: bad+=1
        if D!=0 and math.gcd(D,6)==1 and ((C%D==0)!=(C2%D==0)): bad+=1
print("rotation relation / invariance failures:",bad)
# 5. prime resonance: p|D, p does not divide C  => nontrivial Jordan block mod p, no integer fixed point
import sympy
viol=0; ex=0
for n in range(2,19):
    for k in range(0,n+1):
        D=2**n-3**k
        if D==0: continue
        ps=[p for p in factorint(abs(D)) if p>3]
        assert all(p>3 for p in factorint(abs(D))) or n==0 or k==0 , (n,k)
for w in [[1,1,1,0,0]]:
    C,n,k=CD(w,1); print("11100: D=",2**n-3**k,"C=",C,"mod5 matrix",[[v%5 for v in r] for r in matrix(w,1)])
# D coprime to 6 whenever n>=1 and k>=1:
assert all(math.gcd(2**n-3**k,6)==1 for n in range(1,40) for k in range(1,40))
print("gcd(2^n-3^k,6)=1 for 1<=n,k<=39")
# 6. zero sets for fixed (n,k) with 2^n>3^k
def stats(n,k):
    D=2**n-3**k
    pe=[p**e for p,e in factorint(D).items()]
    pos=range(n); words=[]
    for S in itertools.combinations(pos,k):
        w=[0]*n
        for s in S: w[s]=1
        words.append(tuple(w))
    N=len(words); Cs={w:CD(w,1)[0] for w in words}
    out={'n':n,'k':k,'D':D,'N':N,'factors':sorted(pe)}
    zs={}
    for q in pe:
        Z={w for w in words if Cs[w]%q==0}; zs[q]=Z
    full={w for w in words if Cs[w]%D==0}
    out['zero_frac']={q:(len(Z)/N, 1/q) for q,Z in zs.items()}
    out['full_zero']=len(full); out['expected_if_uniform']=N/D
    # connected components in Johnson graph (swap one odd with one even position) of each zero set
    def comps(Z):
        Zs=set(Z); seen=set(); c=0
        for w in Zs:
            if w in seen: continue
            c+=1; st=[w]; seen.add(w)
            while st:
                u=st.pop()
                ones=[i for i in range(n) if u[i]]; zeros=[i for i in range(n) if not u[i]]
                for i in ones:
                    for j in zeros:
                        v=list(u); v[i]=0; v[j]=1; v=tuple(v)
                        if v in Zs and v not in seen: seen.add(v); st.append(v)
        return c
    out['components']={q:(len(Z),comps(Z)) for q,Z in zs.items() if len(Z)<=4000}
    return out
res=[]
for n in range(5,19):
    for k in range(1,n):
        if 2**n>3**k:
            res.append(stats(n,k))
sumfull=0
for r in res:
    sumfull+=r['full_zero']
print("fixed-weight windows analysed:",len(res),"; total words with D|C:",sumfull)
for r in res:
    if r['full_zero']>0 or (r['n'],r['k']) in [(12,7),(15,9),(18,11)]:
        print({kk:r[kk] for kk in ('n','k','D','N','full_zero','expected_if_uniform','factors')})
# aggregate comparison: observed vs uniform expectation for the largest windows
tot_obs=sum(r['full_zero'] for r in res); tot_exp=sum(r['expected_if_uniform'] for r in res)
print("sum observed",tot_obs,"sum uniform expectation",round(tot_exp,3))
# component statistics for single prime-power zero sets
import statistics
rows=[(r['n'],r['k'],q,s,c,r['zero_frac'][q][0],1/q) for r in res for q,(s,c) in r['components'].items() if s>=20 and q>=5]
print("single-prime-power zero sets with size>=20:",len(rows))
print("components / size (mean) =",round(statistics.mean(c/s for *_,q,s,c,f,e in [(a,b,q,s,c,f,e) for a,b,q,s,c,f,e in rows]),3))
print("observed density vs 1/q (mean ratio) =",round(statistics.mean(f/e for *_,f,e in rows),3))
random.seed(7)
# null: random relabelling of C-values (same multiset) -> components
def null_components(n,k,q,trials=20):
    words=[]
    for S in itertools.combinations(range(n),k):
        w=[0]*n
        for s in S:w[s]=1
        words.append(tuple(w))
    Cs=[CD(w,1)[0]%q for w in words]
    Z0=sum(1 for c in Cs if c==0)
    index={w:i for i,w in enumerate(words)}
    comps=[]
    for _ in range(trials):
        perm=list(range(len(words))); random.shuffle(perm)
        Zs={words[perm[i]] for i in range(Z0)}
        seen=set();c=0
        for w in Zs:
            if w in seen: continue
            c+=1;st=[w];seen.add(w)
            while st:
                u=st.pop()
                ones=[i for i in range(n) if u[i]];zeros=[i for i in range(n) if not u[i]]
                for i in ones:
                    for j in zeros:
                        v=list(u);v[i]=0;v[j]=1;v=tuple(v)
                        if v in Zs and v not in seen:seen.add(v);st.append(v)
        comps.append(c)
    return Z0,statistics.mean(comps)
for (n,k) in [(14,8),(16,9),(18,11)]:
    D=2**n-3**k; q=min(p**e for p,e in factorint(D).items() if p>3) if any(p>3 for p in factorint(D)) else None
    r=[x for x in res if x['n']==n and x['k']==k][0]
    if q in r['components']:
        z,cn=null_components(n,k,q)
        print(f"(n,k)=({n},{k}) q={q}: zero set size {r['components'][q][0]}, components observed {r['components'][q][1]}, random-subset null mean components {cn:.1f}")
