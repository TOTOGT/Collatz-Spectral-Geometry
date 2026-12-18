"""Cyclotomic (rational) Jordan decomposition of the integer matrix Q on Z/3^a: (Qf)(x)=f(u x)+f(u(3x+c)), u=2^{-1}.
For each factor g of the char polynomial that is irreducible over Q (x-2 and the cyclotomic polynomials Phi_d, d | 2*3^(a-1)):
  n_k = dim ker g(Q)^k (exact integer rank, Bareiss), number of g-blocks of size >= k  =  (n_k - n_{k-1}) / deg g.
Exact arithmetic. a<=4. Reports: multiplicity and block-size multiset per factor, per c."""
import sys, sympy
from sympy import cyclotomic_poly, Poly, symbols, divisors
X=symbols('x')
def Qmat(a,c):
    N=3**a; u=pow(2,-1,N); M=[[0]*N for _ in range(N)]
    for x in range(N):
        M[x][(u*x)%N]+=1; M[x][(u*(3*x+c))%N]+=1
    return M
def mm(A,B):
    n=len(A); Bt=list(zip(*B))
    return [[sum(r*s for r,s in zip(row,col) if r and s) for col in Bt] for row in A]
def madd(A,B,s=1): return [[x+s*y for x,y in zip(r,t)] for r,t in zip(A,B)]
def mscal(A,s): return [[x*s for x in r] for r in A]
def ident(n): return [[int(i==j) for j in range(n)] for i in range(n)]
def poly_at(coeffs,Q,I):   # coeffs high->low, Horner
    R=[[0]*len(Q) for _ in Q]
    for cf in coeffs:
        R=madd(mm(R,Q),mscal(I,int(cf)))
    return R
def rank(M):
    A=[r[:] for r in M]; n=len(A); m=len(A[0]); rk=0; prev=1
    for col in range(m):
        piv=None
        for i in range(rk,n):
            if A[i][col]!=0: piv=i;break
        if piv is None: continue
        A[rk],A[piv]=A[piv],A[rk]
        for i in range(rk+1,n):
            for j in range(col+1,m):
                A[i][j]=(A[i][j]*A[rk][col]-A[rk][j]*A[i][col])//prev
            A[i][col]=0
        prev=A[rk][col]; rk+=1
        if rk==n: break
    return rk
def analyse(a,c):
    N=3**a; Q=Qmat(a,c); I=ident(N); L=2*3**(a-1)
    factors=[("x-2",Poly(X-2,X))]+[(f"Phi_{d}",Poly(cyclotomic_poly(d,X),X)) for d in divisors(L)]
    out={}; tot=0
    for name,P in factors:
        deg=P.degree(); G=poly_at(P.all_coeffs(),Q,I)
        dims=[0]; Gk=I
        for k in range(1,N+1):
            Gk=mm(Gk,G); nk=N-rank(Gk); dims.append(nk)
            if k>=2 and dims[-1]==dims[-2]: break
        total=dims[-1]; assert total%deg==0
        mult=total//deg
        ge=[ (dims[k]-dims[k-1])//deg for k in range(1,len(dims)) ]   # blocks of size >=k
        sizes=[]
        for k in range(len(ge)):
            nxt=ge[k+1] if k+1<len(ge) else 0
            sizes+= [k+1]*(ge[k]-nxt)
        out[name]=(mult,sorted(sizes,reverse=True)); tot+=total
    assert tot==N, (tot,N)
    return out
if __name__=="__main__":
    for a in (2,3,4):
        for c in (1,2,3,6,9,27) if a<4 else (1,3,9,27):
            res=analyse(a,c)
            nontriv={k:v for k,v in res.items() if v[1] and max(v[1])>1}
            print(f"a={a} c={c}: multiplicities {{{', '.join(f'{k}:{v[0]}' for k,v in res.items() if v[0])}}}; nontrivial blocks {nontriv if nontriv else 'none'}",flush=True)
