"""Corroboration beyond resolution 4: ranks of g(Q)^k modulo primes p (float64 BLAS matmul, exact because entries < 2^20 and N<=729: sums < 2^53).
rank_p <= rank_Q, hence dim ker_p >= dim ker_Q: the observed kernel dimensions are UPPER bounds for the true ones, so a match with the predicted pattern is
corroboration, not proof. Predicted: for levels i=0..a-1, factors Phi_{3^i}, Phi_{2*3^i} have one block of size max(1,min(v3(c)+1,a)-i), others size 1."""
import sys, numpy as np
from sympy import cyclotomic_poly, Poly, symbols, divisors
X=symbols('x')
def Qmat(a,c,p):
    N=3**a; u=pow(2,-1,N); M=np.zeros((N,N)); 
    for x in range(N): M[x,(u*x)%N]+=1; M[x,(u*(3*x+c))%N]+=1
    return M
def mmod(A,B,p): return np.mod(A@B,p)
def rank_mod(M,p):
    A=np.mod(M,p).astype(np.int64); n,m=A.shape; r=0
    for col in range(m):
        piv=np.nonzero(A[r:,col])[0]
        if piv.size==0: continue
        i=r+piv[0]
        if i!=r: A[[r,i]]=A[[i,r]]
        inv=pow(int(A[r,col]),-1,p); A[r]=(A[r]*inv)%p
        rows=np.nonzero(A[:,col])[0]; rows=rows[rows!=r]
        if rows.size: A[rows]=(A[rows]-np.outer(A[rows,col],A[r]))%p
        r+=1
        if r==n: break
    return r
def v3(c,a):
    if c%(3**a)==0: return a
    v=0
    while c%3==0: c//=3; v+=1
    return v
def check(a,c,p):
    N=3**a; Q=Qmat(a,c,p); I=np.eye(N); L=2*3**(a-1); v=v3(c,a); m=min(v+1,a); bad=0; tot=0
    for i in range(a):
        for d in sorted({3**i,2*3**i}):
            P=Poly(cyclotomic_poly(d,X),X); co=[int(t)%p for t in P.all_coeffs()]
            G=np.zeros((N,N))
            for cf in co: G=np.mod(mmod(G,Q,p)+cf*I,p)
            mult=a-i                         # multiplicity of Phi_d
            s=max(1,m-i); dim=P.degree()
            pred=[0]; sizes=[s]+[1]*(mult-s)
            kmax=max(sizes)
            Gk=I
            for k in range(1,kmax+2):
                Gk=mmod(Gk,G,p); nk=N-rank_mod(Gk,p)
                predk=dim*sum(min(z,k) for z in sizes)
                tot+=1
                if nk!=predk: bad+=1; print("DIFF a=%d c=%d d=%d k=%d  dimker_p=%d predicted=%d"%(a,c,d,k,nk,predk))
    return tot,bad
if __name__=="__main__":
    for a,cs in ((5,(1,3,9,27,81,0)),(6,(1,3,9,27,81,243))):
        for c in cs:
            for p in (1048573,1048571):
                t,b=check(a,c,p); print(f"a={a} c={c} p={p}: kernel-dimension comparisons {t}, differences {b}",flush=True)
