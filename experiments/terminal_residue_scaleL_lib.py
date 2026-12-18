"""Item 4 at larger L: survivors of slope test (43k_j>27j, j<=L) vs all words, k-matched, terminal residue c_w=C_w*2^-L mod 3^a.
Exact integer DP over (B mod 3^a, k, alive). Reports weighted k-matched TV and survivor-weighted TV vs all-words (unmatched)."""
import sys
def run(L,a):
    m=3**a; inv=pow(pow(2,L,m),-1,m)
    cur={(0,0,True):1}
    for t in range(L):
        p=pow(2,t,m); nxt={}
        for (B,k,al),v in cur.items():
            for b in (0,1):
                B2=(3*B+p)%m if b else B; k2=k+b
                key=(B2,k2,al and 43*k2>27*(t+1)); nxt[key]=nxt.get(key,0)+v
        cur=nxt
    S={};A={}
    for (B,k,al),v in cur.items():
        if k<a: continue
        r=(B*inv)%m
        A.setdefault(k,[0]*m)[r]+=v
        if al: S.setdefault(k,[0]*m)[r]+=v
    return S,A,m
def tv(x,y):
    sx=sum(x);sy=sum(y); return 0.5*sum(abs(a/sx-b/sy) for a,b in zip(x,y))
def _main():
  for L in (24,48,96,200,460):
      for a in (1,2,3):
          S,A,m=run(L,a)
          ns=sum(sum(v) for v in S.values())
          km=sum(tv(S[k],A[k])*sum(S[k]) for k in S)/ns
          Sall=[sum(S[k][r] for k in S) for r in range(m)]; Aall=[sum(A[k][r] for k in A) for r in range(m)]
          kmax=max(S); 
          print("L=%3d a=%d survivors=%.3e kmatchedTV=%.4f unmatchedTV=%.4f  TV at kmax=%d: %.4f (n=%d)"%(L,a,ns,km,tv(Sall,Aall),kmax,tv(S[kmax],A[kmax]),sum(S[kmax])),flush=True)

if __name__=='__main__': _main()
