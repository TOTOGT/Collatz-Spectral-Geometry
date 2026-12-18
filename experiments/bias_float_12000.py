"""Float64 (scaled by 2^-L) version of the exact bias recurrences, all L<=LMAX. Validated against the exact-integer tables for L<=1320 (bias_exact_tables.json)."""
import numpy as np, json, sys, time
LMAX=int(sys.argv[1]) if len(sys.argv)>1 else 12000
t0=time.time()
a=np.zeros(LMAX+2); a[0]=1.0          # A(0,0)=1 /2^0
b=np.zeros(LMAX+2)                    # B(0,k)=0
c=np.zeros(LMAX+2); c[0]=1.0          # C(0,0)=1
u=np.zeros(LMAX+2)
ks=np.arange(LMAX+2)
bias=np.zeros(LMAX+1)
for L in range(1,LMAX+1):
    lo=27*L//43+1
    a_sh=np.concatenate(([0.0],a[:-1]))
    c_sh=np.concatenate(([0.0],c[:-1]))
    a_new=(a+a_sh)/2; a_new[:lo]=0.0
    b_new=(a_sh-b)/2; b_new[:lo]=0.0
    c_new=(c+c_sh)/2
    u_new=(c_sh-u)/2; u_new[:lo]=0.0
    a,b,c,u=a_new,b_new,c_new,u_new
    sl=slice(lo,L+1)
    aa=a[sl]; tot=aa.sum()
    with np.errstate(divide='ignore',invalid='ignore'):
        d=0.5*np.abs(np.where(c[sl]>0,u[sl]/c[sl],0.0)-np.where(aa>0,b[sl]/aa,0.0))
    bias[L]=float((aa*d).sum()/tot)
print("done %.1fs"%(time.time()-t0))
np.save("bias_float_12000.npy",bias)
ex=json.load(open("bias_exact_tables.json"))["bias"]
err=max(abs(bias[L]-ex[str(L)]) for L in range(1,1321))
print("max |float - exact integer| over L<=1320: %.2e"%err)
for L in (460,1320,3986,7985,11984):
    if L<=LMAX: print("L=%d s0=%d bias=%.9f"%(L,43*(27*L//43+1)-27*L,bias[L]))
