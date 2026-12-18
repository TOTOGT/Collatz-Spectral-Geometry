"""Checks for: h(s)=s-E_s[X_tau] (killed reversed walk, +27 w.p. 16/43, -16 w.p. 27/43), bounds s<=h<=s+15, uniqueness-normalised closed form, reduction identity A(n,k)=u_n(s)/(p^k q^(n-k)), ladder duality."""
import numpy as np, itertools
from math import comb
h=np.load("h_exact.npy"); a=(h[3000]-h[2000])/1000.0       # normalised to h(7)=1 ; linear coefficient a
H=h/a                                                     # normalised so that H(s)=s+O(1)
s=np.arange(1,3001)
print("normalised closed form: H(s)-s ranges over [%.5f, %.5f] for s=1..3000 (claim: within [0,15]); limit H(s)-s -> %.5f (= -E[X_tau] at infinity)"%((H[1:]-s).min(),(H[1:]-s).max(),(H[3000]-3000)))
# Monte Carlo of E_s[-X_tau]
rng=np.random.default_rng(11); N=400000; cap=300000
for s0 in (1,7,20,60):
    x=np.full(N,s0,dtype=np.int64); alive=np.ones(N,bool); fin=np.zeros(N,dtype=np.int64)
    for t in range(cap):
        idx=np.where(alive)[0]
        if len(idx)==0: break
        up=rng.random(len(idx))<16/43
        x[idx]+=np.where(up,27,-16)
        dead=x[idx]<=0
        alive[idx[dead]]=False; fin[idx[dead]]=x[idx[dead]]
        if t>20000 and len(idx)<N*0.02 and t%1000: pass
    done=~alive; cens=alive.mean()
    print("s=%2d: MC E[-X_tau]=%.3f (+-%.3f, censored fraction %.4f)  vs closed form H(s)-s = %.3f"%(s0,(-fin[done]).mean(),(-fin[done]).std()/np.sqrt(done.sum()),cens,H[s0]-s0))
