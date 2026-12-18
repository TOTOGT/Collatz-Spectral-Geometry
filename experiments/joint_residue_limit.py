"""a=2,3 terminal-residue TV: exact finite-L via the joint terminal-gap theorem vs the L->inf h-transform prediction.
c = sum_{i<a} 3^i 2^{-D_{i+1}} mod 3^a, D_j=j+sum_{i<j} e_i.  Survivor-weighted, k-matched TV.  Emax=34 per gap (tail mass <1e-14)."""
import numpy as np, itertools, sys
from math import comb
p=27/43; q=16/43; Emax=34
h=np.load("h_limit.npy")
def Arows(Lmax):
    rows=[{0:1}]
    for n in range(Lmax):
        pr=rows[-1]; r={}
        for j,v in pr.items():
            for j2 in (j,j+1):
                if 43*j2>27*(n+1): r[j2]=r.get(j2,0)+v
        rows.append(r)
    return rows
def cvals(a):
    m=3**a; inv2=(m+1)//2
    es=np.arange(Emax+1)
    grids=np.meshgrid(*([es]*a),indexing='ij'); E=[g.ravel() for g in grids]   # E[0]=e_0 ...
    D=[]; acc=np.zeros_like(E[0])
    for j in range(1,a+1):
        acc=acc+1+E[j-1]; D.append(acc.copy())  # D_j
    c=np.zeros_like(E[0])
    for i in range(a):
        c=(c+3**i*np.array([pow(inv2,int(x),m) for x in range(0,int(D[-1].max())+1)])[D[i]])%m
    return E,D,c,m
def exact_tv(A,L,a,E,D,c,m,kspan=36):
    kmin=27*L//43+1; tot=sum(A[L].values()); num=0.0; wsum=0.0
    for k in range(kmin,kmin+kspan):
        if k not in A[L] or k<a: continue
        s=43*k-27*L; Aa=A[L][k]; w=Aa/tot
        PS=np.zeros(m); PA=np.zeros(m); Ck=comb(L,k)
        Da=D[-1]
        for idx in range(len(Da)):
            d=int(Da[idx]); pre=L-d
            if pre<0: continue
            kp=k-a
            ok=all(s-43*j+27*int(D[j-1][idx])>0 for j in range(1,a+1)) or (pre==0 and kp==0 and all(s-43*j+27*int(D[j-1][idx])>0 for j in range(1,a)))
            if ok:
                v=A[pre].get(kp,0)
                if v: PS[c[idx]]+=v/Aa
            PA[c[idx]]+=comb(pre,kp)/Ck if kp<=pre else 0.0
        num+=w*0.5*np.abs(PS-PA).sum(); wsum+=w
    return num/wsum
def limit_tv(s0,a,E,D,c,m):
    G=np.ones(len(c))
    for i in range(a): G=G*p*q**E[i]
    num=0.0; wsum=0.0
    for mm in range(0,40):
        s=s0+43*mm
        sig=[s+27*np.sum([E[t] for t in range(j)],axis=0)-16*j for j in range(a+1)]  # sigma_j = s + sum_{t<j}(27e_t-16)
        ok=np.ones(len(c),bool)
        for j in range(1,a+1): ok&=sig[j]>0
        hs=h[np.clip(sig[a],0,len(h)-1)]/h[s]
        PS=np.bincount(c,weights=np.where(ok,G*hs,0.0),minlength=m)
        PA=np.bincount(c,weights=G,minlength=m)
        w=h[s]*(16/27)**mm
        num+=w*0.5*np.abs(PS-PA).sum(); wsum+=w
    return num/wsum
if __name__=="__main__":
    Ls=[460,1300]; A=Arows(max(Ls))
    for a in (2,3):
        E,D,c,m=cvals(a)
        for L in Ls:
            s0=43*(27*L//43+1)-27*L
            print("a=%d L=%d s0=%d : exact (joint theorem) k-matched TV = %.5f   L->inf h-transform prediction for class = %.5f"%(a,L,s0,exact_tv(A,L,a,E,D,c,m),limit_tv(s0,a,E,D,c,m)),flush=True)
    print("(earlier independent DP at L=460: a=2 0.1223, a=3 0.1551)")
