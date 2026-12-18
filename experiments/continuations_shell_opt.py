"""Shell-specific optimisation of the continuation certificate (exploratory, same argument as PROOF.md, a different h per shell).
Shells are disjoint, so choosing h_b independently per shell is valid within the argument. Exact Fractions."""
import sys, json
from fractions import Fraction as F
from math import comb
exec(open('continuations_independent_audit.py').read().split('# ---------- 1.')[0].split('def ok(')[0])
src=open('continuations_independent_audit.py').read()
exec(src[src.index('def prefix_counts'):src.index('def lower_bound')])
cut=F(499071,47342000*10**6)
HMAX=14
LW={h:lift_w(h) for h in range(1,HMAX+1)}
_pre={}
def shell_contrib(L,b,h,D):
    if b-h<L or h>=b: return F(0)
    pre=_pre.setdefault(L,prefix_counts(L))
    j=b-h; n=j-L; kt=kthr(b,D); tl=tails(n); cnt=0
    for k0,v in pre.items():
        e0=max(0,kt-k0)
        if e0<=n: cnt+=v*tl[e0]
    return LW[h]*F(cnt,2**j)
def W_opt(L,D,LO=13):
    tot=F(0); choice={}
    for b in range(max(LO,L+1),640):
        best=F(0);bh=None
        for h in range(1,HMAX+1):
            c=shell_contrib(L,b,h,D)
            if c>best: best,bh=c,h
        tot+=best; choice[b]=bh
    return tot,choice
if __name__=="__main__":
    L=int(sys.argv[1]); lo,hi=int(sys.argv[2]),int(sys.argv[3])
    # largest D with W_opt>cut (W decreasing in D)
    if not W_opt(L,lo)[0]>cut: print(L,"none at",lo); sys.exit()
    while lo<hi:
        mid=(lo+hi+1)//2
        if W_opt(L,mid)[0]>cut: lo=mid
        else: hi=mid-1
    w,ch=W_opt(L,lo)
    from collections import Counter
    print(L,"Dmax",lo,"W=%.6e"%float(w),"h choices",dict(Counter(ch.values())))
