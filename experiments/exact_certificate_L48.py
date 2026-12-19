"""Exact-integer separation certificate, (q,r,L)=(5,6,48) (Phase VII-E audit; written independently of the relayed script).
Banthia Thm 6.3 hypotheses checked: q>=1, r>=3, L>=6, 6|L, L<=2*3^(q+r-1). Error bound for covering: error <= sum_c |P_A P_B| and covering if error < T=(3/2)L^r.
Aggregate test: 4 E_A E_B < 9 L^(2r) decided in integers. Resolved test: sum_t sqrt(D_A D_B) < T decided with integer square-root ENCLOSURES
(lo=sum isqrt, hi=sum isqrt+1 if not a perfect square). C_A(3^t) for all 31 splits via FFT-rounded cyclic convolution (rounding residual and exact total mass asserted);
the winning split is re-derived by direct integer enumeration of all assignments (no FFT)."""
import numpy as np, itertools
from math import isqrt
q,r,L=5,6,48; Q=q+r; N=3**Q
assert q>=1 and r>=3 and L>=6 and L%6==0 and L<=2*3**(Q-1)
T2=3*L**r            # 2*T = 3 L^r ; test: 2*sum < 3 L^r
u=lambda m: (-3**(r-1-m))%N if m<=r-1 else 1
vals={m:np.array([(u(m)*pow(2,X,N))%N for X in range(m*L,(m+1)*L)],dtype=np.int64) for m in range(1,r+1)}
cache={}
def C(sub,t):
    if (sub,t) in cache: return cache[(sub,t)]
    D=3**t; F=np.ones(D,dtype=complex)
    for m in sub: F=F*np.fft.fft(np.bincount(vals[m]%D,minlength=D).astype(float))
    x=np.fft.ifft(F).real; h=np.rint(x).astype(np.int64)
    assert np.abs(x-h).max()<0.25 and int(h.sum())==L**len(sub)
    cache[(sub,t)]=int((h.astype(object)**2).sum()); return cache[(sub,t)]
def Dvec(sub): return [3**t*C(sub,t)-3**(t-1)*C(sub,t-1) for t in range(r+1,Q+1)]
def Cdirect(sub,t):  # pure integer enumeration, no FFT
    D=3**t; s=np.zeros(1,dtype=np.int64)
    for m in sub: s=((s[:,None]+(vals[m]%D)[None,:])%D).ravel()
    return int(sum(int(c)**2 for c in np.bincount(s,minlength=D)))
rows=[]; blocks=tuple(range(1,r+1))
for k in range(1,r):
    for A in itertools.combinations(blocks,k):
        if 1 not in A: continue
        B=tuple(m for m in blocks if m not in A); a,b=Dvec(A),Dvec(B)
        assert min(a+b)>=0
        EA,EB=sum(a),sum(b)
        agg_pass=4*EA*EB<9*L**(2*r)
        lo=hi=0
        for x,y in zip(a,b):
            p=x*y; s=isqrt(p); lo+=s; hi+=s+(0 if s*s==p else 1)
        # decided exactly: pass iff 2*hi < 3 L^r ; fail iff 2*lo >= 3 L^r ; else undecided
        res_pass=2*hi<T2; res_fail=2*lo>=T2
        assert res_pass or res_fail
        rows.append((A,B,agg_pass,res_pass,EA,EB,lo,hi,a,b))
print("(q,r,L)=",(q,r,L),"Q=",Q,"threshold T=(3/2)L^r=",T2//2,"; splits:",len(rows))
print("aggregate passes:",sum(r_[2] for r_ in rows),"/",len(rows),"; resolved passes:",sum(r_[3] for r_ in rows),"/",len(rows))
for A,B,ap,rp,EA,EB,lo,hi,a,b in rows:
    if rp or ap:
        print("A=%s B=%s agg_pass=%s res_pass=%s"%(A,B,ap,rp)); print("  D_A",a); print("  D_B",b)
        print("  resolved interval [%d, %d] vs T=%d ; aggregate bound/T = %.6f ; resolved/T = %.6f"%(lo,hi,T2//2,(EA*EB)**0.5/(T2/2),hi/(T2/2)))
        # direct-enumeration cross-check of the D vectors
        da=[3**t*Cdirect(A,t)-3**(t-1)*Cdirect(A,t-1) for t in range(r+1,Q+1)]
        db=[3**t*Cdirect(B,t)-3**(t-1)*Cdirect(B,t-1) for t in range(r+1,Q+1)]
        print("  direct enumeration reproduces D_A, D_B:",da==a and db==b)
print("min aggregate E_A*E_B over splits:",min(r_[4]*r_[5] for r_ in rows)," T^2 =",(T2//2)**2)
