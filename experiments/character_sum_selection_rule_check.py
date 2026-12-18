"""Direct check (complex floating point, tol 1e-8) of the character-sum selection rule, independent of Q:
 S_j(theta,c)=sum_{u unit mod 3^j} theta(u) e(cu/3^j), theta of conductor 3^r (r=0 trivial), b=v_3(c), d=j-b.
 Rule: S=0 unless (theta trivial and j<=b+1) or (r>=1 and r=d); for j<=b: S=phi(3^j) if theta trivial else 0; j=b+1,theta trivial: S=-3^{j-1};
       r=d>=1: |S| = (phi(3^j)/phi(3^d)) * 3^{d/2}.
 Also: primitive Gauss sums |G(1)|=sqrt(N), G(t)=0 for 3|t, and G(t)=conj(chi)(t)G(1) for units t (moduli 3^d, d<=5)."""
import numpy as np
def e(x): return np.exp(2j*np.pi*x)
phi=lambda j: 2*3**(j-1)
def logs(j):
    M=3**j; d={}; v=1
    for k in range(phi(j)): d[v]=k; v=(v*2)%M
    return d
def cond(t,j):
    t%=phi(j)
    if t==0: return 0
    f=1
    while (t*phi(f))%phi(j)!=0: f+=1
    return f
bad=0; n=0
for j in range(1,6):
    L=logs(j); M=3**j
    for t in range(phi(j)):
        r=cond(t,j)
        for c in sorted({0,3**j,1,2,3,6,9,18,27,54,81,162,243,5,-3,-9,-27}|set(range(0,40))):
            b=10**6 if c%M==0 else next(v for v in range(j+1) if c%(3**(v+1))!=0)
            S=sum(e(t*L[u]/phi(j))*e(c*u/M) for u in range(M) if u%3)
            d=j-b
            if j<=b: exp=phi(j) if t==0 else 0; ok=abs(S-exp)<1e-8
            elif r==0: exp=-3**(j-1) if d==1 else 0; ok=abs(S-exp)<1e-8
            elif r==d: ok=abs(abs(S)-phi(j)/phi(d)*3**(d/2))<1e-7
            else: ok=abs(S)<1e-8
            n+=1; bad+=(not ok)
            if not ok: print("MISMATCH",j,t,r,c,b,S)
print("selection-rule sums checked:",n,"mismatches:",bad)
for d in range(1,6):
    N=3**d; L=logs(d); prim=[t for t in range(phi(d)) if cond(t,d)==d]
    worst=0
    for t0 in prim:
        G=lambda s: sum(e(t0*L[u]/phi(d))*e(s*u/N) for u in range(N) if u%3)
        g1=G(1); worst=max(worst,abs(abs(g1)-np.sqrt(N)))
        for s in range(N):
            if s%3==0: worst=max(worst,abs(G(s)))
            else: worst=max(worst,abs(G(s)-np.conj(e(t0*L[s%N]/phi(d)))*g1))
    print(f"d={d}: primitive characters {len(prim)}, worst deviation from |G(1)|=sqrt(N), G(3t)=0, G(t)=conj(chi)(t)G(1): {worst:.2e}")
