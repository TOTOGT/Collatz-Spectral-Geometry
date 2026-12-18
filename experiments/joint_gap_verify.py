"""Verification of the joint terminal-gap theorem.
Words: positions 1..L, odd=1. Slope test: 43*k_i > 27*i for every prefix i>=1. s=43k-27L.
Blocks from the end: word = v 1 0^{e_{a-1}} ... 1 0^{e_1} 1 0^{e_0};  D_j = j + sum_{i<j} e_i.
Claim: Pr(e_0..e_{a-1} | L,k,S) = A(L-D_a,k-a)/A(L,k) * prod_{j=1}^{a} [s-43j+27D_j>0], with the empty prefix (L-D_a=0, k=a) the exception (slack 0 allowed, A(0,0)=1)."""
import itertools
def Atab(N):
    A=[dict() for _ in range(N+1)]; A[0][0]=1
    for n in range(N):
        for j,v in A[n].items():
            for j2 in (j,j+1):
                if 43*j2>27*(n+1): A[n+1][j2]=A[n+1].get(j2,0)+v
    return A
A=Atab(22)
def gaps(w):
    L=len(w); od=[i for i,b in enumerate(w) if b]
    es=[]; prev=L
    for t in reversed(od): es.append(prev-1-t); prev=t
    return es   # e_0, e_1, ...
tot=0; bad=0; empty_cases=0
for L in range(2,19):
    for k in range(1,L+1):
        if 43*k<=27*L: continue
        s=43*k-27*L
        cnt={}
        n=0
        for w in itertools.product((0,1),repeat=L):
            if sum(w)!=k: continue
            kk=0; ok=True
            for i,b in enumerate(w,1):
                kk+=b
                if not 43*kk>27*i: ok=False;break
            if not ok: continue
            n+=1
            es=gaps(w)
            for a in (1,2,3):
                if len(es)>=a: cnt[(a,tuple(es[:a]))]=cnt.get((a,tuple(es[:a])),0)+1
        assert n==A[L].get(k,0)
        for a in (1,2,3):
            if k<a: continue
            # enumerate all gap tuples with D_a<=L
            def rec(pref,D):
                for e in range(0,L-D):
                    e2=pref+(e,); D2=D+1+e
                    if D2>L: break
                    if len(e2)==a:
                        ind=all(s-43*j+27*(j+sum(e2[:j]))>0 for j in range(1,a+1))
                        Dj=D2; pre=L-Dj; kp=k-a
                        val=A[pre].get(kp,0)
                        if pre==0 and kp==0: val=1; ind=all(s-43*j+27*(j+sum(e2[:j]))>0 for j in range(1,a)) # empty-prefix exception: j=a slack is 0 and allowed
                        pred=val if ind else 0
                        real=cnt.get((a,e2),0)
                        # tuples whose last odd-gap structure needs >=a odds: ok (k>=a)
                        yield pred,real,e2
                    else:
                        yield from rec(e2,D2)
            for pred,real,e2 in rec((),0):
                tot+=1
                if pred!=real: bad+=1; 
                if pred!=real and bad<6: print("MISMATCH",L,k,a,e2,pred,real)
print("joint theorem vs brute force (L<=18, k feasible, a=1,2,3): %d (L,k,a,gaps) cases, mismatches %d"%(tot,bad))
# does the empty-prefix exception matter? count cases with prefix empty and positive count
emp=0
for L in range(2,19):
    for k in range(1,min(L,3)+1):
        if 43*k>27*L: emp+=1
print("feasible (L,k<=3) pairs where the all-odd-start word v=empty occurs:",emp)
