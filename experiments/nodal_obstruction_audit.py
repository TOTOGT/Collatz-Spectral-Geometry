"""Exact audit of the single-eigenfunction obstruction at residue 0 for the Collatz survival-bias field (symmetrised residue graph).
Independent of numpy: exact Fractions from the exact integer DP counts in terminal_residue_scaleL_lib.run.
Graph (as in nodal_geometry.py): vertices Z/3^a, directed edges x->2^-1 x and x->2^-1(3x+1); W=(A+A^T)/2 (multi-edges add); L=D-W, D=row sums of W.
Field u(r)=sum_k [S_k[r]/N - (sum S_k / N) * A_k[r]/sum A_k], N = total survivors  (k-matched, survivor-weighted; same as nodal_geometry.field).
Checks, all exact: (1) u vanishes on every multiple of 3 (so u(0)=0); (2) (Lu)(0) = -(1/2) u(2^-1); (3) u(2^-1) != 0; (4) therefore u is not an eigenfunction;
(5) the general multiple-of-3 identity (Lu)(x) = -(1/2) u(2^-1(3x+1)) and nonvanishing of u on its image; how many multiples of 3 violate (Lu)(x)=lambda u(x)=0; (6) best least-squares lambda and relative residual (float, informational)."""
from fractions import Fraction as F
import sys
from terminal_residue_scaleL_lib import run
def field(L,a):
    S,A,m=run(L,a); N=sum(sum(v) for v in S.values()); u=[F(0)]*m
    for k in S:
        sk=sum(S[k]); ak=sum(A[k])
        for r in range(m): u[r]+=F(S[k][r],N)-F(sk,N)*F(A[k][r],ak)
    return u,m
def weights(a):
    m=3**a; inv2=(m+1)//2; W=[[F(0)]*m for _ in range(m)]
    for x in range(m):
        for y in ((inv2*x)%m,(inv2*(3*x+1))%m):
            W[x][y]+=F(1,2); W[y][x]+=F(1,2)
    return W,inv2
allok=True
for L in (200,460):
    for a in (1,2,3,4):
        u,m=field(L,a); W,inv2=weights(a)
        d=[sum(W[x]) for x in range(m)]
        Lu=[d[x]*u[x]-sum(W[x][y]*u[y] for y in range(m)) for x in range(m)]
        zero_on_mult3=all(u[x]==0 for x in range(0,m,3))
        sum0=sum(u)==0
        ident=(Lu[0]==-F(1,2)*u[inv2])
        nz=u[inv2]!=0
        viol=[x for x in range(0,m,3) if Lu[x]!=0]
        # float least squares lambda
        uf=[float(v) for v in u]; Lf=[float(v) for v in Lu]
        uu=sum(v*v for v in uf); lam=sum(x*y for x,y in zip(uf,Lf))/uu
        res=(sum((y-lam*x)**2 for x,y in zip(uf,Lf))/sum(y*y for y in Lf))**0.5
        gen=all(Lu[x]==-F(1,2)*u[(inv2*(3*x+1))%m] for x in range(0,m,3))   # general multiple-of-3 identity
        targets=sorted({(inv2*(3*x+1))%m for x in range(0,m,3)}); allnz=all(u[y]!=0 for y in targets)
        ok=zero_on_mult3 and sum0 and ident and nz and len(viol)>0 and gen and allnz
        allok&=ok
        print("L=%d a=%d m=%d: u=0 on all %d multiples of 3: %s; sum u=0: %s; (Lu)(0) == -(1/2)u(2^-1) exactly: %s; u(2^-1)=%.6f (nonzero: %s); multiples of 3 with (Lu)(x)!=0: %d of %d; best lambda %.4f relative residual |Lu-lambda u|/|Lu| = %.3f; (Lu)(x) == -(1/2)u(2^-1(3x+1)) for ALL multiples of 3: %s; u != 0 on all %d points 2^-1(3x+1): %s"%(
            L,a,m,len(range(0,m,3)),zero_on_mult3,sum0,ident,float(u[inv2]),nz,len(viol),len(range(0,m,3)),lam,res,gen,len(targets),allnz),flush=True)
print("\nALL EXACT OBSTRUCTION CHECKS PASSED" if allok else "\nSOME CHECK FAILED")
