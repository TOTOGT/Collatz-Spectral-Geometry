"""Heat diffusion of the Collatz survival-bias field on the symmetrised residue graph (symmetric Laplacian only; the directed transfer operator is NOT used).
u_t = exp(-t L) u_0 with L = D - W as in nodal_geometry.py. Reports: (i) the spectral decomposition of u_0 (energy per distinct eigenvalue),
(ii) the lowest nonzero eigenvalue with nonzero projection, (iii) the evolution of the sign domains (connected components of {u_t>eps} and {u_t<-eps}
in the graph) and of the zero set {|u_t|<=eps} over a log time grid, with the times at which the domain counts change, (iv) the large-t sign pattern
against the dominant eigenspace. eps = 1e-10 * max|u_t| relative, so that decay does not manufacture a zero set. Floating point (numpy eigh); informational,
not exact. The exact statements live in nodal_obstruction_audit.py."""
import numpy as np
from nodal_geometry import field, graph, lap, comps
EPS=1e-10
def domains(W,v):
    s=np.max(np.abs(v)); 
    if s==0: return 0,0,0
    pos=comps(W,v>EPS*s); neg=comps(W,v<-EPS*s); zero=int(np.sum(np.abs(v)<=EPS*s))
    return pos,neg,zero
def run(L,a):
    u0=field(L,a); m=3**a; W=graph(a); Lp=lap(W); ev,V=np.linalg.eigh(Lp)
    c=V.T@u0
    # sum u0 = 0 exactly (verified in nodal_obstruction_audit.py): the constant-mode coefficient is floating-point noise (~1e-17) and does not decay,
    # so it would dominate u_t for t >~ 40 and fake late-time sign domains. Remove it explicitly.
    c[ev<1e-9]=0.0
    # group distinct eigenvalues
    groups=[]; j=0
    while j<m:
        k=j
        while k+1<m and abs(ev[k+1]-ev[j])<1e-9: k+=1
        groups.append((ev[j],range(j,k+1))); j=k+1
    en=[(lam,float(np.sum(c[list(idx)]**2)/np.sum(c**2)),len(idx)) for lam,idx in groups]
    nonzero=[(lam,e,mult) for lam,e,mult in en if lam>1e-9 and e>1e-14]
    low=nonzero[0]
    ts=np.logspace(-3,3,1200)
    hist=[];prev=None;events=[]
    for t in ts:
        ut=V@(np.exp(-t*ev)*c)
        d=domains(W,ut)
        hist.append(d)
        if prev is not None and d!=prev: events.append((float(t),prev,d))
        prev=d
    # dominant eigenspace pattern at large t
    lam0,idx0=[(lam,idx) for lam,idx in groups if lam>1e-9 and np.sum(c[list(idx)]**2)/np.sum(c**2)>1e-14][0]
    dom=V[:,list(idx0)]@c[list(idx0)]
    tl=50.0/lam0
    ul=V@(np.exp(-tl*ev)*c)
    agree=float(np.mean(np.sign(ul)[np.abs(dom)>1e-10*np.max(np.abs(dom))]==np.sign(dom)[np.abs(dom)>1e-10*np.max(np.abs(dom))]))
    return u0,ev,en,low,hist,events,dom,agree,domains(W,dom),float(np.sum(V@(np.exp(-1.0*ev)*c)))
if __name__=="__main__":
    for L in (200,460):
        for a in (1,2,3,4):
            u0,ev,en,low,hist,events,dom,agree,dd,msum=run(L,a)
            print("L=%d a=%d m=%d: spectral gap lambda_1=%.4f; lowest nonzero eigenvalue with nonzero projection=%.4f (multiplicity %d, energy share %.3e); mass sum u_t at t=1: %.2e"%(L,a,3**a,ev[1],low[0],low[2],low[1],msum),flush=True)
            top=sorted(en,key=lambda x:-x[1])[:3]
            print("   top eigenspaces by energy (eigenvalue, share, mult):",[(round(x[0],3),round(x[1],3),x[2]) for x in top])
            d0=hist[0]; print("   t=1e-3: (+domains, -domains, zero-set size) = %s ; t=1e3: %s ; dominant eigenmode alone: %s ; large-t sign agreement with dominant eigenspace: %.3f"%(d0,hist[-1],dd,agree))
            print("   domain-count change events (t, before -> after):",[(round(t,4),b,x) for t,b,x in events][:12],"(%d events)"%len(events),flush=True)
    print("\nHEAT RUN FINISHED")
