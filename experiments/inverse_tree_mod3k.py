"""Distribution of inverse-Collatz-tree nodes modulo 3^k. Exact BFS (int64), levels = first-hit depth to 1.
Reference model derived below; no equidistribution assumed. Not a proof; exploratory/negative results preserved."""
import numpy as np, math, sys, itertools
from fractions import Fraction as F
DMAX=int(sys.argv[1]) if len(sys.argv)>1 else 56
level=np.array([1],dtype=np.int64); levels=[level]
for d in range(1,DMAX+1):
    ev=level*2
    m=(level%6==4)&(level>4)       # odd predecessor (x-1)/3 exists for x=4 mod 6; exclude x=4 (gives 1, already seen)
    od=(level[m]-1)//3
    level=np.concatenate([ev,od]); levels.append(level)
N=[len(l) for l in levels]
print("depth counts (A005186-style, first 24):",N[:24])
print("growth ratios N_d/N_{d-1} at d=40,50,%d:"%DMAX,[round(N[d]/N[d-1],4) for d in (40,50,DMAX)])
lam_ref=(1+math.sqrt(1+4/3))/2
print("reference growth rate if even nodes are 1 mod 3 with frequency 1/3: %.4f"%lam_ref)
# parity structure: odd nodes only from odd-pred; fraction of odd nodes by depth
for d in (20,40,DMAX):
    l=levels[d]; print("depth",d,"N=",len(l),"odd fraction %.4f"%float((l%2==1).mean()),"even nodes =1 mod 3: %.4f"%float(((l%2==0)&(l%3==1)).sum()/max(1,(l%2==0).sum())),
                       " odd nodes =1 mod 3: %.4f"%float(((l%2==1)&(l%3==1)).sum()/max(1,(l%2==1).sum())))
def dist(l,k):
    m=3**k; c=np.bincount((l%m).astype(np.int64),minlength=m); return c/c.sum()
def tv(p,q): return 0.5*float(np.abs(p-q).sum())
def ent(p):
    p=p[p>0]; return float(-(p*np.log2(p)).sum())
print("\nTV distance from uniform and entropy deficit (bits) of nodes mod 3^k at depth d (reference = uniform on Z/3^k, to be questioned):")
for k in (1,2,3,4,5):
    out=[]
    for d in (10,20,30,40,50,DMAX):
        p=dist(levels[d],k); u=np.full(3**k,1/3**k)
        out.append((d,round(tv(p,u),4),round(k*math.log2(3)-ent(p),4)))
    print(" k=%d"%k,out)
print("\nclass frequencies mod 3 (0,1,2) by depth:",{d:[round(float(x),4) for x in dist(levels[d],1)] for d in (10,20,30,40,DMAX)})
# pooled over depths 30..DMAX weighted
pool=np.concatenate(levels[30:DMAX+1])
for k in (1,2,3):
    p=dist(pool,k); print(" pooled depths 30..%d, mod 3^%d: min/max class freq x3^k: %.3f / %.3f"%(DMAX,k,float(p.min()*3**k),float(p.max()*3**k)))
# conditional on parity (odd nodes are odd-pred children)
for par,name in ((0,'even'),(1,'odd')):
    l=pool[pool%2==par]; p=dist(l,2); print(" %s nodes mod 9 freqs x9:"%name,[round(float(x*9),3) for x in p])
# order-of-magnitude concentration: distribution of node value ranks (size) by class mod 3? skip.
# dependence on the parity word: BValid structure. For nodes V at ordinary depth d and an arbitrary word w (length j), z=(2^j V - C_w)/3^k integral iff 2^j V = C_w mod 3^k.
