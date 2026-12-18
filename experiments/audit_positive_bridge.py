"""Adversarial audit of the proposed positive-bridge proof. Forward walk S_n: +16 w.p. p=27/43, -27 w.p. q=16/43; u_n(s)=P(S_1..S_n>0,S_n=s)=A(n,k)p^k q^(n-k), s=43k-27n.
Checks: (1) variance 432; (2) Baxter-Spitzer identity exact in rationals for n<=14, s<=14; (3) local limit constant; (4) mu=E[Y]=h(1) vs simulation; (5) n^{3/2} u_n(s)/(c h(s)/mu) -> 1 at n up to 1320; (6) renewal recurrence U_r=(h(r+1)-h(r))/h(1) is a renewal sequence of a law on 1..16 with mean h(1); (7) uniform exponentially weighted bound."""
import numpy as np, math
from fractions import Fraction
from math import comb
p=Fraction(27,43); q=Fraction(16,43)
print("(1) variance:", float(256*p+729*q), "=", float(256*p+729*q-0))   # mean zero
print("    mean:", 16*p-27*q, " variance:", 256*p+729*q)
# exact u_n(s) by DP in rationals
def u_table(N):
    u=[{0:Fraction(1)}]
    for n in range(N):
        nxt={}
        for s,v in u[-1].items():
            for ds,pr in ((16,p),(-27,q)):
                s2=s+ds
                if s2>0: nxt[s2]=nxt.get(s2,0)+v*pr
        u.append(nxt)
    return u
N=14; U=u_table(N)
# (2) Baxter-Spitzer: sum_n z^n u_n(s) x^s = exp(sum_{n>=1} z^n/n sum_{s>0} P(S_n=s) x^s); compare coefficients up to z^N x^S by power series arithmetic with Fractions
S=14
def PS(n,s):  # P(S_n=s)
    if (s+27*n)%43: return Fraction(0)
    k=(s+27*n)//43
    return Fraction(comb(n,k))*p**k*q**(n-k) if 0<=k<=n else Fraction(0)
G=[[Fraction(0)]*(S+1) for _ in range(N+1)]
for n in range(1,N+1):
    for s in range(1,S+1): G[n][s]=PS(n,s)/n
def mul(a,b):
    c=[[Fraction(0)]*(S+1) for _ in range(N+1)]
    for n1 in range(N+1):
        for s1 in range(S+1):
            if a[n1][s1]==0: continue
            for n2 in range(N+1-n1):
                for s2 in range(S+1-s1):
                    if b[n2][s2]!=0: c[n1+n2][s1+s2]+=a[n1][s1]*b[n2][s2]
    return c
E=[[Fraction(0)]*(S+1) for _ in range(N+1)]; E[0][0]=Fraction(1)
term=[row[:] for row in E]
for r in range(1,S+1):
    term=mul(term,G); term=[[x/r for x in row] for row in term]
    for n in range(N+1):
        for s in range(S+1): E[n][s]+=term[n][s]
bad=0
for n in range(N+1):
    for s in range(S+1):
        ref=U[n].get(s,Fraction(0)) if not (n==0 and s>0) else Fraction(0)
        if n==0 and s==0: ref=Fraction(1)
        bad+= E[n][s]!=ref
print("(2) Baxter-Spitzer coefficient identity, n<=%d, s<=%d (exact rationals): mismatches %d of %d"%(N,S,bad,(N+1)*(S+1)))
# (3) constant
c=43/math.sqrt(864*math.pi); print("(3) c = 43/sqrt(864 pi) = %.8f ; LLT check P(S_n=s)*sqrt(n)/(c*sqrt(n)*n^-?) : n*f_n -> c*n^{-1/2}: ratio at n=1000,s=7-class: "%c, end="")
n=1000
for s in range(1,60):
    if (s+27*n)%43==0: break
k=(s+27*n)//43; val=float(Fraction(comb(n,k))*p**k*q**(n-k)); print("%.5f"%(val*math.sqrt(n)/c))
# (4) mu: simulation of first strict ladder height, versus h(1)
h=np.load("h_exact.npy"); a=(h[3000]-h[2000])/1000.0; H=h/a
mu_pred=H[1]
rng=np.random.default_rng(5); M=2_000_000; x=np.zeros(M,dtype=np.int64); alive=np.ones(M,bool); fin=np.zeros(M,dtype=np.int64)
for t in range(100000):
    idx=np.where(alive)[0]
    if len(idx)==0: break
    up=rng.random(len(idx))<27/43; x[idx]+=np.where(up,16,-27)
    done=x[idx]>0; alive[idx[done]]=False; fin[idx[done]]=x[idx[done]]
d=~alive
print("(4) first strict ladder height Y (n=%d walks, censored %.4f): mean %.4f  (+-%.4f) vs h(1)=%.4f; range [%d,%d]"%(d.sum(),alive.mean(),fin[d].mean(),fin[d].std()/np.sqrt(d.sum()),mu_pred,fin[d].min(),fin[d].max()))
# (6) renewal sequence U_r=(H(r+1)-H(r))/H(1); implied ladder-height law via renewal equation U_r=sum_y f_y U_{r-y}
Ur=np.array([(H[r+1]-H[r])/H[1] for r in range(0,200)])
print("(6) U_0=%.4f (must be 1), U_r limit -> %.5f (1/mu=%.5f); first values:"%(Ur[0],Ur[-1],1/mu_pred),np.round(Ur[:6],5))
f=np.zeros(17)
for r in range(1,17):
    f[r]=Ur[r]-sum(f[y]*Ur[r-y] for y in range(1,r))
print("    implied ladder law f_1..f_16:",np.round(f[1:],5),"sum=%.6f"%f[1:].sum(),"mean=%.4f"%(np.arange(17)*f).sum(),"min=%.2e"%f[1:].min())
chk=max(abs(Ur[r]-sum(f[y]*Ur[r-y] for y in range(1,17) if r-y>=0)) for r in range(17,200))
print("    renewal equation residual for r=17..199: %.2e"%chk)
# (5) asymptotics at large n using exact A
rows=[{0:1}]
for n in range(1320):
    pr=rows[-1]; r={}
    for j,v in pr.items():
        for j2 in (j,j+1):
            if 43*j2>27*(n+1): r[j2]=r.get(j2,0)+v
    rows.append(r)
print("(5) n^{3/2} u_n(s) / (c h(s)/mu)  [-> 1 expected], h normalised s+O(1), mu=h(1):")
for s in (1,3,7,20,50):
    out=[]
    for n in (200,500,1000,1300):
        nn=n
        while (s+27*nn)%43: nn+=1
        if nn>1320: nn-=43
        k=(s+27*nn)//43
        Aint=rows[nn][k]; uval=Aint*27**k*16**(nn-k)/43**nn
        out.append("n=%d: %.4f"%(nn,uval*nn**1.5/(c*H[s]/mu_pred)))
    print("   s=%2d  "%s+"   ".join(out))
# (7) exponential weighted uniform bound
xx=0.995
print("(7) n^{3/2} sum_s u_n(s) x^s with x=0.995 (should stay bounded):",end=" ")
for n in (200,500,1000,1300):
    tot=0.0
    for k,Aint in rows[n].items():
        s=43*k-27*n; tot+=Aint*27**k*16**(n-k)/43**n*xx**s
    print("n=%d: %.4f"%(n,tot*n**1.5),end="  ")
print()
