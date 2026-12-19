"""Phase VIII-B audit (c=1): exact digit-witness loss, M_a/2 claim, 40/63 contraction, combined bound.
Floating point (power iteration for pi_a); the digit test uses exact integer arithmetic."""
import numpy as np, scipy.sparse as sp
from fractions import Fraction as F
sig2={1:0.5**2,2:0.981924**2,3:0.997193**2,4:0.998636**2,5:0.999349**2,6:0.999669**2,7:0.999848**2,8:0.999921**2}
def pi_of(a):
    n=3**a; u=pow(2,-1,n); x=np.arange(n)
    r=np.concatenate([x,x]); c=np.concatenate([(u*x)%n,(u*(3*x+1))%n])
    PT=sp.csr_matrix((np.full(2*n,0.5),(c,r)),shape=(n,n))   # pi' = PT pi
    p=np.full(n,1.0/n)
    for _ in range(400):
        q=PT@p
        if np.abs(q-p).max()<1e-17: p=q;break
        p=q
    return p/p.sum(),u
def fdigit(z):
    if z==0: return 0
    while z%3==0: z//=3
    return 1 if z%3==1 else 0
M={}; prev=None
print("a  M_a  M_a*2^a  M_a/M_{a-1}  40/63  loss_direct  loss=pi(x*)/4  pi(x*)<=M/2  Var  bound1=3969/1888*M  bound2=1323/944(40/63)^(a-1)  1-sig2(num)")
for a in range(2,11):
    p,u=pi_of(a); n=3**a; Ma=p.max(); M[a]=Ma
    q=pow(4,-1,n); f=np.array([fdigit((y+q)%n) for y in range(n)])
    xs=np.arange(n); fa=f[(u*xs)%n]; fb=f[(u*(3*xs+1))%n]
    loss=0.25*float((p*(fa-fb)**2).sum())
    xstar=(2*3**(a-1)-u)%n; lx=0.25*p[xstar]
    pm=float((p*f).sum()); V=pm*(1-pm)
    b1=3969/1888*Ma; b2=1323/944*(40/63)**(a-1)
    ratio=Ma/M[a-1] if a-1 in M else float('nan')
    print(a,"%.6g %.5f %.4f %.4f %.4e %.4e %s %.5f %.4e %.4e %s"%(Ma,Ma*2**a,ratio,40/63,loss,lx,p[xstar]<=Ma/2+1e-15,V,b1,b2,("%.3e"%(1-sig2[a]) if a in sig2 else "-")),
      "loss==pi(x*)/4:",abs(loss-lx)<1e-14, "loss/V<=b1:",loss/V<=b1, "b1<=b2:",b1<=b2*(1+1e-12), "x*mod3=",xstar%3)
    M[a]=Ma
    if a==2: M[1]=2/3; 
