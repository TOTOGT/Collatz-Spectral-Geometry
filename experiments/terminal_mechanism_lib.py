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
