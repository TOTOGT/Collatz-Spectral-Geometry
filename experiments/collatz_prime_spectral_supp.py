"""Supplement 2026-12-19: (C') eigenvalue multisets for several additive constants with proper greedy matching; (D') centred directed evolution P^n u - mu(u) of the survivor-bias field and its sign structure against the symmetrised-heat lowest mode."""
import numpy as np
from fractions import Fraction as F
from terminal_residue_scaleL_lib import run
def Pmat(m,c=1):
    M=np.zeros((m,m)); i2=pow(2,-1,m)
    for x in range(m): M[x,(i2*x)%m]+=.5; M[x,(i2*(3*x+c))%m]+=.5
    return M
def match(A,B):
    rem=list(B); err=0
    for e in A:
        k=int(np.argmin([abs(e-r) for r in rem])); err=max(err,abs(e-rem[k])); rem.pop(k)
    return err
print("=== C'. multiset difference of spectra of P_c versus c=1 on Z/3^a (greedy matching)")
for a in (2,3,4):
    m=3**a; E1=np.linalg.eigvals(Pmat(m,1))
    print(" a=%d "%a+" ".join("c=%d:%.1e"%(c,match(np.linalg.eigvals(Pmat(m,c)),E1)) for c in (-1,2,3,5,6,7,9,-4)))
def field_(L,a):
    S,A,m=run(L,a); N=sum(sum(v) for v in S.values()); u=[F(0)]*m
    for k in S:
        sk=sum(S[k]); ak=sum(A[k])
        for r in range(m): u[r]+=F(S[k][r],N)-F(sk,N)*F(A[k][r],ak)
    return np.array([float(t) for t in u]),m
def comps(sgn,m):
    i2=pow(2,-1,m); par=list(range(m))
    def fd(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for x in range(m):
        for y in ((i2*x)%m,(i2*(3*x+1))%m):
            if sgn[x]!=0 and sgn[x]==sgn[y]: par[fd(x)]=fd(y)
    cs={}
    for x in range(m):
        if sgn[x]!=0: cs.setdefault(fd(x),sgn[x])
    return sum(1 for s in cs.values() if s>0),sum(1 for s in cs.values() if s<0)
print("=== D'. centred directed evolution, L=200, field u as in the nodal notes")
for a in (2,3,4):
    u,m=field_(200,a); M=Pmat(m); wl,Ul=np.linalg.eig(M.T); k=np.argmin(abs(wl-1)); mu=np.real(Ul[:,k]); mu/=mu.sum(); mean=mu@u
    # symmetrised heat lowest nonconstant eigenvector
    W=np.zeros((m,m)); i2=pow(2,-1,m)
    for x in range(m):
        for y in ((i2*x)%m,(i2*(3*x+1))%m): W[x,y]+=.5; W[y,x]+=.5
    d=W.sum(1); Lp=np.diag(d)-W; ev,V=np.linalg.eigh(Lp); psi=V[:,1]
    out=[]; r=u.copy()
    for n in range(1,41):
        r=M@r
        if n in (1,2,4,8,16,24,32,40):
            c=r-mean; sg=np.sign(np.where(abs(c)>1e-12,c,0)); pc,nc=comps(sg,m)
            agree=max(np.mean(np.sign(c)==np.sign(psi)),np.mean(np.sign(c)==-np.sign(psi)))
            out.append("n=%d 2^n|c|=%.3g comps=(%d,%d) agree-with-heat-mode=%.2f"%(n,2**n*np.linalg.norm(c),pc,nc,agree))
    print(" a=%d  mu(u)=%.4g (uniform mean is 0); "%(a,mean)+"; ".join(out),flush=True)
