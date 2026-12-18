"""Sufficient stabilisation time for the sign pattern of u_t = exp(-tL) u_0 (symmetric Laplacian), and comparison with the observed last sign change.
Write u_t = sum_g e^{-mu_g t} P_g u_0 over distinct eigenvalues mu_1 < mu_2 < ... (mu_0 = 0 removed because sum u_0 = 0), P_g the spectral projectors.
Let psi(x) = (P_1 u_0)(x) (component in the spectral-gap eigenspace) and r(x) = sum_{g>=2} |(P_g u_0)(x)| >= |remainder(x)|... precisely
|u_t(x) - e^{-mu_1 t} psi(x)| <= e^{-mu_2 t} r(x).  Hence if psi(x) != 0 and t > T_x := ln(r(x)/|psi(x)|)/(mu_2 - mu_1) (taken as 0 when r <= |psi|), then
sign u_t(x) = sign psi(x) for all later t as well. T* = max_x T_x is a rigorous (up to floating point) stabilisation time for the vertices with psi(x) != 0.
Floating point: informational, not an exact certificate."""
import numpy as np
from nodal_geometry import field, graph, lap
for L in (200,460):
    for a in (1,2,3,4):
        u0=field(L,a); m=3**a; W=graph(a); ev,V=np.linalg.eigh(lap(W)); c=V.T@u0; c[ev<1e-9]=0.0
        # distinct eigenvalues
        groups=[];j=0
        while j<m:
            k=j
            while k+1<m and abs(ev[k+1]-ev[j])<1e-9: k+=1
            groups.append((ev[j],list(range(j,k+1)))); j=k+1
        nz=[(mu,idx) for mu,idx in groups if mu>1e-9 and np.sum(c[idx]**2)>1e-28]
        mu1,i1=nz[0]; mu2=nz[1][0]
        psi=V[:,i1]@c[i1]
        P=[np.abs(V[:,idx]@c[idx]) for mu,idx in nz[1:]]
        r=np.sum(P,axis=0)
        zero_psi=int(np.sum(np.abs(psi)<1e-14))
        with np.errstate(divide='ignore',invalid='ignore'):
            Tx=np.where(np.abs(psi)>1e-14,np.log(np.maximum(r/np.abs(psi),1.0))/(mu2-mu1),np.inf)
        ts=np.logspace(-3,2.7,8000); last=0.0
        S_prev=None
        for t in ts:
            ut=V@(np.exp(-t*ev)*c); s=np.sign(ut)
            if S_prev is not None and np.any((s!=S_prev)&(np.abs(ut)>1e-12*np.max(np.abs(ut)))): last=t
            S_prev=s
        print("L=%d a=%d: mu_1=%.4f mu_2=%.4f gap ratio; vertices with psi=0: %d; rigorous-style stabilisation bound T*=%.2f (finite part); observed last sign change at t=%.2f (grid to 500)"%(L,a,mu1,mu2,zero_psi,float(np.max(Tx[np.isfinite(Tx)])),last),flush=True)
print("\nBOUND CHECK FINISHED")
