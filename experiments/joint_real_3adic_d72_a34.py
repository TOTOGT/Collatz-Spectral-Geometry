"""Joint real-size / 3-adic residue study of the inverse Collatz tree (depth <= 72). EXPLORATORY NUMERICS.
Per node: depth d, odd count u, lg=log2(y) (float64 recurrence, validated vs exact int64 for d<=40), r=y mod 2*3^24 (valid mod 3^a for a<=4).
Reports (units mod 3^a): counting law mu, reciprocal-weight law nu (weights 1/y), TV(nu,mu), TV from uniform, pairing Delta_a=phi*<b_a, nu-mu>,
mutual information I(size bin; residue) and conditional MI given u, all against permutation nulls that shuffle residues within u-strata
(preserve the residue marginal and the (u,size) structure). Residue and exact size are linked, so independence is only tested at coarse bins."""
import numpy as np, sys, time
from nodal_geometry import field
K=24; M=2*3**K; DMAX=72; DEPTHS=(72,)
rng=np.random.default_rng(11)
fields={a:field(460,a) for a in (1,2,3,4)}
L3=np.log2(3.0)
r=np.array([1],dtype=np.int64); u=np.array([0],dtype=np.int8); lg=np.array([0.0])
exact=np.array([1],dtype=np.int64)
def mi(x,y,nx,ny):
    j=np.bincount(x*ny+y,minlength=nx*ny).reshape(nx,ny).astype(float); n=j.sum()
    if n==0: return 0.0
    p=j/n; px=p.sum(1,keepdims=True); py=p.sum(0,keepdims=True); m=p>0
    return float((p[m]*np.log(p[m]/(px@py)[m])).sum())
def qbins(v,nb):
    e=np.quantile(v,np.linspace(0,1,nb+1)[1:-1]); return np.searchsorted(e,v)
def shuffle_within_u(r,u):
    key=rng.random(len(u)); a=np.lexsort((key,u)); b=np.argsort(u,kind='stable'); o=np.empty_like(r); o[b]=r[a]; return o
def condMI(res,bins,u,nb,nres):
    tot=0.0;n=0
    for uu in np.unique(u):
        m=u==uu; c=int(m.sum())
        if c<2000: continue
        bb=qbins(bins[m],nb); tot+=c*mi(bb,res[m],nb,nres); n+=c
    return tot/n if n else float('nan')
t0=time.time()
for d in range(1,DMAX+1):
    ev=(r*2)%M
    m=(r%6==4)&~((u==0)&(d-1==2))
    od=(r[m]-1)//3
    lgo=lg[m]-L3+np.log1p(-np.exp2(-lg[m]))/np.log(2)
    if d<=40:
        exm=(exact%6==4)&(exact>4); exact=np.concatenate([exact*2,(exact[exm]-1)//3])
    r=np.concatenate([ev,od]); u=np.concatenate([u,u[m]+1]); lg=np.concatenate([lg+1,lgo])
    if d<=40 and d%10==0:
        assert len(r)==len(exact); assert (np.bincount(r%81,minlength=81)==np.bincount(exact%81,minlength=81)).all()
        err=np.abs(np.sort(lg)-np.sort(np.log2(exact.astype(float)))).max(); print("check d=%d: class counts mod 81 match exact; max |lg - log2 y| = %.2e"%(d,err),flush=True)
        assert err<1e-9
    if d in DEPTHS:
        w=np.exp2(-lg); out=["=== depth %d  N=%d  t=%.0fs  reciprocal-mass fraction of nodes with u>=10: %.3f"%(d,len(r),time.time()-t0,w[u>=10].sum()/w.sum())]
        print(out[0],flush=True); print('ESS of reciprocal weights = %.0f of N=%d'%(w.sum()**2/(w**2).sum(),len(w)),flush=True)
        nrep=4
        for a in (3,4):
            m3=3**a; res=(r%m3).astype(np.int64); units=np.array([c for c in range(m3) if c%3]); phi=len(units)
            cu=np.bincount(res,minlength=m3)[units].astype(float); mu=cu/cu.sum()
            wu=np.bincount(res,weights=w,minlength=m3)[units]; nu=wu/wu.sum()
            tv_nm=0.5*np.abs(nu-mu).sum(); tv_mu=0.5*np.abs(mu-1/phi).sum(); tv_nu=0.5*np.abs(nu-1/phi).sum()
            b=fields[a][units]; delta=phi*float(b@(nu-mu)); deltac=phi*float(b@(mu-1/phi))
            I1=mi(qbins(lg,16),res,16,m3); I2=condMI(res,lg,u,8,m3)
            nd=[];n1=[];n2=[]
            for _ in range(nrep):
                rs=shuffle_within_u(res,u)
                cs=np.bincount(rs,minlength=m3)[units].astype(float); ms=cs/cs.sum()
                ws=np.bincount(rs,weights=w,minlength=m3)[units]; ns=ws/ws.sum()
                nd.append((0.5*np.abs(ns-ms).sum(), phi*float(b@(ns-ms)))); n1.append(mi(qbins(lg,16),rs,16,m3)); n2.append(condMI(rs,lg,u,8,m3))
            nd=np.array(nd)
            print("a=%d  TV(mu,unif)=%.5f  TV(nu,unif)=%.5f  TV(nu,mu)=%.5f [null %.5f+-%.5f] | Delta=phi<b,nu-mu>=%+.5f [null %+.5f+-%.5f, z=%+.1f]  (count-law pairing %+.5f) | I(size16;res)=%.6f [null %.6f+-%.6f]  I(size8;res|u)=%.6f [null %.6f+-%.6f]"%(
                a,tv_mu,tv_nu,tv_nm,nd[:,0].mean(),nd[:,0].std(),delta,nd[:,1].mean(),nd[:,1].std(),(delta-nd[:,1].mean())/max(nd[:,1].std(),1e-12),deltac,I1,np.mean(n1),np.std(n1),I2,np.mean(n2),np.std(n2)),flush=True)

