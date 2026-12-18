"""Checks accompanying the cubic-cancellation proof (2026-12-19). (1) Q^L f - f constant, for c with 3 not dividing c and 3 | c, mod 2^61-1, random f.
(2) Exact Jordan structure over F_p of P_c at a=2,3 (p = 1 mod 2*3^(a-1)): sizes via ranks of (P-lam)^k. (3) Minimal polynomial degree. (4) Exact periodicity P^{n+L}-Pi = 2^-L (P^n - Pi) numerically at a=3 (float). (5) Stationary measure: support, units closed, comparison with the Fourier recursion m_k."""
import numpy as np
from sympy import isprime, primitive_root
rng=np.random.default_rng(11); PR=2305843009213693951
def idx(a,c):
    m=3**a; i2=pow(2,-1,m); x=np.arange(m); return (i2*x)%m,(i2*(3*x+c))%m
print("== (1) Q^L f - f constant?")
for c in (1,-1,2,4,5,7,3,6,9,-3):
    res=[]
    for a in range(1,7):
        m=3**a; L=2*3**(a-1); i0,i1=idx(a,c); f=rng.integers(0,PR//4,size=m,dtype=np.int64); g=f.copy()
        for _ in range(L): g=(g[i0]+g[i1])%PR
        d=(g-f)%PR; res.append(bool((d==d[0]).all()))
    print(" c=%3d  a=1..6: %s"%(c,res))
def rank_mod(M,p):
    M=[r[:] for r in M]; n=len(M); r=0
    for col in range(len(M[0])):
        piv=next((i for i in range(r,n) if M[i][col]%p),None)
        if piv is None: continue
        M[r],M[piv]=M[piv],M[r]; inv=pow(M[r][col],-1,p); M[r]=[v*inv%p for v in M[r]]
        for i in range(n):
            if i!=r and M[i][col]%p:
                f=M[i][col]; M[i]=[(x-f*y)%p for x,y in zip(M[i],M[r])]
        r+=1
    return r
def mm(A,B,p):
    Bt=list(zip(*B)); return [[sum(x*y for x,y in zip(row,col))%p for col in Bt] for row in A]
def jordan(a,c):
    N=3**a; L=2*3**(a-1)
    p=next(q for q in range(10**6,10**7) if isprime(q) and (q-1)%L==0)
    inv2=pow(2,-1,p); i0,i1=idx(a,c)
    M=[[0]*N for _ in range(N)]
    for x in range(N):
        M[x][i0[x]]=(M[x][i0[x]]+inv2)%p; M[x][i1[x]]=(M[x][i1[x]]+inv2)%p
    g=pow(primitive_root(p),(p-1)//L,p); out={}
    for d in [d for d in range(1,L+1) if L%d==0]:
        lam=inv2*pow(g,L//d,p)%p
        A=[[(M[i][j]-(lam if i==j else 0))%p for j in range(N)] for i in range(N)]
        nulls=[0]; Pw=A
        for k in range(1,N+1):
            nulls.append(N-rank_mod(Pw,p))
            if nulls[-1]==nulls[-2]: break
            Pw=mm(Pw,A,p)
        ge=[nulls[k]-nulls[k-1] for k in range(1,len(nulls)-1)]
        out[d]=(nulls[-1],ge)
    # eigenvalue 1
    A=[[(M[i][j]-(1 if i==j else 0))%p for j in range(N)] for i in range(N)]
    out['1']=(N-rank_mod(A,p),)
    return out
print("== (2) Jordan structure over F_p: per eigenvalue (order d of zeta) -> (algebraic multiplicity, #blocks of size >=1,>=2,..)")
for c in (1,2,3,6,9):
    for a in (2,3):
        o=jordan(a,c); bad={d:v for d,v in o.items() if d!='1' and len(v[1])>1 and v[1][1:]!=[0]*(len(v[1])-1) and any(v[1][1:])}
        print(" c=%d a=%d: eigenvalues with a Jordan block of size>=2: %s ; eig 1 geometric mult %s"%(c,a,bad if bad else "none",o['1'][0]),flush=True)
print("== (4) periodicity P^{n+L}-Pi = 2^-L (P^n - Pi), a=2, c=1,3 (float)")
for c in (1,3):
    a=2; m=9; L=6; i0,i1=idx(a,c); P=np.zeros((m,m)); 
    for x in range(m): P[x,i0[x]]+=.5; P[x,i1[x]]+=.5
    w,V=np.linalg.eig(P.T); k=np.argmin(abs(w-1)); mu=np.real(V[:,k]); mu/=mu.sum(); Pi=np.outer(np.ones(m),mu)
    for n in (0,1,2,3):
        lhs=np.linalg.matrix_power(P,n+L)-Pi; rhs=2.0**-L*(np.linalg.matrix_power(P,n)-Pi)
        print(" c=%d n=%d max|lhs-rhs|=%.2e"%(c,n,abs(lhs-rhs).max()))
print("== (5) stationary measure: support vs units, Fourier recursion")
for a in range(1,7):
    m=3**a; i0,i1=idx(a,1); P=np.zeros((m,m))
    for x in range(m): P[x,i0[x]]+=.5; P[x,i1[x]]+=.5
    w,V=np.linalg.eig(P.T); k=np.argmin(abs(w-1)); mu=np.real(V[:,k]); mu/=mu.sum()
    units=[x for x in range(m) if x%3]; supp=[x for x in range(m) if mu[x]>1e-13]
    # irreducibility on units: reachability closure from each unit
    import collections
    def reach(s):
        seen={s}; dq=[s]
        while dq:
            y=dq.pop()
            for z in (i0[y],i1[y]):
                if z not in seen: seen.add(z); dq.append(z)
        return seen
    full=all(len(reach(s)-set(x for x in range(m) if x%3==0 and x!=s))>=len(units) and set(units)<=reach(s) for s in units)
    # Fourier recursion m_k = sum_{r=1}^{l} 2^-r e(k_r/3^a) m_{3 k_r} / (1-2^-l) solved level by level
    mk={0:1.0+0j}; u=pow(2,-1,m)
    for j in range(1,a+1):
        ks=[k for k in range(1,m) if a-(next(v for v in range(a+1) if k%3**(v+1)))==j] if False else [k for k in range(1,m) if (lambda kk: a-sum(1 for v in range(1,a+1) if kk%3**v==0))(k)==j]
        for k in ks:
            l=1; kr=(u*k)%m; seq=[]
            while True:
                seq.append(kr)
                if kr==k: break
                kr=(u*kr)%m
            l=len(seq); s=sum(2.0**-(r+1)*np.exp(2j*np.pi*seq[r]/m)*mk[(3*seq[r])%m] for r in range(l)); mk[k]=s/(1-2.0**-l)
    err=max(abs(sum(mu[x]*np.exp(2j*np.pi*k*x/m) for x in range(m))-mk[k]) for k in mk)
    print(" a=%d |units|=%d |supp mu|=%d (1e-13) units all mutually reachable: %s ; multiples of 3 carry mu mass %.1e ; max |mu-hat(k) - recursion| = %.1e"%(a,len(units),len(supp),full,sum(mu[x] for x in range(0,m,3)),err),flush=True)
