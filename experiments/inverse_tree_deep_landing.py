"""Landing distribution of the inverse Collatz tree modulo 3^a, extended to depth 72 by tracking x mod 2*3^K with per-node precision.
Rule (as in inverse_tree_mod3k.py): children of x are 2x always and (x-1)/3 iff x = 4 mod 6, except x=4.
Division by 3 loses one 3-adic digit: a node with u odd-predecessor steps is known mod 2*3^(K-u); only nodes with K-u >= a enter class statistics (excluded fraction reported).
EXPLORATORY NUMERICS; checks vs exact int64 BFS for depth <= 40 are printed. Pairing with the survivor field of nodal_geometry.field(460,a)."""
import numpy as np, sys, time
from nodal_geometry import field
K=24; M=2*3**K; DMAX=int(sys.argv[1]) if len(sys.argv)>1 else 72
r=np.array([1],dtype=np.int64); u=np.array([0],dtype=np.int8)
fields={a:field(460,a) for a in (1,2,3,4)}
exact=np.array([1],dtype=np.int64)
rng=np.random.default_rng(5)
def stats(d,r,u,a):
    m=3**a; ok=(K-u)>=a; frac_ex=1-ok.mean()
    x=(r[ok]%m); units=np.array([c for c in range(m) if c%3]); phi=len(units)
    c=np.bincount(x,minlength=m)[units].astype(float); n=c.sum(); nu=c/n
    tv=0.5*np.abs(nu-1/phi).sum()
    gain=phi*float(fields[a][units]@nu)
    sims=[phi*float(fields[a][units]@(rng.multinomial(int(n),[1/phi]*phi)/n)) for _ in range(100)]
    ntv=np.mean([0.5*np.abs(rng.multinomial(int(n),[1/phi]*phi)/n-1/phi).sum() for _ in range(100)])
    return tv,ntv,gain,np.std(sims),frac_ex,int(n)
t0=time.time()
for d in range(1,DMAX+1):
    ev=(r*2)%M; ue=u.copy()
    m=(r%6==4)&~((u==0)&(d-1==2))   # node x=4 is u==0 at depth 2 (parent depth d-1)
    od=(r[m]-1)//3; uo=u[m]+1
    if d<=40:
        exm=(exact%6==4)&(exact>4); exact=np.concatenate([exact*2,(exact[exm]-1)//3])
    r=np.concatenate([ev,od]); u=np.concatenate([ue,uo])
    if d<=40 and d%10==0:
        # validate residues mod 3^4 where precision allows
        ok=(K-u)>=4; a=np.bincount(r[ok]%81,minlength=81); b=np.bincount(exact[np.argsort(exact)][:0]%81,minlength=81)
        print("check d=%d nodes=%d exact-count=%d"%(d,len(r),len(exact)),flush=True)
        assert len(r)==len(exact)
        # class counts on exact (all nodes have prec>=4 since u<=20 at d<=40)
        assert ((K-u)>=4).all()
        assert (np.bincount(r%81,minlength=81)==np.bincount(exact%81,minlength=81)).all(), "class mismatch"
    if d>=40 and d%4==0:
        out=["d=%d N=%d t=%.0fs"%(d,len(r),time.time()-t0)]
        for a in (1,2,3,4):
            tv,ntv,g,sg,ex,n=stats(d,r,u,a)
            out.append("a=%d TV=%.5f(noise %.5f) gain=%+.5f(sd %.5f) excl=%.4f"%(a,tv,ntv,g,sg,ex))
        print("  ".join(out),flush=True)
