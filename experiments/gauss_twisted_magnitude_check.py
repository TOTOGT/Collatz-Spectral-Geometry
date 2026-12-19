"""Exact-formula test (floating point, tol 1e-8) of |G_j(theta,n)|^2 = 3^(2j-f) if v_3(n)=j-f else 0, for every character theta of (Z/3^j)^* with conductor 3^f, 1<=f<=j,
every integer n in a full period (n mod 3^j; the sum depends only on n mod 3^j), j<=5. Not a proof."""
import numpy as np
def e(x): return np.exp(2j*np.pi*x)
tot=bad=0
for j in range(1,6):
    M=3**j; ph=2*3**(j-1); ind={}; v=1
    for k in range(ph): ind[v]=k; v=(v*2)%M
    units=[r for r in range(M) if r%3]
    for t in range(ph):
        th=lambda r: e(t*ind[r%M]/ph)
        f=0
        for ff in range(0,j+1):
            if all(abs(th(r)-1)<1e-9 for r in units if (r-1)%(3**ff)==0): f=ff; break
        if f==0: continue
        for n in range(M):
            G=sum(th(r)*e(r*n/M) for r in units)
            if n%M==0: pred=0
            else:
                vn=0; m=n
                while m%3==0: m//=3; vn+=1
                pred=3**(2*j-f) if vn==j-f else 0
            tot+=1
            if abs(abs(G)**2-pred)>1e-7*max(1,pred): bad+=1; print("MISMATCH",j,t,f,n,abs(G)**2,pred)
print("sums checked",tot,"mismatches",bad)
