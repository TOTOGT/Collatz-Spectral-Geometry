"""a=1 limits per slack class from the EXACT h (characteristic-root closed form) vs quadratic-in-1/L extrapolation of the float tables (L up to 12000)."""
import numpy as np
h=np.load("h_exact.npy"); p=27/43; q=16/43
bias=np.load("bias_float_12000.npy")
# h extension beyond 3000 by the linear part: h(s) ~ a (s+6.78891)
a=(h[3000]-h[2000])/1000.0; b0=h[3000]-a*3000
def H(s): return h[s] if s<=3000 else a*s+b0
def dP(s):
    PS=sum(p*q**e*H(s+27*e-16)/H(s) for e in range(1,90,2) if s+27*e-16>0)
    PA=sum(p*q**e for e in range(1,90,2)); return abs(PS-PA)
def lim(s0):
    w=np.array([H(s0+43*m)*(16/27)**m for m in range(0,300)]); d=np.array([dP(s0+43*m) for m in range(0,300)])
    return float((w*d).sum()/w.sum())
def s0_of(L): return 43*(27*L//43+1)-27*L
out=[]; maxdisc=0
for s0 in range(1,44):
    Ls=np.array([L for L in range(3000,12001) if s0_of(L)==s0],float)
    y=bias[Ls.astype(int)]
    M=np.vstack([np.ones_like(Ls),1/Ls,1/Ls**2]).T
    coef=np.linalg.lstsq(M,y,rcond=None)[0]
    M1=np.vstack([np.ones_like(Ls),1/Ls]).T; coef1=np.linalg.lstsq(M1,y,rcond=None)[0]
    r=lim(s0); out.append((s0,r,coef[0],coef1[0],coef[1]))
    maxdisc=max(maxdisc,abs(r-coef[0]))
print("s0 | limit from exact h | quadratic extrapolation | linear-only extrapolation | c1")
for s0,r,e2,e1,c1 in out: print("%2d  %.9f  %.9f  %.9f  c1=%.4f   diff(quad)=%+.2e"%(s0,r,e2,e1,c1,r-e2))
print("max |limit - quadratic extrapolation| over 43 classes: %.2e"%maxdisc)
print("s0=7 limit %.9f (pasted: 0.068428752)"%out[6][1])
groups=[(1,5),(6,10),(11,16),(17,26),(27,32),(33,37),(38,43)]
print("plateaus (limit range):",[("%d-%d"%g,"%.5f-%.5f"%(min(o[1] for o in out[g[0]-1:g[1]]),max(o[1] for o in out[g[0]-1:g[1]]))) for g in groups])
