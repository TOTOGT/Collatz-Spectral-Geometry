"""Numerical test (floating point) of the ALGEBRAIC route to the Jordan chains (GPT's proposal, 2026-12-18), on the ACTUAL matrix Q, a<=4.
Work in the node basis (columns V of characters phi_(j,t), plus the constant). Qn = V^{-1} Q V.
For each eigenvalue lambda with tower T: W = off-tower nodes reachable from T through nonzero entries of Qn; D = Qn - lambda I.
Checks: (0) Qn is triangular by level: entries only on the diagonal and from level j to level j-1; diagonal = A-eigenvalues;
 so the algebraic multiplicity of lambda is |T|. (1) no return: Qn[T rows, W cols] = 0 (so W is D-invariant). (2) D|_W invertible.
 (3) recursive construction y_{l0} = -D_W^{-1} r_{l0}, y_j = D_W^{-1}(w_j y_{j-1} - r_j), k_j = e_j + y_j, w_j = Qn[(j-1,psi), (j,psi)] (D e_j = w_j e_{j-1} + r_j):
 D k_j = w_j k_{j-1} (k_{l0-1}:=0) and D k_j = 0 for l0; independence of the k_j; (4) the k_j span ker D^|T|, so the chain is the Jordan structure.
It does NOT check the hand proof of the no-return property; it checks it numerically for the cases listed. Not a proof."""
import numpy as np
def e(x): return np.exp(2j*np.pi*x)
def run(a,c):
    N=3**a; u=pow(2,-1,N)
    Q=np.zeros((N,N),complex)
    for x in range(N): Q[x,(u*x)%N]+=1; Q[x,(u*(3*x+c))%N]+=1
    xs=np.arange(N); chi=lambda k:e(k*xs/N); phi=lambda j:2*3**(j-1)
    ind={}
    for j in range(1,a+1):
        M=3**j; d={}; v=1
        for k in range(phi(j)): d[v]=k; v=(v*2)%M
        ind[j]=d
    psi=lambda j,t,r: e(t*ind[j][r%(3**j)]/phi(j))
    nodes=[(0,0)]+[(j,t) for j in range(1,a+1) for t in range(phi(j))]
    V={(j,t):sum(np.conj(psi(j,t,r))*chi(3**(a-j)*r) for r in range(3**j) if r%3) for j in range(1,a+1) for t in range(phi(j))}
    V[(0,0)]=chi(0)
    Vm=np.array([V[n] for n in nodes]).T
    Qn=np.linalg.solve(Vm,Q@Vm); idx={n:i for i,n in enumerate(nodes)}
    lam=lambda j,t: 2.0 if j==0 else e(t*ind[j][u%(3**j)]/phi(j))
    lev=lambda n:n[0]
    bad=0;checked=0
    # (0) triangularity by level
    for n in nodes:
        for m in nodes:
            ent=Qn[idx[m],idx[n]]
            if abs(ent)>1e-8:
                ok=(m==n) or lev(m)==lev(n)-1
                if not ok: bad+=1; print("NOT LEVEL-TRIANGULAR",a,c,n,m,abs(ent))
    for n in nodes:
        if abs(Qn[idx[n],idx[n]]-lam(*n))>1e-8: bad+=1; print("DIAG MISMATCH",a,c,n)
    eigs={}
    for (j,t) in nodes:
        if j==0: continue
        s=(t*phi(a)//phi(j))%phi(a); eigs.setdefault(s,[]).append((j,t))
    for s,tower in eigs.items():
        tower=sorted(tower); L=lam(*tower[0]); T=set(tower)
        # reachable off-tower nodes
        W=set(); frontier=list(T)
        while frontier:
            n=frontier.pop()
            for m in nodes:
                if m!=n and abs(Qn[idx[m],idx[n]])>1e-8 and m not in T and m not in W:
                    W.add(m); frontier.append(m)
        # lam = L; (1) no return (T rows, W cols zero); also W columns land in W only
        for n in W:
            for m in nodes:
                if m!=n and abs(Qn[idx[m],idx[n]])>1e-8 and m not in W: bad+=1; print("W NOT INVARIANT",a,c,s,n,m)
        Wl=sorted(W); iw=[idx[n] for n in Wl]
        D=Qn-L*np.eye(len(nodes))
        DW=D[np.ix_(iw,iw)] if Wl else np.zeros((0,0))
        if Wl and np.linalg.cond(DW)>1e8: bad+=1; print("DW SINGULAR",a,c,s,np.linalg.cond(DW))
        # (3) recursion on the tower, by level
        ks={}; prev=None
        for (j,t) in tower:
            col=D[:,idx[(j,t)]]
            w=0; 
            if prev is not None and prev[0]==j-1: w=col[idx[prev]]
            r=col[iw] if Wl else np.zeros(0)
            # check that the tower rows of column are only w at prev
            for m in tower:
                if m!=prev and abs(col[idx[m]])>1e-8: bad+=1; print("EXTRA TOWER ENTRY",a,c,s,(j,t),m)
            ylast=ks[prev][1] if (prev is not None and w!=0) else np.zeros(len(Wl),complex)
            y=np.linalg.solve(DW,(w*ylast-r)) if Wl else np.zeros(0)
            k=np.zeros(len(nodes),complex); k[idx[(j,t)]]=1; k[iw]=y
            ks[(j,t)]=(k,y,w); 
            lhs=D@k
            rhs=w*ks[prev][0] if (prev is not None and w!=0) else np.zeros(len(nodes))
            checked+=1
            if np.linalg.norm(lhs-rhs)>1e-7: bad+=1; print("CHAIN MISMATCH",a,c,s,(j,t),np.linalg.norm(lhs-rhs))
            prev=(j,t)
        K=np.array([ks[n][0] for n in tower]).T
        if np.linalg.matrix_rank(K,tol=1e-7)!=len(tower): bad+=1; print("DEPENDENT",a,c,s)
    return checked,bad
tot=0
for a,cs in ((2,(1,3,0)),(3,(1,3,9,27,0,-3,5)),(4,(1,3,9,27,0,5,18,-9)),(5,(1,3,9,0))):
    for c in cs:
        ch,bad=run(a,c); tot+=bad; print(f"a={a} c={c}: tower checks {ch}, mismatches {bad}",flush=True)
print("total mismatches",tot)
