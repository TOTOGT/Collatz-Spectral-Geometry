"""Phase VIII-E: check F_j^k 1 <= pi_k(x mod 3^k) (k<=j) and rho_j <= M_j^(1/j), c=1, floating point.
F_j as in restriction_rates.py (class-level max-plus operator, infinite series via period 2*3^(j-1))."""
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
def Fop(j):
    n=3**j; n1=n//3; per=2*n1; W=np.zeros((n,n1))
    for s in range(n):
        if s%3==0: continue
        for k in range(per):
            if (pow(2,k,3)*s)%3==2:
                W[s,((pow(2,k+1,n)*s-1)//3)%n1]+=2.0**(-k-1)/(1-2.0**(-per))
    lifts=[[c+n1*t for t in range(3) if (c+n1*t)%3] for c in range(n1)]
    def F(v):
        g=np.array([max([v[s] for s in L],default=0.0) for L in lifts]); return W@g
    return F
M={a:pi_of(a).max() for a in range(1,9)}
for j in range(2,8):
    n=3**j; F=Fop(j); one=np.array([1.0 if s%3 else 0.0 for s in range(n)]); v=one; ok=True; L=[]
    for k in range(1,j+1):
        v=F(v); pk=pi_of(k)[np.arange(n)%(3**k)]; ok&=bool((v<=pk+1e-12).all()); L.append(float(np.abs(v-pk).max()))
    # optimal-ish rho_j by power iteration on normalised iterates
    w=one.copy()
    for _ in range(300):
        w=F(w); w/=w.max()
    rho=(F(w)[w>0]/w[w>0]).max()
    print("j=%d  F^k 1 <= pi_k(.mod 3^k) for k=1..j: %s (max |diff| %.2e)  |  rho_j~%.6f <= M_j^(1/j)=%.6f : %s  lambda<=rho_j: M_10^(1/10)=%.4f"%(j,ok,max(L),rho,M[j]**(1/j),rho<=M[j]**(1/j)+1e-12,0.51928))
