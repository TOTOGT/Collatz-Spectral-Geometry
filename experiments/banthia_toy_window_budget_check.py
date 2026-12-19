"""Small-parameter ANALOGUE of Banthia Thm 6.3 windows (NOT his parameters; floating point, toy only).
Sigma_m(c)=sum_{X in [mL,(m+1)L)} e_Q(c*u_m*2^X), u_m=-3^(r-1-m), Q=q+r, c over 0<=c<3^Q with 3^q not dividing c, m=1..r-2.
Per c: number of the r-2 windows with |Sigma_m|>delta*L. Compare the max over c with the generalized product budget
(3 delta)^(r-2-B) * 3^B < L/(6*3^q). Usage: python3 script q r ell delta"""
import numpy as np, sys
q,r,ell=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]); delta=float(sys.argv[4])
L=2*3**ell; Q=q+r; N=3**Q
assert L%6==0 and L<=2*3**(Q-1)
cs=np.array([c for c in range(N) if c%(3**q)],dtype=np.int64)
pw=np.array([pow(2,X,N) for X in range((r+1)*L)],dtype=np.int64)
cnt=np.zeros(len(cs),dtype=int); mx=0.0
for m in range(1,r-1):
    u=(-3**(r-1-m))%N
    ph=(pw[m*L:(m+1)*L]*u)%N
    S=np.zeros(len(cs),dtype=complex)
    for j in range(L): S+=np.exp(2j*np.pi*(((cs*ph[j])%N)/N))
    a=abs(S)/L; mx=max(mx,a.max()); cnt+=(a>delta)
print("q,r,ell,L,Q,delta:",q,r,ell,L,Q,delta,"num c:",len(cs))
print("distribution of #bad windows per c:",{k:int((cnt==k).sum()) for k in range(r-1)})
print("max over c of #bad windows:",cnt.max(),"; max |Sigma|/L:",mx)
rhs=L/(6*3**q)
for B in range(0,r-1):
    v=(3*delta)**(r-2-B)*3**B
    print("B=%d product %.4g %s rhs %.4g"%(B,v,"<" if v<rhs else ">=",rhs))
