"""Phase VII-D audit (toy parameters). D_A(t)=3^t C_A(3^t)-3^(t-1) C_A(3^(t-1)) for t=r+1..Q, E_A=sum_t D_A(t).
Checks: D_A(t)>=0 (integers), telescoping to E_A, and compares for EVERY split {1..r}=A u B (A contains block 1):
  agg   = sqrt(E_A E_B)            (aggregate Cauchy-Schwarz bound on the error)
  cond  = sum_t sqrt(D_A(t) D_B(t)) (conductor-resolved bound)
  true  = sum_{3^q not| c} |P_A(c)||P_B(c)| (floating point, FFT) -- negative control: true <= cond <= agg must hold.
Covering holds if bound < (3/2) L^r. overlap H = cond/agg. C_A values are exact: cyclic convolution of block histograms by FFT,
rounded to integers (the rounding residual is asserted small and the total mass is asserted exact)."""
import numpy as np, sys, itertools
def setup(q,r,ell):
    L=2*3**ell; Q=q+r; N=3**Q; assert L%6==0 and L<=2*3**(Q-1)
    u=lambda m: (-3**(r-1-m))%N if m<=r-1 else 1
    vals={m:np.array([(u(m)*pow(2,X,N))%N for X in range(m*L,(m+1)*L)],dtype=np.int64) for m in range(1,r+1)}
    return L,Q,N,vals
def make_C(vals,L,Q):
    cache={}
    def C(sub,t):
        key=(sub,t)
        if key in cache: return cache[key]
        D=3**t; F=np.ones(D,dtype=complex)
        for m in sub: F=F*np.fft.fft(np.bincount(vals[m]%D,minlength=D).astype(float))
        x=np.fft.ifft(F).real; h=np.rint(x).astype(np.int64)
        assert np.abs(x-h).max()<0.25, "FFT rounding too large"
        assert int(h.sum())==L**len(sub)
        cache[key]=int((h.astype(object)**2).sum()); return cache[key]
    return C
def run(q,r,ell):
    L,Q,N,vals=setup(q,r,ell); C=make_C(vals,L,Q)
    cidx=np.arange(N); mask=(cidx%(3**q))!=0
    absS={m:abs(np.fft.ifft(np.bincount(vals[m],minlength=N).astype(float))*N) for m in vals}
    main=1.5*L**r
    D=lambda sub:[3**t*C(sub,t)-3**(t-1)*C(sub,t-1) for t in range(r+1,Q+1)]
    print("q,r,ell,L,Q =",q,r,ell,L,Q," (3/2)L^r = %.6g"%main)
    best=None; rows=[]
    blocks=tuple(range(1,r+1))
    for k in range(1,r):
        for A in itertools.combinations(blocks,k):
            if 1 not in A: continue
            B=tuple(m for m in blocks if m not in A)
            DA,DB=D(A),D(B)
            assert all(x>=0 for x in DA+DB)
            EA=3**Q*C(A,Q)-3**r*C(A,r); EB=3**Q*C(B,Q)-3**r*C(B,r)
            assert sum(DA)==EA and sum(DB)==EB
            agg=(EA*EB)**0.5; cond=sum((a*b)**0.5 for a,b in zip(DA,DB))
            PA=np.prod([absS[m] for m in A],axis=0); PB=np.prod([absS[m] for m in B],axis=0)
            true=float((PA*PB)[mask].sum())
            assert true<=cond*(1+1e-9), ("negative control violated",A,B,true,cond)
            rows.append((cond/main,agg/main,true/main,cond/agg,A,B))
    rows.sort()
    print(" best 3 splits by conductor-resolved bound/main (cond, agg, true, H=cond/agg):")
    for x in rows[:3]: print("  cond %.5f agg %.5f true %.5f H %.4f A=%s B=%s"%x)
    print(" worst split: cond %.5f agg %.5f true %.5f H %.4f A=%s B=%s"%rows[-1])
    print(" splits:",len(rows),"; passing aggregate (<1):",sum(1 for x in rows if x[1]<1),"; passing conductor-resolved (<1):",sum(1 for x in rows if x[0]<1),
          "; min H %.4f max H %.4f"%(min(x[3] for x in rows),max(x[3] for x in rows)))
    A=(1,2,5) if r>=6 else (1,); B=tuple(m for m in blocks if m not in A)
    print(" D_A(t), t=r+1..Q for A=%s:"%(A,),D(A)); print(" D_B(t) for B=%s:"%(B,),D(B))
if __name__=="__main__":
    for a in [(4,6,4),(5,6,4),(4,7,4)]: run(*a)

def check_support(q,r,ell):
    """Hand-derived vanishing rule: for m<=r-2 and conductor level t (c=3^(Q-t)c', 3 not| c'), tau_m=t-r+1+m; if tau_m<=ell+1 the window
    (length L=2*3^ell) is a union of full periods of 2 mod 3^tau, so Sigma_m(c)=0. Hence D_S(t)=0 whenever S contains some m<=r-2
    with m<=ell+r-t. Check this exactly for every nonempty subset S and every level t=r+1..Q."""
    L,Q,N,vals=setup(q,r,ell); C=make_C(vals,L,Q); bad=0; zero=0; tot=0
    for k in range(1,r+1):
        for S in itertools.combinations(range(1,r+1),k):
            for t in range(r+1,Q+1):
                Dv=3**t*C(S,t)-3**(t-1)*C(S,t-1); tot+=1
                forced=any(m<=r-2 and m<=ell+r-t for m in S)
                if forced:
                    zero+=1
                    if Dv!=0: bad+=1
    print("support rule (q,r,ell)=(%d,%d,%d): %d (subset,level) pairs, %d forced to vanish, violations: %d"%(q,r,ell,tot,zero,bad))
    # which levels can carry a nonzero cross term for ANY split: need no vanishing block at all => t>=r+ell
    print("  cross terms can be nonzero only for t >= r+ell =",r+ell,"(Q =",Q,")")
if __name__=="__main__":
    for a in [(4,6,4),(5,6,4)]: check_support(*a)
