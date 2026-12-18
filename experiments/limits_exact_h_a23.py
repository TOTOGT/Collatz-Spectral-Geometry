"""a=1,2,3 class limits with the exact h (extended linearly beyond s=3000), classes s0=7 and 31; plus identities: reduction A(n,k)=u_n(s)/(p^k q^(n-k)) and ladder duality (brute force)."""
import numpy as np, itertools
import joint_residue_limit as J
h0=np.load("h_exact.npy"); a=(h0[3000]-h0[2000])/1000.0; b0=h0[3000]-a*3000
hh=np.concatenate([h0[:3001],a*np.arange(3001,40001)+b0]); J.h=hh
for a_ in (1,2,3):
    E,D,c,m=J.cvals(a_)
    print("a=%d (mod %d): s0=7 limit %.9f   s0=31 limit %.9f"%(a_,m,J.limit_tv(7,a_,E,D,c,m),J.limit_tv(31,a_,E,D,c,m)),flush=True)
# identities
def Atab(N):
    A=[dict() for _ in range(N+1)]; A[0][0]=1
    for n in range(N):
        for j,v in A[n].items():
            for j2 in (j,j+1):
                if 43*j2>27*(n+1): A[n+1][j2]=A[n+1].get(j2,0)+v
    return A
A=Atab(16); bad=0; tot=0
for n in range(1,17):
    for k in range(0,n+1):
        s=43*k-27*n
        if s<=0: continue
        # u_n(s) counting weight: sum over words (positive prefix sums with steps +16 (odd), -27 (even))  p^k q^(n-k) each
        # ladder duality: reversed word R_j=S_n-S_{n-j}: all j<n satisfy R_j<R_n
        cnt_dual=0
        for w in itertools.product((0,1),repeat=n):
            if sum(w)!=k: continue
            R=[0]
            for b in reversed(w): R.append(R[-1]+(16 if b else -27))
            if all(R[j]<R[n] for j in range(n)): cnt_dual+=1
        tot+=1; bad+= cnt_dual!=A[n].get(k,0)
print("ladder duality (words with positive prefix sums <-> reversed words for which n is a strict ascending ladder epoch): %d (n,k) cases, mismatches %d"%(tot,bad))
