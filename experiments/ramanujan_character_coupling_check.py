"""Numerical check (complex floating point; tolerance 1e-9) of the multiplicative-character reduction of Q on Z/3^a:
 Q chi_k = chi_{uk} + e(c u k/3^a) chi_{3uk}, level j = a - v_3(k), frequencies k=3^{a-j} r, r unit mod 3^j (phi(3^j)=2*3^(j-1) of them);
 phi^{(j)}_t = sum_r conj(psi_t(r)) chi_{3^{a-j} r}, psi_t(2)=e(t/phi(3^j)) (2 is a primitive root mod 3^j).
 Claims tested against the ACTUAL matrix Q:
 (A) Q phi^{(j)}_t = psi_t(u) phi^{(j)}_t + sum_{t'} C phi^{(j-1)}_{t'} (level 0 = constant handled separately).
 (B) selection rule: C(psi->psi') != 0  iff  (f(theta)=0 and j<=b+1) or (f(theta)>=1 and f(theta)=j-b), theta = conj(psi)*psi'^{lift}, b=v_3(c).
 (C) for theta trivial: C = 3 psi(u) R_j(c) with R_j the normalised Ramanujan sum (1 if j<=b, -1/2 if j=b+1, 0 if j>b+1)."""
import numpy as np, math, sys
def e(x): return np.exp(2j*np.pi*x)
def v3(c,a):
    if c%(3**a)==0: return 10**6
    v=0
    while c%3==0: c//=3; v+=1
    return v
def run(a,c):
    N=3**a; u=pow(2,-1,N); b=v3(c,a)
    Q=np.zeros((N,N),complex)
    for x in range(N): Q[x,(u*x)%N]+=1; Q[x,(u*(3*x+c))%N]+=1   # (Qf)(x)=f(ux)+f(u(3x+c))
    xs=np.arange(N)
    def chi(k): return e(k*xs/N)
    ind={}                                   # discrete logs wrt 2 for each modulus 3^j
    for j in range(1,a+1):
        M=3**j; d={}; v=1
        for k in range(2*3**(j-1)): d[v]=k; v=(v*2)%M
        ind[j]=d
    phi=lambda j: 2*3**(j-1)
    def psi(j,t,r): return e(t*ind[j][r%(3**j)]/phi(j))
    def vec(j,t):
        return sum(np.conj(psi(j,t,r))*chi((3**(a-j))*r) for r in range(3**j) if r%3)
    V={(j,t):vec(j,t) for j in range(1,a+1) for t in range(phi(j))}
    nrm={k:np.vdot(v,v).real for k,v in V.items()}
    def cond(t_theta,j):
        t_theta%=phi(j)
        if t_theta==0: return 0
        f=1
        while (t_theta*phi(f))%phi(j)!=0: f+=1
        return f
    bad=0; checked=0; nz=0
    for j in range(2,a+1):
        for t in range(phi(j)):
            Qv=Q@V[(j,t)]
            lam=e(t*ind[j][u%(3**j)]/phi(j))      # psi_t(u)
            # residual after removing level-j diagonal part and all level j-1 components must be zero
            res=Qv-lam*V[(j,t)]
            assert abs(np.vdot(V[(j,t)],Qv)/nrm[(j,t)]-lam)<1e-9
            for t2 in range(phi(j)):
                if t2!=t: assert abs(np.vdot(V[(j,t2)],Qv))<1e-7
            for t2 in range(phi(j-1)):
                C=np.vdot(V[(j-1,t2)],Qv)/nrm[(j-1,t2)]; res=res-C*V[(j-1,t2)]
                f=cond(-t+3*t2,j)
                pred = (f==0 and j<=b+1) or (f>=1 and f==j-b)
                got=abs(C)>1e-9; checked+=1; nz+=got
                if pred!=got: bad+=1; print("SELECTION MISMATCH",a,c,j,t,t2,f,abs(C))
                if f==0:
                    R=1.0 if j<=b else (-0.5 if j==b+1 else 0.0)
                    lam2=e(t2*ind[j-1][u%(3**(j-1))]/phi(j-1))
                    if abs(C-3*lam2*R)>1e-9: bad+=1; print("COEFF MISMATCH",a,c,j,t,t2,C,3*lam2*R)
            assert np.linalg.norm(res)<1e-8, ("residual",a,c,j,t,np.linalg.norm(res))
    return checked,nz,bad
tot=0
for a,cs in ((3,(1,2,3,6,9,18,27,0,-3,4)),(4,(1,3,9,27,0,5,-9,18)),(5,(1,3,9,27,81,0,7,-27))):
    for c in cs:
        ch,nz,bad=run(a,c); tot+=bad
        print(f"a={a} c={c}: v3={v3(c,a) if v3(c,a)<10**5 else 'inf'}; pairs checked {ch}, nonzero couplings {nz}, mismatches {bad}",flush=True)
print("total mismatches",tot)
