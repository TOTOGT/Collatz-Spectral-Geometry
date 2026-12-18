"""Exact-integer verification of: (T1) Pr(E=e|L,k,surv)=A(L-e-1,k-1)/A(L,k) [needs 43k>27L], (T2) stochastic dominance Pr(E>=e|surv)>=Pr(E>=e).
A(n,j): words of length n with j odd letters with 43*k_i > 27*i for every prefix i=1..n. Brute force for L<=18; exact for L<=140 (dominance) and L=460 (values)."""
from math import comb
from fractions import Fraction
import itertools
def Atable(N):
    A=[[0]*(N+2) for _ in range(N+1)]; A[0][0]=1
    for n in range(N):
        for j in range(n+1):
            v=A[n][j]
            if not v: continue
            if 43*j>27*(n+1): A[n+1][j]+=v
            if 43*(j+1)>27*(n+1): A[n+1][j+1]+=v
    return A
# brute force check of T1 for L<=18
A=Atable(460); bad=0; cases=0
for L in range(1,19):
    for k in range(1,L+1):
        if 43*k<=27*L: continue
        cnt={}; tot=0
        for w in itertools.product((0,1),repeat=L):
            if sum(w)!=k: continue
            kk=0; ok=True
            for i,b in enumerate(w,1):
                kk+=b
                if not 43*kk>27*i: ok=False;break
            if ok:
                e=0
                while e<L and w[L-1-e]==0: e+=1
                cnt[e]=cnt.get(e,0)+1; tot+=1
        if tot!=A[L][k]: bad+=1
        for e in range(0,L):
            if cnt.get(e,0)!=A[L-e-1][k-1]: bad+=1
        cases+=1
print("T1 brute-force (all words, L<=18, all feasible k): %d (L,k) cases, mismatches %d"%(cases,bad))
# T2 exact dominance for L<=140, all feasible k, all e
viol=0; chk=0; minmargin=None
for L in range(1,141):
    for k in range(1,L+1):
        if 43*k<=27*L or A[L][k]==0: continue
        tail_s=0; 
        # Pr(E>=e|surv)=sum_{e'>=e} A(L-e'-1,k-1)/A(L,k); Pr(E>=e)=C(L-e,k)/C(L,k)
        for e in range(0,L-k+1):
            S=sum(A[L-x-1][k-1] for x in range(e,L-k+1))   # E>=e
            lhs=Fraction(S,A[L][k]); rhs=Fraction(comb(L-e,k),comb(L,k))
            chk+=1
            if lhs<rhs: viol+=1
print("T2 dominance exact (L<=140, all feasible k, all e): %d checks, violations %d"%(chk,viol))
# values at L=460,k=291
L,k=460,291
den=A[L][k]; print("L=460 k=291 survivors count A=%.4e (feasible: 43k=%d > 27L=%d)"%(den,43*k,27*L))
ms=0;mu=0
for e in range(0,6):
    s=Fraction(A[L-e-1][k-1],den); u=Fraction(comb(L-e-1,k-1),comb(L,k)); print("  E=%d survivors %.4f%%  all %.4f%%"%(e,100*float(s),100*float(u)))
for e in range(0,L-k+1):
    ms+=e*Fraction(A[L-e-1][k-1],den); mu+=e*Fraction(comb(L-e-1,k-1),comb(L,k))
print("  mean E: survivors %.6f   all %.6f   ratio %.4f"%(float(ms),float(mu),float(ms/mu)))
