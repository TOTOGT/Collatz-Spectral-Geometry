"""Stratified (by number u of odd-predecessor steps) distribution of inverse-tree nodes mod 3^k, plus survivor-word terminal residues.
Noise baseline: multinomial null with the same sample size (simulated). Exploratory; negative/neutral findings preserved."""
import numpy as np, math, sys
rng=np.random.default_rng(12)
DMAX=54
level=np.array([1],dtype=np.int64); U=np.array([0],dtype=np.int64)
lv=[(level,U)]
for d in range(1,DMAX+1):
    ev=level*2; m=(level%6==4)&(level>4)
    od=(level[m]-1)//3
    level=np.concatenate([ev,od]); U=np.concatenate([U,U[m]+1]); lv.append((level,U))
def tv_from_uniform(counts):
    p=counts/counts.sum(); return 0.5*float(np.abs(p-1/len(p)).sum())
def null_tv(n,K,sims=60):
    t=[]
    for _ in range(sims):
        c=rng.multinomial(n,[1/K]*K); t.append(tv_from_uniform(c))
    return float(np.mean(t)),float(np.std(t))
print("Stratum u = #odd-predecessors on the path; nodes pooled over depths 25..%d; TV from uniform vs multinomial-null mean (std)"%DMAX)
print("u   n        k=1 (TV, null)         k=2                 k=3")
pool_l=np.concatenate([l for l,_ in lv[25:]]); pool_u=np.concatenate([u for _,u in lv[25:]])
for u in range(0,9):
    sel=pool_l[pool_u==u]
    if len(sel)<30: print(u,len(sel),"too few"); continue
    row=[]
    for k in (1,2,3):
        K=3**k; c=np.bincount((sel%K).astype(np.int64),minlength=K)
        mn,sd=null_tv(len(sel),K)
        row.append("%.3f vs %.3f(%.3f)"%(tv_from_uniform(c),mn,sd))
    print(u,len(sel),"  ".join(row))
sel=pool_l[pool_u==0]; print("u=0 nodes are 2^d: classes mod 3 hit:",sorted(set((sel%3).tolist())),"(never 0 mod 3)")
for u in (1,2):
    s=pool_l[pool_u==u]; print("u=%d: fraction divisible by 3: %.4f"%(u,float((s%3==0).mean())))
print("fraction of ALL pooled nodes divisible by 3: %.4f"%float((pool_l%3==0).mean()))
# --- survivor words: terminal residue c_w = C_w * 2^-j mod 3^a, a<=k_min
import itertools
def stats(L,a):
    j=L; m=3**a; inv=pow(2**j,-1,m)
    # enumerate all words by DP over affine (A,B) mod m only: C_w mod m; also track k and slope-test survival
    from collections import Counter
    surv=Counter(); allc=Counter()
    stack=[(0,0,0,0)]  # (step, k, B mod m (as B*den inverse handled at end), word marker)
    # state: after t steps, B_t = integer offset with value=(A z+B_t)/2^t ; recursion B' = 3B+2^t (odd), B'=B (even) -> B mod m
    cur={(0,0,True):1}   # (B mod m, k, alive) -> count
    for t in range(L):
        nxt={}
        for (B,k,alive),v in cur.items():
            for b in (0,1):
                B2=(3*B+pow(2,t,m))%m if b else B
                k2=k+b
                al=alive and (43*k2>27*(t+1))
                nxt[(B2,k2,al)]=nxt.get((B2,k2,al),0)+v
        cur=nxt
    for (B,k,alive),v in cur.items():
        if k>=a:
            r=(B*inv)%m
            allc[r]+=v
            if alive: surv[r]+=v
    return surv,allc
print("\nTerminal residue c_w mod 3^a (words with k>=a), L=24: survivors of the slope test vs all words")
for a in (1,2,3):
    s,al=stats(24,a); m=3**a
    sc=np.array([s.get(r,0) for r in range(m)],dtype=float); ac=np.array([al.get(r,0) for r in range(m)],dtype=float)
    mn,sd=null_tv(int(sc.sum()),m)
    print(" a=%d survivors n=%d TV(surv vs uniform)=%.4f null %.4f(%.4f); all-words n=%d TV=%.4f; TV(surv vs all)=%.4f"%(a,sc.sum(),tv_from_uniform(sc),mn,sd,ac.sum(),tv_from_uniform(ac),0.5*float(np.abs(sc/sc.sum()-ac/ac.sum()).sum())))
