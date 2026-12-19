"""Stationary L2(pi) contraction of P f(x) = (f(x/2) + f((3x+c)/2))/2 on Z/3^a (c=1).
Checks: (1) the exact identity ||f||^2-||Pf||^2 = 1/4 sum pi(x)|f(x/2)-f((3x+1)/2)|^2;
(2) sigma_a = norm of P on mean-zero L2(pi); (3) norms of P^k; (4) extremizer structure.
Floating point; a<=8 only. Run: python3 stationary_contraction_check.py"""
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sla
def P(a,c=1):
    n=3**a; u=pow(2,-1,n); r=[];cc=[]
    for x in range(n): r+=[x,x]; cc+=[(u*x)%n,(u*(3*x+c))%n]
    return sp.csr_matrix((np.full(2*n,0.5),(r,cc)),shape=(n,n))
def stat(M):
    n=M.shape[0]; pi=np.ones(n)/n; L=0.5*(sp.identity(n)+M)
    for _ in range(20000):
        new=L.T@pi
        if np.abs(new-pi).sum()<1e-15: pi=new; break
        pi=new
    return pi/pi.sum()
def v3(k,a):
    if k==0: return a
    v=0
    while k%3==0: k//=3; v+=1
    return v
print("PART 1: sigma_a and identity check")
print("a n supp sigma 1-sigma^2 (1-sigma^2)*2^a identity_err")
keep={}
for a in range(1,9):
    n=3**a; M=P(a); pi=stat(M); supp=np.where(pi>1e-14)[0]; m=len(supp)
    Ms=M[supp][:,supp]; assert abs(Ms.sum(axis=1)-1).max()<1e-12
    p=pi[supp]; p/=p.sum(); v=np.sqrt(p); S=sp.diags(np.sqrt(p))@Ms@sp.diags(1/np.sqrt(p))
    if m<=2200:
        Sd=S.toarray(); Sd=Sd-np.outer(Sd@v,v); U,s,Vt=np.linalg.svd(Sd); sig=s[0]; g=Vt[0]
    else:
        def mv(x):
            x=np.asarray(x).ravel(); return S@(x-v*(v@x))
        def rmv(x):
            x=np.asarray(x).ravel(); y=S.T@x; return y-v*(v@y)
        Op=sla.LinearOperator((m,m),matvec=mv,rmatvec=rmv,dtype=float)
        U,s,Vt=sla.svds(Op,k=1); sig=s[0]; g=Vt[0]
    f=g/np.sqrt(p); rf=np.random.default_rng(1).standard_normal(m); rf-=p@rf
    lhs=p@(rf**2)-p@((Ms@rf)**2); idx={s_:i for i,s_ in enumerate(supp)}; u=pow(2,-1,n)
    fa=np.array([rf[idx[(u*x)%n]] for x in supp]); fb=np.array([rf[idx[(u*(3*x+1))%n]] for x in supp])
    rhs=0.25*p@((fa-fb)**2)
    print(a,n,m,f"{sig:.6f}",f"{1-sig**2:.6f}",f"{(1-sig**2)*2**a:.4f}",f"{abs(lhs-rhs):.1e}")
    keep[a]=(supp,f,p)
print("\nPART 2: norm of P^k on mean-zero L2(pi)")
for a in (4,5,6,7):
    n=3**a; M=P(a); pi=stat(M); supp=np.where(pi>1e-14)[0]; Ms=M[supp][:,supp].toarray(); p=pi[supp]; p/=p.sum(); v=np.sqrt(p)
    S=np.diag(np.sqrt(p))@Ms@np.diag(1/np.sqrt(p)); A=np.eye(len(p))-np.outer(v,v); out=[]
    for k in range(1,5*a+1):
        A=S@A
        if k in (1,2,a,2*a,3*a,4*a,5*a): out.append((k,round(float(np.linalg.norm(A,2)),4)))
    print(f"a={a}: (k, ||P^k||) {out}")
print("\nPART 3: extremizer structure (support, 3-adic closeness to y*=-1/4, conductor-level Fourier energy)")
for a in (5,6,7,8):
    supp,f,p=keep[a]; n=3**a; ystar=(-pow(4,-1,n))%n
    print(f"a={a}: support==units: {np.array_equal(supp,np.array([x for x in range(n) if x%3]))}")
    w=p*f**2; w/=w.sum(); bv={}; pm={}
    for x,wi,pp in zip(supp,w,p):
        j=v3((x-ystar)%n,a); bv[j]=bv.get(j,0)+wi; pm[j]=pm.get(j,0)+pp
    print("  f^2 pi-mass by v3(x-y*):",{j:round(float(bv[j]),4) for j in sorted(bv)})
    print("  pi mass by v3(x-y*):    ",{j:round(float(pm[j]),4) for j in sorted(pm)})
    full=np.zeros(n); full[supp]=f; e=np.abs(np.fft.fft(full))**2; e/=e.sum(); lv={}
    for k in range(n):
        t=0 if k==0 else a-v3(k,a); lv[t]=lv.get(t,0)+e[k]
    print("  Fourier energy by conductor level:",{t:round(float(lv[t]),4) for t in sorted(lv)})
