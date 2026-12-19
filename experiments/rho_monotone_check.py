"""Phase VIII-F: check F_{j+1}(lift w) <= lift(F_j w) pointwise for random positive w, j=2..5 (floating point),
and print the optimal-rate estimates rho_j (power iteration) to look for strict decrease."""
import numpy as np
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
rng=np.random.default_rng(1); rho={}
for j in range(2,7):
    n=3**j; F=Fop(j); F1=Fop(j+1); worst=-1
    for _ in range(20):
        w=np.where(np.arange(n)%3!=0,rng.uniform(0.1,1.0,n),0.0)
        lw=w[np.arange(3*n)%n]; lw=np.where(np.arange(3*n)%3!=0,lw,0.0)
        lhs=F1(lw); rhs=F(w)[np.arange(3*n)%n]
        m=np.arange(3*n)%3!=0; worst=max(worst,float((lhs[m]-rhs[m]).max()))
    w=np.where(np.arange(n)%3!=0,1.0,0.0)
    for _ in range(300): w=F(w); w/=w.max()
    rho[j]=(F(w)[w>0]/w[w>0]).max()
    print("j=%d  max over 20 random w of [F_{j+1}(lift w)-lift(F_j w)] = %.3e (<=0 expected)  rho_j~%.6f"%(j,worst,rho[j]))
print("rho_j decreasing:",all(rho[j+1]<rho[j] for j in range(2,6)))
