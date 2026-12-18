"""Reciprocal-mass analysis of the inverse Collatz tree T_d (first-hit BFS levels from root 1; children 2y, and (y-1)/3 iff y=4 mod 6, y>4 -- y=4 excluded).
Z_d(beta)=sum_{y in T_d} y^-beta. Cumulative mass checked DIRECTLY (sorted weights). T_d = {n: stopping time sigma(n)=d} validated by brute force for n<=2^22.
Residue state x mod 2*3^K with K=38 (precision drops one 3-adic digit per odd step; max u at d=72 reported to confirm K-u>=1). EXPLORATORY NUMERICS + exact validation."""
import numpy as np, time, sys, math
K=38; M=2*3**K; DMAX=72; L3=math.log2(3)
BETAS=(0.0,0.5,1.0,1.5,2.0,3.0)
# brute-force stopping times n<=2^22
NB=1<<22
n=np.arange(NB+1,dtype=np.int64); cur=n.copy(); steps=np.zeros(NB+1,dtype=np.int32); act=np.arange(2,NB+1)
cur[0]=1
t0=time.time()
c=cur[act]
while act.size:
    odd=(c&1)==1
    c=np.where(odd,3*c+1,c>>1); steps[act]+=1
    keep=c!=1; act=act[keep]; c=c[keep]
print("brute-force stopping times done %.0fs; max steps for n<=2^22: %d"%(time.time()-t0,steps.max()),flush=True)
r=np.array([1],dtype=np.int64); u=np.array([0],dtype=np.int8); lg=np.array([0.0])
rows=[]; top={}
for d in range(1,DMAX+1):
    ev=(r*2)%M
    m=(r%6==4)&~((u==0)&(d-1==2))
    od=(r[m]-1)//3
    lgo=lg[m]-L3+np.log1p(-np.exp2(-lg[m]))/math.log(2)
    r=np.concatenate([ev,od]); u=np.concatenate([u,u[m]+1]); lg=np.concatenate([lg+1,lgo])
    assert u.max()<K, "precision exhausted"
    # validation vs brute force for y<=2^22
    cnt_tree=int((lg<=22.0000001).sum()); cnt_bf=int((steps[2:]==d).sum())+(1 if d==0 else 0)
    if cnt_tree!=cnt_bf and not (d==0): print("MISMATCH d=%d tree %d brute %d"%(d,cnt_tree,cnt_bf)); 
    w=np.exp2(-lg)
    Z={b:float(np.sum(np.exp2(-b*lg))) for b in BETAS}
    Neff=Z[1.0]**2/float(np.sum(w*w))
    row=dict(d=d,N=len(lg),Z=Z,Neff=Neff,umax=int(u.max()),cnt_ok=(cnt_tree==cnt_bf))
    if d%4==0 or d in (10,72):
        o=np.argsort(-w); cs=np.cumsum(w[o])/w.sum()
        row['k']={q:int(np.searchsorted(cs,q))+1 for q in (0.5,0.9,0.99,0.999)}
        ly=lg[o]; row['ymed_mass']=float(2**np.median(lg[np.random.default_rng(1).choice(len(lg),1,replace=False)])) if False else None
        # mass-weighted median and 5/95 percentile of log2 y
        o2=np.argsort(lg); cm=np.cumsum(w[o2])/w.sum(); row['lg_q']=[float(lg[o2][np.searchsorted(cm,q)]) for q in (0.05,0.5,0.95)]
        row['mass_y_le_2^22']=float(w[lg<=22.0000001].sum()/w.sum())
        row['u_mass_mean']=float((w*u).sum()/w.sum()); row['u_count_mean']=float(u.mean())
    rows.append(row)
    if d%4==0 or d>=70 or d==10:
        print("d=%2d N=%9d Z0=%.4g Z.5=%.5f Z1=%.5f Z1.5=%.5g Z2=%.5g Z3=%.4g Neff=%.1f umax=%d ok=%s %s"%(d,row['N'],Z[0.0],Z[0.5],Z[1.0],Z[1.5],Z[2.0],Z[3.0],Neff,row['umax'],row['cnt_ok'],
              ("k50/90/99/99.9=%s lg2y(5,50,95%%mass)=%s mass(y<=2^22)=%.4f umass=%.2f ucount=%.2f"%(list(row['k'].values()),["%.1f"%x for x in row['lg_q']],row['mass_y_le_2^22'],row['u_mass_mean'],row['u_count_mean'])) if 'k' in row else ""),flush=True)
# pressure slopes over d in [48,72]
import numpy.polynomial.polynomial as P
ds=np.array([r_['d'] for r_ in rows if 48<=r_['d']<=72])
for b in BETAS:
    y=np.log([r_['Z'][b] for r_ in rows if 48<=r_['d']<=72]); s=np.polyfit(ds,y,1)[0]
    # mean-field lambda
    A=2**(-b); B=2**(-b)*3**(b-1); lam=(A+math.sqrt(A*A+4*B))/2
    print("beta=%.1f empirical slope of log Z_d on d in [48,72]: %+.5f ; mean-field log Lambda: %+.5f"%(b,s,math.log(lam)))
A=2**-1;B=2**-1;print("mean-field dLambda/dbeta at 1 -> 1/slope =", 1/(-(math.log(2)-0.5*math.log(3))/(2-0.5)))
print("Z_d(1) mean over d in [48,72]: %.5f (mean-field 1/10.428 = %.5f)"%(np.mean([r_['Z'][1.0] for r_ in rows if 48<=r_['d']<=72]),1/10.428))
