"""Exact (characteristic 0) Jordan structure of Q_c = 2 P_c on Z/3^a at the RATIONAL eigenvalues lambda = +1 and -1 of Q (i.e. +-1/2 of P), via exact integer/Fraction ranks of (Q - lambda)^k.
Q f(x) = f(2^-1 x) + f(2^-1 (3x + c)). Output: nullities, then Jordan block counts: #blocks of size >= k = null_k - null_{k-1}."""
from fractions import Fraction as F
import sys
def Qmat(a,c):
    m=3**a; i2=pow(2,-1,m); M=[[0]*m for _ in range(m)]
    for x in range(m): M[x][(i2*x)%m]+=1; M[x][(i2*(3*x+c))%m]+=1
    return M
def mul(A,B):
    n=len(A); Bt=list(zip(*B)); return [[sum(x*y for x,y in zip(r,col)) for col in Bt] for r in A]
def rank(M):
    M=[[F(v) for v in r] for r in M]; n=len(M); r=0
    for c in range(len(M[0])):
        p=next((i for i in range(r,n) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]; pv=M[r][c]; M[r]=[v/pv for v in M[r]]
        for i in range(n):
            if i!=r and M[i][c]!=0:
                f=M[i][c]; M[i]=[x-f*y for x,y in zip(M[i],M[r])]
        r+=1
    return r
for c in (1,2,3,6,9,-3,27):
    for a in (2,3,4):
        if a==4 and c in (2,-3,27): continue
        m=3**a; Q=Qmat(a,c); out=[]
        for lam in (1,-1):
            A=[[Q[i][j]-(lam if i==j else 0) for j in range(m)] for i in range(m)]
            nul=[0]; Pw=A
            for k in range(1,m+1):
                nul.append(m-rank(Pw))
                if nul[-1]==nul[-2]: break
                Pw=mul(Pw,A)
            ge=[nul[k]-nul[k-1] for k in range(1,len(nul)-1)]
            out.append("lam=%+d alg=%d blocks>=k: %s"%(lam,nul[-1],ge))
        print("c=%d a=%d: %s"%(c,a,"; ".join(out)),flush=True)
