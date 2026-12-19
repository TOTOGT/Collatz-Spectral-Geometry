"""Phase VII-F audit. Adaptive conductor partitions: error <= sum_t min_{A u B} sqrt(D_A(t) D_B(t)), the split chosen separately at each level t
(valid because for every split P_all = P_A P_B and Cauchy-Schwarz is applied level by level). Integer sqrt enclosures; D_S(t) exact integers
(FFT-rounded cyclic convolution with asserted residual and exact mass). Splits are PROPER (A and B nonempty) unless stated.
Usage: python3 script q r L [histogram]"""
import numpy as np, itertools, sys
from math import isqrt
def build(q,r,L):
    Q=q+r; N=3**Q; assert L%6==0 and L<=2*3**(Q-1) and r>=3 and q>=1
    u=lambda m: (-3**(r-1-m))%N if m<=r-1 else 1
    vals={m:np.array([(u(m)*pow(2,X,N))%N for X in range(m*L,(m+1)*L)],dtype=np.int64) for m in range(1,r+1)}
    cache={}
    def C(sub,t):
        if not sub: return 1
        if (sub,t) in cache: return cache[(sub,t)]
        D=3**t; F=np.ones(D,dtype=complex)
        for m in sub: F=F*np.fft.fft(np.bincount(vals[m]%D,minlength=D).astype(float))
        x=np.fft.ifft(F).real; h=np.rint(x).astype(np.int64)
        assert np.abs(x-h).max()<0.25 and int(h.sum())==L**len(sub)
        cache[(sub,t)]=int((h.astype(object)**2).sum()); return cache[(sub,t)]
    return Q,N,vals,C
def analyse(q,r,L,verbose=False):
    Q,N,vals,C=build(q,r,L); T2=3*L**r; blocks=tuple(range(1,r+1)); levels=range(r+1,Q+1)
    D=lambda S,t: 3**t*C(S,t)-3**(t-1)*C(S,t-1)
    subsets=[S for k in range(1,r) for S in itertools.combinations(blocks,k) if 1 in S]
    Dt={(S,t):D(S,t) for S in subsets for t in levels}
    Dc={(tuple(m for m in blocks if m not in S),t):D(tuple(m for m in blocks if m not in S),t) for S in subsets for t in levels}
    def Dget(S,t): return Dt[(S,t)] if (S,t) in Dt else Dc[(S,t)]
    def enc(products):
        lo=hi=0
        for p in products:
            s=isqrt(p); lo+=s; hi+=s+(0 if s*s==p else 1)
        return lo,hi
    comp=lambda S: tuple(m for m in blocks if m not in S)
    agg_best=min(sum(Dget(S,t) for t in levels)*sum(Dget(comp(S),t) for t in levels) for S in subsets)
    res=[enc([Dget(S,t)*Dget(comp(S),t) for t in levels]) for S in subsets]
    res_best=min(h for l,h in res)
    ad_prod=[];choice=[]
    for t in levels:
        best=min(subsets,key=lambda S: Dget(S,t)*Dget(comp(S),t)); ad_prod.append(Dget(best,t)*Dget(comp(best),t)); choice.append(best)
    ad_lo,ad_hi=enc(ad_prod)
    # exact decisions: pass iff 2*hi < 3 L^r
    agg_pass=4*agg_best<9*L**(2*r); res_pass=2*res_best<T2; ad_pass=2*ad_hi<T2
    T=T2/2
    out=dict(q=q,r=r,L=L,agg=(agg_best**0.5)/T,res=res_best/T,ad=ad_hi/T,agg_pass=agg_pass,res_pass=res_pass,ad_pass=ad_pass,ad_lo=ad_lo,ad_hi=ad_hi,choice=choice,T=T2//2)
    return out,(Q,N,vals)
if __name__=="__main__":
    q,r,L=map(int,sys.argv[1:4]); o,(Q,N,vals)=analyse(q,r,L)
    print("(q,r,L)=",(q,r,L),"threshold T=",o['T'])
    print("best aggregate/T %.6f pass=%s ; best fixed resolved/T %.6f pass=%s ; adaptive/T %.6f pass=%s"%(o['agg'],o['agg_pass'],o['res'],o['res_pass'],o['ad'],o['ad_pass']))
    print("adaptive integer enclosure [%d, %d]; per-level optimal A (containing block 1) for t=%d..%d: %s"%(o['ad_lo'],o['ad_hi'],r+1,Q,o['choice']))
    if len(sys.argv)>4:
        # direct assignment histogram: F(x)=sum u_m 2^{X_m} mod 3^Q over all 6-tuples; valid iff 3^r | F-3^(r-1); target ytilde = (F-3^(r-1))/3^r mod 3^q
        Hh=np.ones(N,dtype=complex)
        for m in range(1,r+1): Hh=Hh*np.fft.fft(np.bincount(vals[m],minlength=N).astype(float))
        x=np.fft.ifft(Hh).real; h=np.rint(x).astype(np.int64); assert np.abs(x-h).max()<0.25 and int(h.sum())==L**r
        base=3**(r-1); cnt=[int(h[(base+3**r*y)%N]) for y in range(3**q)]
        print("assignments",L**r,"; target classes",3**q,"; valid (3^r | numer):",sum(cnt),"; min per target",min(cnt),"max per target",max(cnt),"uncovered targets",sum(1 for c in cnt if c==0))
        print("guaranteed by adaptive inequality: N >= (T - ad_hi)/3^Q = %.1f"%((o['T']-o['ad_hi'])/3**Q))
