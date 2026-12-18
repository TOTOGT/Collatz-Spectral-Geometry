"""Numerical test (floating point, tol 1e-7) of steps 15-17 of the Ramanujan/Jordan chapter, on the ACTUAL matrix Q, a<=4:
 for every eigenvalue lambda=psi(u), P = spectral (Riesz) projector of Q at lambda, nodes e_(j,t)=phi^{(j)}_t.
 (i)  P e_n, n in tower T_lambda, are independent (k_n).
 (ii) D k_(j,psi)=(Q-lambda)P e_(j,psi) = 3 psi(u) R_j(c) k_(j-1,psi)  [0 if node (j-1,psi) absent or j=1].
 (iii) for the first-step nodes n'=(j-1,psi*theta), theta nontrivial and allowed: P e_{n'} = 0  (the claim of step 16)."""
import numpy as np
def e(x): return np.exp(2j*np.pi*x)
def v3(c,a):
    if c%(3**a)==0: return 10**6
    v=0
    while c%3==0: c//=3; v+=1
    return v
def run(a,c):
    N=3**a; u=pow(2,-1,N); b=v3(c,a)
    Q=np.zeros((N,N),complex)
    for x in range(N): Q[x,(u*x)%N]+=1; Q[x,(u*(3*x+c))%N]+=1
    xs=np.arange(N); chi=lambda k:e(k*xs/N)
    phi=lambda j:2*3**(j-1)
    ind={}
    for j in range(1,a+1):
        M=3**j; d={}; v=1
        for k in range(phi(j)): d[v]=k; v=(v*2)%M
        ind[j]=d
    psi=lambda j,t,r: e(t*ind[j][r%(3**j)]/phi(j))
    V={(j,t):sum(np.conj(psi(j,t,r))*chi(3**(a-j)*r) for r in range(3**j) if r%3) for j in range(1,a+1) for t in range(phi(j))}
    V[(0,0)]=chi(0)
    # eigenvalue of node (j,t): psi_t(u); the character as a character mod 3^a: index s mod phi(a), s=t*phi(a)/phi(j)
    lam=lambda j,t: e(t*ind[j][u%(3**j)]/phi(j))
    eigs={}
    for (j,t) in V:
        if j==0: continue
        s=(t*phi(a)//phi(j))%phi(a); eigs.setdefault(s,[]).append((j,t))
    bad=0; checked=0
    for s,tower in eigs.items():
        j0,t0=tower[0]; L=lam(j0,t0)
        rho=0.04; Mpts=96; P=np.zeros((N,N),complex)       # Riesz projector by trapezoid rule on a circle (spacing between eigenvalues >= 0.1 for a<=4)
        for kk in range(Mpts):
            z=L+rho*np.exp(2j*np.pi*kk/Mpts)
            P+=(rho*np.exp(2j*np.pi*kk/Mpts))*np.linalg.inv(z*np.eye(N)-Q)/Mpts
        assert abs(np.trace(P)-len(tower))<1e-6, (a,c,s,np.trace(P),len(tower))
        D=(Q-L*np.eye(N))@P
        kv={n:P@V[n] for n in tower}
        Kmat=np.array([kv[n] for n in tower]).T
        assert np.linalg.matrix_rank(Kmat,tol=1e-7)==len(tower)       # (i)
        for (j,t) in tower:
            lhs=D@kv[(j,t)]
            if j>=2 and (j-1,(t*phi(j-1))//phi(j)) in kv and t*phi(j-1)%phi(j)==0:
                R=1.0 if j<=b else (-0.5 if j==b+1 else 0.0)
                rhs=3*lam(j,t)*R*kv[(j-1,(t*phi(j-1))//phi(j))]
            else: rhs=0*lhs
            checked+=1
            if np.linalg.norm(lhs-rhs)>1e-6*max(1,np.linalg.norm(Kmat)): bad+=1; print("CHAIN MISMATCH",a,c,s,j,t,np.linalg.norm(lhs-rhs))
        # (iii) first-step nodes with nontrivial allowed theta
        for (j,t) in tower:
            if j<2: continue
            for t2 in range(phi(j-1)):
                th=(-t+3*t2)%phi(j)
                if th==0: continue
                n2=(j-1,t2)
                C=np.vdot(V[n2],Q@V[(j,t)])/np.vdot(V[n2],V[n2])
                if abs(C)>1e-9:
                    checked+=1
                    if np.linalg.norm(P@V[n2])>1e-6: bad+=1; print("OFF-TOWER NONZERO",a,c,s,(j,t),n2,np.linalg.norm(P@V[n2]))
    return checked,bad
tot=0
for a,cs in ((3,(1,3,9,27,0,-3)),(4,(1,3,9,27,0,5,18))):
    for c in cs:
        ch,bad=run(a,c); tot+=bad; print(f"a={a} c={c}: checks {ch}, mismatches {bad}",flush=True)
print("total mismatches",tot)
