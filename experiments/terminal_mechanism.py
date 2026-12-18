"""Mechanism tests (a=1 exact reduction: c = (-1)^{d0} mod 3, so TV_a1 = k-matched bias of the parity of trailing-even count d0).
 (i) pmf of d0 among survivors vs all words at fixed (L,k); (ii) bias by slack s = 43k-27L; (iii) scan over L=380..460 for oscillation/limit."""
import numpy as np, sys
from math import comb
from terminal_pattern import alive_counts
def d0_stats(L,P,Dmax=40):
    # for each total k: S[d0], A[d0] counts, d0>=0 here (d0 = #trailing evens = d-1 in the d>=1 convention)
    res={}
    for d in range(1,Dmax+1):
        n=L-d              # prefix positions 0..n-1, odd at position n, then d-1 evens... wait last odd at t=L-d
        # prefix length n, then odd at t=n=L-d, then d-1 trailing evens
        if n<0: continue
        for k0 in range(0,n+1):
            kt=k0+1
            # survival of suffix: after odd, kk=k0+1 constant over j=n+1..L
            ok=all(43*(k0+1)>27*j for j in range(n+1,L+1))   # tightest at j=L
            A=float(comb(n,k0)); S=P[n][k0] if ok else 0.0
            e=res.setdefault(kt,{}); x=e.setdefault(d,[0.0,0.0]); x[0]+=S; x[1]+=A
    return res
def bias(res):
    num=den=0.0
    per={}
    for kt,e in res.items():
        S=sum(v[0] for v in e.values()); A=sum(v[1] for v in e.values())
        if S<=0: continue
        pb=abs(sum(v[0] for d,v in e.items() if d%2==1)/S - sum(v[1] for d,v in e.items() if d%2==1)/A)
        per[kt]=(S,pb); num+=pb*S; den+=S
    return num/den, per
L=460; P=alive_counts(L)
res=d0_stats(L,P)
tv,per=bias(res)
print("L=460 a=1 parity bias (k-matched, weighted) = %.4f"%tv)
kmin=min(per); print("kmin=%d (43k>27L means k>=%d)"%(kmin,27*L//43+1))
tot=sum(v[0] for v in per.values())
print("slack s=43k-27L | k | survivor mass share | |P_S(d0 odd)-P_A(d0 odd)|")
for kt in sorted(per)[:12]:
    print("%6d %4d  %.4f  %.4f"%(43*kt-27*L,kt,per[kt][0]/tot,per[kt][1]))
# pmf of d (=d0+1) at the dominant k
kd=max(per,key=lambda k:per[k][0]); e=res[kd]; S=sum(v[0] for v in e.values()); A=sum(v[1] for v in e.values())
print("dominant k=%d: d (=1+#trailing evens): survivors vs all"%kd)
for d in range(1,9): print("  d=%d  S=%.4f  A=%.4f"%(d,e[d][0]/S,e[d][1]/A))
print("\nscan L=380..460 (a=1 bias):")
vals=[]
for L2 in range(380,461,4):
    P2=alive_counts(L2); r=d0_stats(L2,P2); t,_=bias(r); vals.append((L2,t)); print("  L=%d  %.4f"%(L2,t),flush=True)
