"""Exact positive harmonic function of the killed reversed slack walk via the characteristic polynomial 16 z^43 - 43 z^16 + 27 = 0.
h(s)=a s + b + sum_{|z|<1} c_z z^s for s>=-15 with h(-15..0)=0 (16 conditions); unknowns a,b,c_z: expect nullity 1 if exactly 15 roots lie inside the unit disk."""
import numpy as np, mpmath as mp
mp.mp.dps=60
coef=[0]*44; coef[0]=16; coef[43-16]=-43; coef[43]=27    # numpy poly: highest degree first: 16 z^43 ... -43 z^16 ... +27
cf=[mp.mpf(0)]*44; cf[0]=mp.mpf(16); cf[43-16]=mp.mpf(-43); cf[43]=mp.mpf(27)
rr=mp.polyroots(cf,maxsteps=2000,extraprec=400)
mod=np.array([abs(complex(z)) for z in rr])
nin=int(np.sum(mod<1-1e-9)); nun=int(np.sum(abs(mod-1)<1e-6)); nout=int(np.sum(mod>1+1e-9))
print("roots: inside unit disk %d, on unit circle (|z|=1) %d, outside %d"%(nin,nun,nout))
print("roots with |z|=1 (should be z=1 double only):",[complex(z) for z,m in zip(rr,mod) if abs(m-1)<1e-6])
inside=[z for z,m in zip(rr,mod) if m<1-1e-9]
print("largest |z| inside the disk (decay rate of the correction): %.6f"%max(abs(complex(z)) for z in inside))
# linear system for (a,b,c_z): rows s=-15..0 -> a*s+b+sum c z^s =0
n=2+len(inside)
M=mp.matrix(16,n)
for i,s in enumerate(range(-15,1)):
    M[i,0]=s; M[i,1]=1
    for j,z in enumerate(inside): M[i,2+j]=z**s
print("unknowns %d, equations 16 -> expected nullity %d"%(n,n-16))
# null vector: solve M[:, :n-1] x = -M[:, n-1]  (fix the last coefficient = 1) then normalise
A=M[:, :n-1]; rhs=-M[:, n-1]
x=mp.lu_solve(A,rhs) if A.rows==A.cols else None
sol=list(x)+[mp.mpf(1)]
def h(s): 
    return sol[0]*s+sol[1]+sum(sol[2+j]*inside[j]**s for j in range(len(inside)))
vals=[h(s) for s in range(-15,0)]
print("max |h| on s=-15..0 (should be ~0): %.2e"%max(abs(h(s)) for s in range(-15,1)))
# check recurrence 43h(s)=16h(s+27)+27h(s-16) for s>=1 and positivity
res=max(abs(43*h(s)-16*h(s+27)-27*(h(s-16) if s-16>0 else 0)) for s in range(1,400))
im=max(abs(mp.im(h(s))) for s in range(1,400))
print("max recurrence residual s=1..399: %.2e ; max |Im h|: %.2e"%(res,im))
Hc=[h(s) for s in range(0,3001)]
sc=Hc[7]
print("max |Im(h(s)/h(7))| over s<=3000 (normalised solution should be real): %.2e"%max(abs(mp.im(x/sc)) for x in Hc))
Hn=np.array([float(mp.re(x/sc)) for x in Hc]); Hn[0]=0.0
print("positivity: min h(s)/h(7) over s=1..3000: %.5f"%Hn[1:].min())
print("h(1..12)/h(7):",np.round(Hn[1:13],5))
a_=sol[0]/sc; b_=sol[1]/sc
print("linear part a/h(7)=%.8f%+.1e i, b/h(7)=%.6f ; ratio b/a=%.5f"%(float(mp.re(a_)),float(mp.im(a_)),float(mp.re(b_)),float(mp.re(b_/a_))))
np.save("h_exact.npy",Hn)
old=np.load("h_limit.npy")
print("max relative difference exact-vs-iterative h for s<=300: %.2e ; s=1000: %.2e ; s=2000: %.2e"%(np.max(np.abs(Hn[1:301]-old[1:301])/Hn[1:301]),abs(Hn[1000]-old[1000])/Hn[1000],abs(Hn[2000]-old[2000])/Hn[2000]))
