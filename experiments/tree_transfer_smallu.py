"""Exact transfer-matrix DP for inverse-tree nodes with exactly u odd-predecessor steps (u<=U), depth up to 1300, residues mod 3^k, k<=KMAX.
State: (parity, x mod 3^p). Even step 2x: r->2r (same p). Odd step (even x with x=1 mod 3, x!=4): child (x-1)/3, odd, precision p->p-1.
Strata with u odd steps keep precision p=KMAX+U-u (>=KMAX). Exact for every node with <=U odd steps; says NOTHING about typical nodes (u~0.2*depth)."""
import numpy as np, sys
U=6; KMAX=4; DEPTHS=[100,300,600,1000,1300]; D=max(DEPTHS)
P0=KMAX+U
mods=[3**(P0-u) for u in range(U+1)]
# N[u][par] arrays over residues mod mods[u]; par 0=even,1=odd
N=[[np.zeros(m,dtype=np.int64),np.zeros(m,dtype=np.int64)] for m in mods]
# root x=1 (odd), depth 0: reduce mod mods[0]
N[0][1][1]=1
snap={}
def tv_uniform(c,K):
    t=c.reshape(-1,K).sum(0) if False else None
for d in range(0,D+1):
    if d in DEPTHS: snap[d]=[ (N[u][0]+N[u][1]).copy() for u in range(U+1)]
    new=[[np.zeros(m,dtype=np.int64),np.zeros(m,dtype=np.int64)] for m in mods]
    for u in range(U+1):
        m=mods[u]; idx=np.arange(m)
        for par in (0,1):
            a=N[u][par]
            # even step: 2x always -> even
            np.add.at(new[u][0],(2*idx)%m,a)
            # odd predecessor: only from even x with r=1 mod 3, and u<U
            if par==0 and u<U:
                sel=(idx%3==1)
                cnt=a.copy()
                if d==2 and u==0:  # exclude x=4 -> 1 (the root); at depth 2 the only node is x=4
                    cnt[4%m]-=1
                m2=mods[u+1]
                np.add.at(new[u+1][1],((idx[sel]-1)//3)%m2,cnt[sel])
    N=new
print("counts of nodes with exactly u odd steps (u=0..%d) at depth 1300:"%U,[int(snap[1300][u].sum()) for u in range(U+1)])
print("(earlier brute counts for 1,2,3,... at depth<=1300 total: u=0:1301 u=1:845650? see note)")
print("depth u n | TV from uniform over 3^k classes, k=1..4 | noise scale 0.4*sqrt(3^k/n)")
for d in DEPTHS:
    for u in range(1,U+1):
        c=snap[d][u]; n=int(c.sum())
        row=[]
        for k in range(1,KMAX+1):
            K=3**k; f=np.zeros(K); 
            np.add.at(f,np.arange(len(c))%K,c.astype(float)); p=f/f.sum()
            row.append("%.4f/%.4f"%(0.5*np.abs(p-1/K).sum(),0.4*(K/n)**.5))
        print("%4d %d %12d | %s"%(d,u,n," ".join(row)))
