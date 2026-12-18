"""Exact survivor-weighted k-matched mod-3 bias for all L<=LMAX via alternating-sum recurrences (exact integers).
X_S(L,k)=B/A with B(L,k)=A(L-1,k-1)-B(L-1,k) (signed sum over trailing-even count E of (-1)^E); X_A=U/C, U(L,k)=C(L-1,k-1)-U(L-1,k).
bias(L)=sum_k A(L,k)*0.5*|X_A-X_S| / sum_k A(L,k). (a=1 terminal-residue TV = |P_S(E odd)-P_A(E odd)|.)"""
import sys, json, time
LMAX=int(sys.argv[1]) if len(sys.argv)>1 else 1320
t0=time.time()
def jmin(n): return 27*n//43+1
A_prev={0:1}; B_prev={}; C_prev=[1]; U_prev={}
bias={}; share_kmin={}
# sanity cross-check arrays kept only for small L
direct_check={}
for L in range(1,LMAX+1):
    # A row
    A={}
    for j in range(jmin(L),L+1):
        v=A_prev.get(j,0)+A_prev.get(j-1,0)
        if v: A[j]=v
    C=[1]*(L+1)
    for i in range(1,L): C[i]=C_prev[i-1]+C_prev[i]
    B={}; U={}
    for k in A:
        B[k]=A_prev.get(k-1,0)-B_prev.get(k,0)
        U[k]=C_prev[k-1]-U_prev.get(k,0)
    # note: B_prev/U_prev hold the previous row's values for k that were feasible at L-1; for k feasible at L, k is feasible at L-1 (43k>27L>27(L-1)) so defined (or 0 if k>L-1)
    totA=sum(A.values()); num=0.0
    for k,a in A.items():
        d=0.5*abs(U[k]/C[k]-B[k]/a)
        num+=d*(a/totA)
    bias[L]=num
    kmn=jmin(L); share_kmin[L]=A[kmn]/totA if kmn in A else 0.0
    if L<=14:
        direct_check[L]={k:(A[k],B[k]) for k in A}
    A_prev,B_prev,C_prev,U_prev=A,B,C,U
print("done in %.1fs"%(time.time()-t0))
json.dump({"bias":bias,"share_kmin":share_kmin},open("bias_exact_tables.json","w"))
for L in (460,503,890,1320):
    if L<=LMAX: print("L=%d  s0=%d  bias=%.6f  share(kmin)=%.4f"%(L,43*jmin(L)-27*L,bias[L],share_kmin[L]))
