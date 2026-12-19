"""Phase VIII-B item 5: class-level max-plus recursion for M_a.
For x in class s mod 3^j (unit), pi_a(x)=sum_k 2^{-k-1}[2^k x=2 mod 3] pi_{a-1}(w_k), w_k=(2^{k+1}x-1)/3 mod 3^{a-1}
(w_k mod 3^{j-1} depends only on s). With m_a(s)=max_{x=s mod 3^j} pi_a(x) and g(c)=max over unit lifts s' of c to level j,
m_a(s) <= sum_c W[s,c] g_{a-1}(c) =: F(m_{a-1})(s), a>=j+1, start m_j=pi_j.  Growth rate rho_j of F bounds M_a ~ rho_j^a.
Floating point exploration, not a proof; j=2 should reproduce 40/63, j=1 gives 2/3."""
import numpy as np, scipy.sparse as sp
def pi_of(a):
    n=3**a; u=pow(2,-1,n); x=np.arange(n)
    r=np.concatenate([x,x]); c=np.concatenate([(u*x)%n,(u*(3*x+1))%n])
    PT=sp.csr_matrix((np.full(2*n,0.5),(c,r)),shape=(n,n)); p=np.full(n,1.0/n)
    for _ in range(400):
        q=PT@p
        if np.abs(q-p).max()<1e-17: p=q;break
        p=q
    return p/p.sum(),u
def rate(j,iters=60):
    n=3**j; units=[s for s in range(n) if s%3]; per=2*3**(j-1); n1=3**(j-1)
    W=np.zeros((n,n1)); inv3=None
    for s in units:
        for k in range(per):
            if (pow(2,k,3)*s)%3==2:
                t=pow(2,k+1,3**j)*s-1
                assert t%3==0
                W[s,(t//3)%n1]+=2.0**(-k-1)/(1-2.0**(-per))
    lifts=[[c+n1*t for t in range(3) if (c+n1*t)%3] for c in range(n1)]
    p,_=pi_of(j); v=p.copy(); out=[]
    for it in range(iters):
        g=np.array([max([v[s] for s in L],default=0.0) for L in lifts])
        nv=W@g; out.append(nv.max()/v.max()); v=nv
        if it>0: v=v/v.max()
    return out[-1], W.sum(axis=1).max()
if __name__=="__main__":
    for j in range(2,8):
        r,ws=rate(j); print("j=%d  growth rate rho_j=%.6f  (max row weight %.6f)"%(j,r,ws))

def bound_sequence(j,amax):
    """Unnormalised iterate max F^{a-j}(pi_j) for a=j..amax: certified-by-derivation upper bounds on M_a."""
    n=3**j; per=2*3**(j-1); n1=3**(j-1)
    W=np.zeros((n,n1))
    for s in range(n):
        if s%3==0: continue
        for k in range(per):
            if (pow(2,k,3)*s)%3==2:
                W[s,((pow(2,k+1,3**j)*s-1)//3)%n1]+=2.0**(-k-1)/(1-2.0**(-per))
    lifts=[[c+n1*t for t in range(3) if (c+n1*t)%3] for c in range(n1)]
    v=pi_of(j)[0]; seq={j:v.max()}
    for a in range(j+1,amax+1):
        g=np.array([max([v[s] for s in L],default=0.0) for L in lifts]); v=W@g; seq[a]=v.max()
    return seq
def check(js=(2,3,4),amax=10):
    true={a:pi_of(a)[0].max() for a in range(2,amax+1)}
    for j in js:
        sq=bound_sequence(j,amax)
        print("j=%d"%j," ".join("a=%d:B/M=%.4f"%(a,sq[a]/true[a]) for a in sorted(sq)), "  valid(B>=M):",all(sq[a]>=true[a]*(1-1e-9) for a in sq))
if __name__=="__main__": check()
