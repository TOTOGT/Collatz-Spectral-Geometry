"""Mechanism of the terminal-residue bias. Identity (proved, checked here): for a word w of length L with >=a odd letters,
 c_w = C_w 2^-L = sum_{i<a} 3^i 2^{-d_i} (mod 3^a), d_i = L - t_i = distance from the END of the i-th-from-last odd letter (d_0<d_1<..).
So c_w is a function of the last-a odd positions only; conditioning on them makes TV trivially 0 (identity, not evidence).
The informative question: how does the law of (d_0..d_{a-1}) differ between slope-test survivors and all words, k-matched.
Numerics in float64 (counts <= 2^460 ~ 1e138)."""
import numpy as np, itertools, random, math, sys
from math import comb
def _identity_check():
    # ---- 1. identity check on random words (exact ints)
    def cw_exact(w):
        B=0
        for t,b in enumerate(w):
            if b: B=3*B+2**t
        return B
    random.seed(5); bad=0; N=0
    for _ in range(20000):
        L=random.randint(8,70); w=[random.random()<random.choice([.4,.6,.7]) for _ in range(L)]
        for a in (1,2,3):
            odds=[t for t,b in enumerate(w) if b]
            if len(odds)<a: continue
            m=3**a; lhs=(cw_exact(w)*pow(pow(2,L,m),-1,m))%m
            rhs=sum(3**i*pow(pow(2,L-odds[-1-i],m),-1,m) for i in range(a))%m
            N+=1; bad+= lhs!=rhs
    print("identity c_w = sum 3^i 2^{-d_i} mod 3^a: checked %d (word,a) cases, mismatches %d"%(N,bad),flush=True)
# ---- 2. alive-prefix counts P[n][k]
def alive_counts(L):
    P=[np.zeros(L+2) for _ in range(L+1)]; P[0][0]=1.0
    for n in range(L):
        for k in range(n+1):
            v=P[n][k]
            if v==0: continue
            # even letter: j=n+1 test with k
            if 43*k>27*(n+1): P[n+1][k]+=v
            if 43*(k+1)>27*(n+1): P[n+1][k+1]+=v
    return P
def lcomb(n):
    return np.array([float(comb(n,k)) for k in range(n+1)])
def analyse(L,a,Dmax,P):
    m=3**a; ordr=2*3**(a-1)
    surv={}; allw={}   # key (kt) -> array over residues
    d0par={}  # for a>=1: (kt)->[S odd d0, S tot, A odd d0, A tot]
    cov_s=0.0; cov_a=0.0; tot_s=0.0; tot_a=0.0
    # total survivors/all mass approximations: all words with >=a odds
    for pat in itertools.combinations(range(1,Dmax+1),a):
        n=L-pat[-1]
        if n<0: continue
        # suffix letters positions t_i = L-d_i ; odd at those, even elsewhere after n
        odd_pos=set(L-d for d in pat)
        # prefix k0 range; check suffix survival for each k0 (monotone in k0)
        kmin=None
        for k0 in range(0,n+1):
            kk=k0; ok=True
            for j in range(n+1,L+1):  # test after letter j-1 applied (position j-1)
                if (j-1) in odd_pos: kk+=1
                if not (43*kk>27*j): ok=False;break
            if ok: kmin=k0;break
        c=sum(3**i*pow(pow(2,pat[i],m),-1,m) for i in range(a))%m
        C=lcomb(n) if n<=L else None
        for k0 in range(0,n+1):
            kt=k0+a
            A=C[k0]
            S=P[n][k0] if (kmin is not None and k0>=kmin) else 0.0
            if A==0: continue
            surv.setdefault(kt,np.zeros(m))[c]+=S
            allw.setdefault(kt,np.zeros(m))[c]+=A
            e=d0par.setdefault(kt,[0.0,0.0,0.0,0.0])
            if pat[0]%2==1: e[0]+=S; e[2]+=A
            e[1]+=S; e[3]+=A
    # k-matched TV
    num=0.0; den=0.0
    for kt in surv:
        s=surv[kt]; al=allw[kt]
        if s.sum()<=0: continue
        tv=0.5*np.abs(s/s.sum()-al/al.sum()).sum(); num+=tv*s.sum(); den+=s.sum()
    # trailing-evens parity bias (a=1: c=(-1)^{d0}): weighted |P_S(d0 odd)-P_A(d0 odd)|
    pb=0.0
    for kt,e in d0par.items():
        if e[1]>0: pb+=abs(e[0]/e[1]-e[2]/e[3])*e[1]
    return num/den, pb/den, surv, allw
if __name__=="__main__":
    _identity_check()
    Ls=[24,48,96,200]
    for L in Ls:
        P=alive_counts(L)
        for a,Dm in ((1,min(L,60)),(2,60),(3,45)):
            tv,pb,_,_=analyse(L,a,Dm,P)
            print("L=%3d a=%d Dmax=%2d  kmatched TV (via terminal pattern) = %.4f   |P_S(d0 odd)-P_A(d0 odd)| k-matched = %.4f"%(L,a,Dm,tv,pb),flush=True)
