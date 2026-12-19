"""Phase VII-C audit (small parameters). Banthia Thm 6.3 setting: Q=q+r, N=3^Q, u_m=-3^(r-1-m) (m<=r-1), u_r=1,
I_m=[mL,(m+1)L), Sigma_m(c)=sum_{X in I_m} e(c u_m 2^X/N), c over 0<=c<N with 3^q not dividing c.
Covering holds if |error| < (3/2)L^r where error=sum_c e(-c theta) prod_m Sigma_m(c).
(1) weighted criterion  (2*3^Q/(3L)) delta^(r-2) sum_c w(c) delta^(-B(c)) < 1,  w=|S_{r-1}S_r|/(3^Q L), B(c)=#{m<=r-2: |S_m|>delta L}.
(2) per-c budget criterion with B=max_c B(c): 6*3^q*(3 delta)^(r-2-B)*3^B / L < 1  (Banthia's product test).
(3) collision energy: E_A=sum_{3^q not| c}|prod_{m in A}S_m|^2 = 3^Q C_A(3^Q) - 3^r C_A(3^r) (exact integers, C_A counts ordered pairs
    of assignments with equal weighted sums); covering if 4 E_A E_B < 9 L^(2r).  Also E_A is cross-checked against the FFT value."""
import numpy as np, sys, itertools
def run(q,r,ell,delta,A,B):
    L=2*3**ell; Q=q+r; N=3**Q; assert L%6==0 and L<=2*3**(Q-1)
    u=lambda m: (-3**(r-1-m))%N if m<=r-1 else 1
    vals={}; S={}
    for m in range(1,r+1):
        v=np.array([(u(m)*pow(2,X,N))%N for X in range(m*L,(m+1)*L)],dtype=np.int64); vals[m]=v
        h=np.bincount(v,minlength=N).astype(float); S[m]=np.fft.ifft(h)*N   # sum_v h(v) e(+c v/N)
    c=np.arange(N); mask=(c%(3**q))!=0
    absS={m:abs(S[m]) for m in S}
    w=absS[r-1]*absS[r]/(3**Q*L); print(" sum_{all c} w =",w.sum(),"(<=1 by Parseval+CS)")
    Bc=sum((absS[m]>delta*L).astype(int) for m in range(1,r-1))
    pref=2*3**Q/(3*L)*delta**(r-2)
    weighted=pref*float((w[mask]*delta**(-Bc[mask].astype(float))).sum())
    Bmax=int(Bc[mask].max()); budget=6*3**q*(3*delta)**(r-2-Bmax)*3**Bmax/L
    out=dict(L=L,Q=Q,weighted=weighted,Bmax=Bmax,budget=budget)
    # exact collision energies
    def EA(Aset):
        def C(D):
            # exact: cyclic convolution of the per-block histograms mod D (FFT, rounded to integers; counts < 2^40 so rounding is exact), then sum of squares in Python ints
            F=np.ones(D,dtype=complex)
            for m in Aset: F=F*np.fft.fft(np.bincount(vals[m]%D,minlength=D).astype(float))
            h=np.rint(np.fft.ifft(F).real).astype(np.int64)
            assert abs(int(h.sum())-L**len(Aset))==0
            return int((h.astype(object)**2).sum())
        return 3**Q*C(3**Q)-3**r*C(3**r)
    EAv=EA(A); EBv=EA(B)
    fft=float((np.prod([absS[m] for m in A],axis=0)**2)[mask].sum())
    out.update(EA=EAv,EB=EBv,EA_fft=fft,pass_collision=4*EAv*EBv<9*L**(2*r),err_over_main=(EAv*EBv)**0.5/(1.5*L**r))
    return out
if __name__=="__main__":
    for q,r,ell,delta,A,B in [(4,6,4,0.15,(1,2,5),(3,4,6)),(5,6,4,0.15,(1,2,5),(3,4,6)),(4,7,4,0.15,(1,2,5,7),(3,4,6)),(5,7,4,0.15,(1,2,5,7),(3,4,6))]:
        print("q,r,ell,delta,A,B =",q,r,ell,delta,A,B); o=run(q,r,ell,delta,A,B)
        for k,v in o.items(): print("  ",k,"=",v)
