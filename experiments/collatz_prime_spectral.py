"""COLLATZ PRIME SPECTRAL GEOMETRY, Phase I-IV computations (2026-12-19). Checks only; every claim of proof lives in the note.
Sections: A identity (Q^L f - f constant) mod primes for a<=9; B path-count bound; C spectrum independence of the additive constant; D survivor-bias field
level decomposition and directed evolution; E odd primes; F exact density theorem. Deterministic seeds."""
import numpy as np, math, random, sys
from fractions import Fraction as F
np.set_printoptions(linewidth=200)
def Pmat(m,p=3,c=1):
    M=np.zeros((m,m)); i2=pow(2,-1,m)
    for x in range(m):
        M[x,(i2*x)%m]+=.5; M[x,(i2*(p*x+c))%m]+=.5
    return M
def order(b,m):
    k=1; x=b%m
    while x!=1: x=x*b%m; k+=1
    return k
def v(n,p):
    k=0
    while n%p==0: n//=p; k+=1
    return k
print("=== A. (Q-2)(Q^L-I)=0 equivalently Q^L f - f constant, random f mod primes; Q f = f(x/2)+f((3x+1)/2) on Z/3^a")
rng=np.random.default_rng(7)
for pr in (2305843009213693951,):   # 2^61-1
  for a in range(1,10):
    m=3**a; L=2*3**(a-1); i2=pow(2,-1,m); x=np.arange(m)
    i0=(i2*x)%m; i1=(i2*(3*x+1))%m
    ok=True
    for t in range(2):
        f=rng.integers(0,pr//4,size=m,dtype=np.int64); g=f.copy()
        for _ in range(L): g=(g[i0]+g[i1])%pr
        d=(g-f)%pr
        ok&=bool((d==d[0]).all())
    print("a=%d m=%d L=%d  Q^L f - f constant (2 random f, mod 2^61-1): %s"%(a,m,L,ok),flush=True)
print("=== B. path-count bound: P^n chi_k = const + err, |err|<=sum_{s<j} C(n,s) 2^-n, j=a-v3(k)")
a=4; m=81; M=Pmat(m); xs=np.arange(m)
for n in (6,12,20):
    Pn=np.linalg.matrix_power(M,n); worst={}
    for k in range(1,m):
        j=a-v(k,3); chi=np.exp(2j*np.pi*k*xs/m); y=Pn@chi
        # best constant: center of real/imag ranges; err measured as max deviation from the mean of the extremes
        osc=max((y.real.max()-y.real.min())/2,(y.imag.max()-y.imag.min())/2)
        worst[j]=max(worst.get(j,0),osc)
    print(" n=%d"%n," ".join("j=%d osc<=%.3e bound %.3e"%(j,worst[j],sum(math.comb(n,s) for s in range(j))/2**n) for j in sorted(worst)))
print("=== C. spectrum of P_c on Z/3^a independent of the additive constant c (a=3); stationary measures differ")
def sortedev(M): e=np.linalg.eigvals(M); return sorted(e,key=lambda z:(round(abs(z),9),round(np.angle(z),9)))
E1=sortedev(Pmat(27,3,1))
for c in (-1,5,7):
    Ec=sortedev(Pmat(27,3,c)); print(" c=%d max eigenvalue-multiset difference vs c=1: %.2e"%(c,max(abs(np.array(E1)-np.array(Ec)))))
def cyc(c):
    seen=set(); out=[]
    for s in range(1,200):
        x=s; 
        for _ in range(500): x = x//2 if x%2==0 else (3*x+c)//2
        orb=[]; y=x
        while y not in orb: orb.append(y); y = y//2 if y%2==0 else (3*y+c)//2
        out.append(tuple(sorted(orb)))
    return sorted(set(out))
print(" shortcut cycles reached from 1..199: 3x+1:",[o for o in cyc(1)]," 3x-1:",[o for o in cyc(-1)])
print("=== D. survivor-bias field u (as nodal_obstruction_audit.field): ternary level decomposition, sign inheritance, directed evolution")
from terminal_residue_scaleL_lib import run
def field(L,a):
    S,A,m=run(L,a); N=sum(sum(vv) for vv in S.values()); u=[F(0)]*m
    for k in S:
        sk=sum(S[k]); ak=sum(A[k])
        for r in range(m): u[r]+=F(S[k][r],N)-F(sk,N)*F(A[k][r],ak)
    return np.array([float(t) for t in u]),m
def comps(sign,m):
    adj={}
    i2=pow(2,-1,m)
    par=list(range(m))
    def fd(x):
        while par[x]!=x: par[x]=par[par[x]]; x=par[x]
        return x
    for x in range(m):
        for y in ((i2*x)%m,(i2*(3*x+1))%m):
            if sign[x]!=0 and sign[x]==sign[y]: par[fd(x)]=fd(y)
    cs={}
    for x in range(m):
        if sign[x]!=0: cs.setdefault(fd(x),sign[x])
    return sum(1 for s in cs.values() if s>0),sum(1 for s in cs.values() if s<0)
for L in (200,460):
  for a in (1,2,3,4):
    u,m=field(L,a); U=np.fft.fft(u)/m; lev={}
    for k in range(m):
        j=0 if k==0 else a-v(k,3); lev[j]=lev.get(j,0)+abs(U[k])**2
    tot=sum(lev.values())
    # sign purity: fraction of units whose sign equals majority sign in class mod 3^j
    pur=[]
    for j in range(1,a):
        cl={}
        for x in range(m):
            if x%3 and u[x]!=0: cl.setdefault(x%3**j,[]).append(np.sign(u[x]))
        agree=sum(abs(sum(s)) for s in cl.values()); n_=sum(len(s) for s in cl.values()); pur.append(agree/n_)
    M=Pmat(m); y=u.copy(); info=[]
    for n in range(1,61):
        y=M@y
        if n in (1,2,3,5,10,20,40,60):
            pc,nc=comps(np.sign(np.where(abs(y)>1e-14*abs(u).max(),y,0)),m); info.append("n=%d amp*2^n=%.3g comps(+,-)=(%d,%d)"%(n,np.linalg.norm(y)*2**n,pc,nc))
    print("L=%d a=%d: level energy share %s ; sign purity mod 3^j (j=1..a-1) %s"%(L,a,{j:round(lev[j]/tot,4) for j in sorted(lev)},[round(p,3) for p in pur]))
    print("    directed P^n u: "+"; ".join(info),flush=True)
print("=== E. odd primes: filtration spectrum, cycle structure, minimal-polynomial test, amplification")
cfg={3:5,5:4,7:3,11:2,13:2,17:2,31:2}
for p,amax in cfg.items():
    for a in range(1,amax+1):
        m=p**a
        if m>1400: continue
        M=Pmat(m,p,1); ev=np.linalg.eigvals(M)
        cl=[1.0+0j]; cyc_counts=[]
        for j in range(1,a+1):
            mj=p**j; l=order(2,mj); ncyc=(mj-mj//p)//l; cyc_counts.append((j,l,ncyc))
            for _ in range(ncyc): cl+= [0.5*np.exp(2j*np.pi*t/l) for t in range(l)]
        cl=list(cl); err=0; rem=cl[:]
        for e in ev:
            kk=int(np.argmin([abs(e-c) for c in rem])); err=max(err,abs(e-rem[kk])); rem.pop(kk)
        # minimal polynomial test (Q-2)(Q^Mo-I)f ~ 0 mod prime, Mo = order of 2 mod p^a
        Mo=order(2,m); pr=2305843009213693951; i2=pow(2,-1,m); xs=np.arange(m); i0=(i2*xs)%m; i1=(i2*(p*xs+1))%m
        f=rng.integers(0,pr//4,size=m,dtype=np.int64); g=f.copy()
        for _ in range(Mo): g=(g[i0]+g[i1])%pr
        d=(g-f)%pr; const_ok=bool((d==d[0]).all())
        print("p=%d a=%d m=%d cycles(level,len,count)=%s spectrum-match err=%.1e; Q^M f-f constant (M=ord=%d): %s"%(p,a,m,cyc_counts,err,Mo,const_ok),flush=True)
        if m<=800:
            w,V=np.linalg.eig(M); Vn=V/np.linalg.norm(V,axis=0)
            wl,Ul=np.linalg.eig(M.T); k=np.argmin(abs(wl-1)); mu=np.real(Ul[:,k]); mu/=mu.sum()
            n=40; Pn=np.linalg.matrix_power(M,n); D=Pn-np.outer(np.ones(m),mu)
            print("      cond(eigbasis)=%.3g  2^n||P^n-1mu||_inf(n=40)=%.3g  mu min=%.2e"%(np.linalg.cond(Vn),2**n*abs(D).sum(1).max(),mu.min()))
print("=== F. exact density theorem: average of f(T^k(n) mod 3^a) over n=x mod 3^a, n mod 2^k complete, equals (P^k f)(x)")
for (a,k) in ((2,10),(3,12)):
    m=3**a; M=Pmat(m); f=np.array([random.Random(5).random() for _ in range(m)]); f=np.random.default_rng(3).random(m)
    Pk=np.linalg.matrix_power(M,k)@f; worst=0
    for x in range(m):
        s=0.0
        for t in range(2**k):
            # n = unique integer in [0, 2^k 3^a) with n=x mod 3^a and n=t mod 2^k (CRT)
            n=x+m*((t-x)*pow(m,-1,2**k)%2**k)
            y=n
            for _ in range(k): y = y//2 if y%2==0 else (3*y+1)//2
            s+=f[y%m]
        worst=max(worst,abs(s/2**k-Pk[x]))
    print("a=%d k=%d max_x |orbit average - (P^k f)(x)| = %.2e"%(a,k,worst),flush=True)
print("DONE")
