"""Search for toy parameters where the conductor-resolved collision test passes but the aggregate test fails, for the same split.
Reuses conductor_resolved_collision_check (exact integer D_A(t), E_A; floating negative control). Usage: python3 script q r ell"""
import sys, itertools, numpy as np
from conductor_resolved_collision_check import setup, make_C
def scan(q,r,ell):
    L,Q,N,vals=setup(q,r,ell); C=make_C(vals,L,Q); main=1.5*L**r
    cidx=np.arange(N); mask=(cidx%(3**q))!=0
    absS={m:abs(np.fft.ifft(np.bincount(vals[m],minlength=N).astype(float))*N) for m in vals}
    blocks=tuple(range(1,r+1)); rows=[]
    for k in range(1,r):
        for A in itertools.combinations(blocks,k):
            if 1 not in A: continue
            B=tuple(m for m in blocks if m not in A)
            DA=[3**t*C(A,t)-3**(t-1)*C(A,t-1) for t in range(r+1,Q+1)]
            DB=[3**t*C(B,t)-3**(t-1)*C(B,t-1) for t in range(r+1,Q+1)]
            EA=3**Q*C(A,Q)-3**r*C(A,r); EB=3**Q*C(B,Q)-3**r*C(B,r)
            assert sum(DA)==EA and sum(DB)==EB and min(DA+DB)>=0
            agg=(EA*EB)**0.5/main; cond=sum((a*b)**0.5 for a,b in zip(DA,DB))/main
            PA=np.prod([absS[m] for m in A],axis=0); PB=np.prod([absS[m] for m in B],axis=0)
            true=float((PA*PB)[mask].sum())/main
            assert true<=cond*(1+1e-9)<=agg*(1+1e-9)*(1+1e-9)
            # exact integer decision of each test: 4 E_A E_B < 9 L^(2r)  and  2 sum sqrt(D_A D_B) < 3 L^r  (second tested in floats; margins reported)
            rows.append((cond,agg,true,A,B,4*EA*EB<9*L**(2*r)))
    sep=[x for x in rows if x[0]<1<=x[1]]
    print("q,r,ell,L,Q =",q,r,ell,L,Q,"splits",len(rows))
    print(" best split by aggregate: agg %.5f (cond %.5f) A=%s"%(min(rows,key=lambda x:x[1])[1],min(rows,key=lambda x:x[1])[0],min(rows,key=lambda x:x[1])[3]))
    print(" best split by resolved:  cond %.5f (agg %.5f) A=%s"%(min(rows,key=lambda x:x[0])[0],min(rows,key=lambda x:x[0])[1],min(rows,key=lambda x:x[0])[3]))
    print(" min true/main over splits %.5f; passing agg %d, passing resolved %d, separating splits %d"%(min(x[2] for x in rows),sum(1 for x in rows if x[1]<1),sum(1 for x in rows if x[0]<1),len(sep)))
    for x in sep[:6]: print("  SEP cond %.5f agg %.5f true %.5f A=%s B=%s aggregate-exact-integer-test-passes=%s"%x)
if __name__=="__main__": scan(*map(int,sys.argv[1:4]))
