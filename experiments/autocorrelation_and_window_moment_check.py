"""Floating-point checks (small tau only) of two claims relayed by GPT on 2026-12-18.
F(x)=e(b 2^x/3^tau) on Z/M, M=2*3^(tau-1), 3 not dividing b, tau>=2.
A. R(h)=sum_x F(x+h) conj F(x) equals M (h=0 mod M), -M/2 (h = M/3, 2M/3 mod M), 0 otherwise.
B. for 1<=H<=M/3: (1/M) sum_s |W_H(s)|^2 = H, W_H(s)=sum_{x<H} F(s+x).
Checks only the tau and b listed; not a proof."""
import numpy as np, cmath, math
worstA=0; worstB=0; cnt=0
for tau in range(2,8):
    M=2*3**(tau-1); m3=3**tau
    for b in (1,2,4,5,7,8,10,11,13):
        F=np.array([cmath.exp(2j*math.pi*((b*pow(2,x,m3))%m3)/m3) for x in range(M)])
        Fh=np.fft.fft(F); R=np.fft.ifft(abs(Fh)**2)   # R(h)=sum_x conj(F(x)) F(x+h)
        want=np.zeros(M)
        for h in range(M):
            want[h]= M if h==0 else (-M/2 if h in (M//3,2*M//3) else 0)
        worstA=max(worstA,float(abs(R-want).max()/M))
        # window second moment for several H up to M//3 (and one above to see the identity fail)
        for H in sorted({1,2,3,5,M//9 if M//9>=1 else 1,M//3-1,M//3,M//3+1}):
            if H<1: continue
            cs=np.concatenate([[0],np.cumsum(np.concatenate([F,F]))])
            W=cs[H:H+M]-cs[:M]
            mom=(abs(W)**2).mean()
            if H<=M//3:
                worstB=max(worstB,abs(mom-H)/H); cnt+=1
            else:
                print(" tau=%d b=%d H=%d (>M/3): mean|W|^2=%.6f vs H=%d (identity not claimed here)"%(tau,b,H,mom,H))
print("A: worst |R-want|/M over tau=2..7, 9 values of b:",worstA)
print("B: worst relative error of the second-moment identity over %d cases with H<=M/3:"%cnt,worstB)
