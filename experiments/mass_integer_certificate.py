"""Integer supersolution certificate for the class-level stationary-mass recursion (Phase VIII-C).
Operator (c=1): (F w)(x) = sum_{k>=1, 2^k x = 1 mod 3} 2^-k * max{ w(y): y unit mod 3^j, y = (2^k x - 1)/3 mod 3^(j-1) }.
Truncated at K=54 terms; tail bounded by 2^-54 * max w. Integer arithmetic throughout.
w normalised to max S=10^12, 110 iterations, floor. Certificate: for every unit x,
  10^7 (V(x)+S) <= R * 2^54 * w(x),  V(x)=sum_{k=1}^{54} 2^(54-k) g(2^k x),
so F w <= (R/10^7) w exactly (tail included, since tail*2^54 <= max w = S).
V along the doubling cycle uses V(2x)=2V(x)-2^54 g(2x)+g(2^55 x).
Whether this yields M_a <= C rho^a rests on the paper induction (SLU record), not on this script."""
import numpy as np, sys, hashlib, json
K=54; S=10**12; D=10**7
def cert(j,iters=110):
    n=3**j; n1=n//3; L=2*n1
    xs=[1]*L
    for i in range(1,L): xs[i]=(xs[i-1]*2)%n
    assert len(set(xs))==L and all(x%3 for x in xs)   # 2 generates the units
    xs_np=np.array(xs)
    w=np.zeros(n,dtype=np.int64); w[xs_np]=S
    def V_of(w):
        gc=w.reshape(3,n1).max(axis=0); G=np.zeros(n,dtype=np.int64); G[1::3]=gc
        Gl=[int(G[x]) for x in xs]            # G along the cycle, index i <-> x_i
        V=[0]*L
        V[0]=sum((1<<(K-k))*Gl[k%L] for k in range(1,K+1))
        for i in range(L-1):
            V[i+1]=2*V[i]-(1<<K)*Gl[i+1]+Gl[(i+K+1)%L]
        return V
    for _ in range(iters):
        V=V_of(w); m=max(V)
        w=np.zeros(n,dtype=np.int64)
        for i,x in enumerate(xs): w[x]=(V[i]*S)//m
    V=V_of(w)
    assert min(int(w[x]) for x in xs)>0, "zero weight on a unit"
    R=max(-(-(D*(V[i]+S))//((1<<K)*int(w[x]))) for i,x in enumerate(xs))
    # exact re-check
    ok=all(D*(V[i]+S)<=R*(1<<K)*int(w[x]) for i,x in enumerate(xs))
    h=hashlib.sha256(w.tobytes()).hexdigest()
    return R,ok,h,int(w.max()),int(w[xs_np].min())
if __name__=="__main__":
    lo,hi=int(sys.argv[1]),int(sys.argv[2]); rec=[]
    for j in range(lo,hi+1):
        R,ok,h,mx,mn=cert(j)
        print("j=%d  R=%d  rho<=%.7f  exact_check=%s  w_max=%d w_min=%d sha256(w)=%s"%(j,R,R/D,ok,mx,mn,h),flush=True)
