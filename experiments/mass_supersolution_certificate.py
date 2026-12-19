"""EXACT (fractions) certificate: class-level supersolution for the stationary-mass recursion.
Claim checked for each j: F(u)<=rho*u on unit classes mod 3^j with exact weights, and pi_j <= c*u exactly.
Then (by the derivation in the SLU record, not machine-checked) M_a <= c*max(u)*rho^(a-j) for all a>=j.
Exact arithmetic for the certificate; the derivation of F and the monotone-induction step are paper arguments."""
from fractions import Fraction as F
import numpy as np, scipy.sparse as sp, sys
sys.path.insert(0,'experiments')
def exact_pi(n):
    u=pow(2,-1,n); A=[[F(0)]*n for _ in range(n)]
    for x in range(n):
        for t in ((u*x)%n,(u*(3*x+1))%n): A[t][x]+=F(1,2)
    M=[[A[i][j]-(1 if i==j else 0) for j in range(n)] for i in range(n)]; M[-1]=[F(1)]*n; b=[F(0)]*(n-1)+[F(1)]
    for c in range(n):
        p=next(r for r in range(c,n) if M[r][c]!=0); M[c],M[p]=M[p],M[c]; b[c],b[p]=b[p],b[c]
        pv=M[c][c]; M[c]=[v/pv for v in M[c]]; b[c]/=pv
        for r in range(n):
            if r!=c and M[r][c]!=0:
                f=M[r][c]; M[r]=[M[r][k]-f*M[c][k] for k in range(n)]; b[r]-=f*b[c]
    return b
def build(j):
    n=3**j; n1=3**(j-1); per=2*n1; Wd={}
    den=1-F(1,2**per)
    for s in range(n):
        if s%3==0: continue
        for k in range(per):
            if (pow(2,k,3)*s)%3==2:
                c=((pow(2,k+1,n)*s-1)//3)%n1
                Wd[(s,c)]=Wd.get((s,c),F(0))+F(1,2**(k+1))/den
    lifts=[[c+n1*t for t in range(3) if (c+n1*t)%3] for c in range(n1)]
    return n,n1,Wd,lifts
def Fmap(u,n,n1,Wd,lifts):
    g=[max([u[s] for s in L],default=F(0)) for L in lifts]
    out=[F(0)]*n
    for (s,c),w in Wd.items(): out[s]+=w*g[c]
    return out
def cert(j,rho):
    n,n1,Wd,lifts=build(j); pj=exact_pi(n)
    # float eigenvector by iteration
    u=[F(1) if s%3 else F(0) for s in range(n)]
    for _ in range(300):
        u=Fmap(u,n,n1,Wd,lifts); m=max(u); u=[(x/m).limit_denominator(10**9) for x in u]
    ok=all(f<=rho*x for f,x in zip(Fmap(u,n,n1,Wd,lifts),u))
    c=max(pj[s]/u[s] for s in range(n) if s%3)
    return ok,c,max(u),pj
for j,rho in ((2,F(53,100)),(3,F(52,100)),(4,F(51,100))):
    ok,c,mu,pj=cert(j,rho)
    print("j=%d rho=%s supersolution F(u)<=rho*u exact: %s ; pi_j<=c*u with c=%s (%.6g)"%(j,rho,ok,c if c.denominator<10**12 else "big",float(c)))
    if ok: print("   => M_a <= %.6g * %s^(a-%d) for all a>=%d  (C = c*max u)"%(float(c*mu),rho,j,j))
