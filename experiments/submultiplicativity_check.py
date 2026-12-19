"""Phase VIII-D: check M_{a+b} <= M_a M_b and the pointwise consequence
pi_{a+b}(x) <= M_a * pi_b(x mod 3^b)  (a,b>=1, a+b<=10), c=1, floating point.
Derivation (paper): K(x,.)=one-level unrolling kernel with row sum pi_1(x mod 3); iterating b times the total weight
sum_y K_b(x,y) = pi_b(x mod 3^b) (induction using the level-b recursion), terminal law pi_a. Also Fekete numerics."""
import numpy as np, scipy.sparse as sp
def pi_of(a):
    n=3**a; u=pow(2,-1,n); x=np.arange(n)
    r=np.concatenate([x,x]); c=np.concatenate([(u*x)%n,(u*(3*x+1))%n])
    PT=sp.csr_matrix((np.full(2*n,0.5),(c,r)),shape=(n,n)); p=np.full(n,1.0/n)
    for _ in range(400):
        q=PT@p
        if np.abs(q-p).max()<1e-17: p=q;break
        p=q
    return p/p.sum()
P={a:pi_of(a) for a in range(1,11)}; M={a:P[a].max() for a in P}
bad=0; worst=0
for a in range(1,10):
    for b in range(1,11-a):
        pa=P[a+b]; pb=P[b][np.arange(3**(a+b))%(3**b)]
        r=(pa/np.where(pb>0,pb,1)).max()
        ok_pt=bool((pa<=M[a]*pb+1e-15).all()); ok=M[a+b]<=M[a]*M[b]*(1+1e-12)
        worst=max(worst,r/M[a]); bad+=(not ok_pt)+(not ok)
        if a+b<=6 or not ok: print("a=%d b=%d  M_{a+b}=%.5e  M_a M_b=%.5e  ratio=%.4f  pointwise_ok=%s  max pi_{a+b}/(pi_b)=%.5f vs M_a=%.5f"%(a,b,M[a+b],M[a]*M[b],M[a+b]/(M[a]*M[b]),ok_pt,r,M[a]))
print("violations:",bad)
print("M_a^(1/a):"," ".join("%d:%.5f"%(a,M[a]**(1/a)) for a in sorted(M)))
