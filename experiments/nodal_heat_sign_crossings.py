"""Independent floating-point cross-check of the relayed claim that zeros of u_t occur between sampled times and that sign stabilisation lags
connectivity recovery. NOT a certificate. For each (L,a): count vertices whose sign changes between consecutive points of a dense log time grid
(each change forces a zero by continuity, up to floating-point error; changes with either value below 1e-12 of max|u_t| are ignored), the total number
of sign changes, and, at t=20, the number of vertices whose sign differs from the sign of the spectral-gap eigenmode component (the eventual sign).
Also the connected positive/negative component counts at t = 3, 8, 20 (the relayed 'three observation times' are not known to me, so these are my own choices)."""
import numpy as np
from nodal_geometry import field, graph, lap, comps
for L in (200,460):
    for a in (1,2,3,4):
        u0=field(L,a); m=3**a; W=graph(a); ev,V=np.linalg.eigh(lap(W)); c=V.T@u0; c[ev<1e-9]=0.0
        ts=np.logspace(-3,2,6000)
        U=np.array([V@(np.exp(-t*ev)*c) for t in ts]); sc=np.max(np.abs(U),axis=1)[:,None]
        S=np.sign(U); ok=(np.abs(U)>1e-12*sc)
        ch=(S[1:]*S[:-1]<0)&ok[1:]&ok[:-1]
        verts=int(np.sum(ch.any(axis=0))); total=int(ch.sum())
        j1=np.where(ev>1e-9)[0][0]; fied=V[:,j1]*c[j1]
        t20=V@(np.exp(-20*ev)*c); opp=int(np.sum(np.sign(t20)!=np.sign(fied)))
        comp=[(t,comps(W,V@(np.exp(-t*ev)*c)>1e-10*np.max(np.abs(V@(np.exp(-t*ev)*c)))),comps(W,V@(np.exp(-t*ev)*c)<-1e-10*np.max(np.abs(V@(np.exp(-t*ev)*c))))) for t in (3,8,20)]
        print("L=%d a=%d m=%d: vertices with at least one sign change in t in [1e-3,1e2]: %d; total sign changes: %d; vertices opposite to eventual (Fiedler) sign at t=20: %d; (t,+comps,-comps): %s"%(L,a,m,verts,total,opp,comp),flush=True)
print("\nCROSSING CHECK FINISHED")
