"""Limit L->inf (fixed slack class) of the terminal-gap law via the Doob h-transform of the reversed letter walk.
Reversed letters: +27 (even removed) w.p. q=16/43, -16 (odd removed) w.p. p=27/43, killed when slack <=0. h = harmonic function (survival-probability limit).
Predictions: P_S(E=e | s) = g(e) h(s+27e-16)/h(s), g(e)=p q^e ; class weights w_m ~ h(s0+43m) (16/27)^m. Compared against EXACT finite-L tables."""
import numpy as np, json
p=27/43; q=16/43
N=60000; n=30000
h=np.ones(N+27+1)   # h_0 = 1 on 1..N+27 (index = slack), index 0 unused (killed)
h[0]=0
for step in range(n):
    new=np.zeros_like(h)
    # sigma -> sigma+27 w.p. q ; sigma-16 w.p. p (if >0)
    new[1:N+1]=q*h[28:N+28]
    new[17:N+1]+=p*h[1:N-15]
    # beyond N: keep same as h (frozen, heights beyond N unreachable in n steps from small start in expectation)
    new[N+1:]=h[N+1:]
    h=new
    if step%5000==4999:
        h/=h[7]    # rescale to avoid underflow; ratios are what matter
href=h/h[7]
np.save("h_limit.npy",href[:3000])
print("h(1..12) relative to h(7):",np.round(href[1:13],4))
print("h(s)/s for s=500,1000,2000:",[round(href[s]/s,5) for s in (500,1000,2000)], "(linear growth check; slope should stabilise)")
# validation vs exact finite-L law  P(E=e)=A(L-e-1,k-1)/A(L,k)
def Atab(Lmax):
    rows=[{0:1}]
    for n_ in range(Lmax):
        pr=rows[-1]; r={}
        for j,v in pr.items():
            for j2 in (j,j+1):
                if 43*j2>27*(n_+1): r[j2]=r.get(j2,0)+v
        rows.append(r)
    return rows
Lv=1320; A=Atab(Lv)
for s_target in (7,20,36):
    # find L,k with this slack, near Lv
    for L in range(Lv-43,Lv+1):
        k0=27*L//43+1
        if 43*k0-27*L==s_target: break
    k=k0; s=s_target
    ex=[A[L-e-1].get(k-1,0)/A[L][k] for e in range(6)]
    pr=[p*q**e*href[s+27*e-16]/href[s] if s+27*e-16>0 else 0.0 for e in range(6)]
    print("s=%d (L=%d,k=%d): exact P(E=e) e=0..5: %s"%(s,L,k,np.round(ex,5)))
    print("          h-transform prediction:               %s"%np.round(pr,5))
    print("          sum of prediction over e=0..60 (should be ~1): %.6f"%sum(p*q**e*href[s+27*e-16]/href[s] if s+27*e-16>0 else 0 for e in range(61)))
# limit bias per class
def dP(s):
    es=range(0,80); 
    PS=sum(p*q**e*href[s+27*e-16]/href[s] for e in es if s+27*e-16>0 and e%2==1)
    PA=sum(p*q**e for e in es if e%2==1)
    return abs(PS-PA)
res={}
for s0 in range(1,44):
    ws=[];ds=[]
    for m in range(0,120):
        s=s0+43*m
        ws.append(href[s]*(16/27)**m); ds.append(dP(s))
    ws=np.array(ws); res[s0]=float((ws*np.array(ds)).sum()/ws.sum())
fit=json.load(open("fit_p1.json")) if False else None
print("\npredicted L->inf bias per class s0 (h-transform), next to the extrapolation of the exact tables (a+c/L fit, L in 300..1320):")
import re
ext={}
for line in open("bias_classes.log"):
    m=re.match(r"\s*(\d+) \| ([\d.]+) \| ([\d.]+) \| ([\d.]+) \| p=\.5: ([\d.]+) .*p=1: ([\d.]+)",line)
    if m: ext[int(m.group(1))]=(float(m.group(4)),float(m.group(5)),float(m.group(6)))
for s0 in range(1,44):
    print("%2d  predicted limit %.5f   exact@L~1300 %.5f   1/L-extrapolated %.5f   (pred-extrap %+.5f)"%(s0,res[s0],ext[s0][0],ext[s0][2],res[s0]-ext[s0][2]))
