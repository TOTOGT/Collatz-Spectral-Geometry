"""Checks (floating point, small cases only) of four claims relayed by GPT on 2026-12-18.
1. (Q-2I)(Q^L-I)=0 for 3 not dividing c, L=2*3^(a-1), Q f(x)=f(ux)+f(u(3x+c)), u=2^-1 mod 3^a.
2. DFT of F(x)=e(b 2^x/3^tau) on Z/M, M=2*3^(tau-1): |F^(k)|^2 = 3^tau if 3 does not divide k, 0 if 3 | k, for 3 not dividing b, tau>=2.
3. Syracuse stationary law mod 3: P(X=1 mod 3)=1/3 (chain with maps x/2, (3x+1)/2).
4. Transient amplification max_{r<L} ||Q'^r|| (Q'=Q-2Pi) growth with a, c=1.
Not a proof of anything; no claim beyond the cases run."""
import numpy as np, cmath, math
def Qmat(a,c):
    N=3**a; u=pow(2,-1,N); Q=np.zeros((N,N))
    for x in range(N):
        Q[x,(u*x)%N]+=1; Q[x,(u*(3*x+c))%N]+=1
    return Q
print("claim 1")
for a in range(2,6):
    N=3**a; L=2*3**(a-1)
    for c in (1,2,4,5):
        Q=Qmat(a,c); I=np.eye(N)
        R=(Q-2*I)@(np.linalg.matrix_power(Q,L)-I)
        print(" a=%d c=%d max|entry|=%.3g"%(a,c,abs(R).max()))
print("claim 2")
worst=0
for tau in range(2,8):
    M=2*3**(tau-1); m3=3**tau
    for b in [1,2,4,5,7,8,10,11]:
        F=np.array([cmath.exp(2j*math.pi*((b*pow(2,x,m3))%m3)/m3) for x in range(M)])
        Fh=np.fft.fft(F)  # sum_x F(x) e(-kx/M)
        k=np.arange(M)
        want=np.where(k%3!=0,float(m3),0.0)
        worst=max(worst,float(abs(abs(Fh)**2-want).max()/m3))
print(" worst relative deviation over tau=2..7, 8 values of b:",worst)
print("claim 3")
for a in (1,2,3,4,5):
    N=3**a; u=pow(2,-1,N); P=np.zeros((N,N))
    for x in range(N):
        P[x,(u*x)%N]+=.5; P[x,(u*(3*x+1))%N]+=.5
    w,v=np.linalg.eig(P.T); i=np.argmin(abs(w-1)); pi=np.real(v[:,i]); pi/=pi.sum()
    print(" a=%d  mass(x=1 mod 3)=%.9f  mass(x=2 mod 3)=%.9f"%(a,sum(pi[x] for x in range(N) if x%3==1),sum(pi[x] for x in range(N) if x%3==2)))
print("claim 4 (c=1)")
for a in range(1,7):
    N=3**a; L=2*3**(a-1); Q=Qmat(a,1); P=Q/2
    w,v=np.linalg.eig(P.T); i=np.argmin(abs(w-1)); pi=np.real(v[:,i]); pi/=pi.sum()
    Pi=np.outer(np.ones(N),pi); Qp=Q-2*Pi
    cur=np.eye(N); m2=0; minf=0
    for r in range(L):
        m2=max(m2,np.linalg.norm(cur,2)); minf=max(minf,abs(cur).sum(axis=1).max()); cur=cur@Qp
    chk=np.linalg.norm(np.linalg.matrix_power(Qp,L)-(np.eye(N)-Pi),2) if N<=243 else float('nan')
    print(" a=%d L=%d max_r||Q'^r||_2=%.4f  max_r||Q'^r||_inf=%.4f  (Q'^L - (I-Pi) check %.2g)"%(a,L,m2,minf,chk))
