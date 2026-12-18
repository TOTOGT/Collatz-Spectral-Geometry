"""Pairing of the survivor bias field u (L=460) with the empirical inverse-tree class distribution (depth 56 and pooled 40..56), restricted to units mod 3^a.
Expected-count factor for a word set whose terminal-residue law is P_S vs P_A against a V-distribution nu on units: sum_r nu(r) P(r) ; ratio change = 1 + phi * <u, nu_units>.
If nu is exactly uniform on units the pairing is 0 identically (sum_r u(r)=0, support on units)."""
import numpy as np
from nodal_geometry import field
level=np.array([1],dtype=np.int64); lv=[level]
for d in range(1,57):
    ev=level*2; m=(level%6==4)&(level>4); od=(level[m]-1)//3
    level=np.concatenate([ev,od]); lv.append(level)
pool=np.concatenate(lv[40:57])
for a in (1,2,3,4):
    m=3**a; u=field(460,a); units=np.array([r for r in range(m) if r%3!=0]); phi=len(units)
    print("a=%d: support of u on non-units (should be 0): %.2e ; sum u=%.1e ; sum over units=%.1e"%(a,np.abs(u[np.arange(m)%3==0]).sum(),u.sum(),u[units].sum()))
    for name,x in (("depth 56",lv[56]),("pooled 40..56",pool)):
        c=np.bincount((x%m).astype(np.int64),minlength=m)[units].astype(float); nu=c/c.sum()
        gain=phi*float(u[units]@nu)
        # noise scale: pairing of u with a multinomial-sampled uniform
        rng=np.random.default_rng(3); sims=[phi*float(u[units]@(rng.multinomial(int(c.sum()),[1/phi]*phi)/c.sum())) for _ in range(200)]
        print("   %-14s relative change in expected word-weighted count = %+.5f   (sampling-noise scale for uniform nu: %.5f)"%(name,gain,np.std(sims)))
