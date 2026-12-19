"""Phase VII-K audit (independent). r=4 blocks: F = -9*2^X1 -3*2^X2 -2^X3 +2^X4, covering equation S := 2^X4 - 2^X3 - 3*2^X2 = 9*(2^X1+3+9y) (mod 3^(Q)), so the
three-window histogram is H(t) = #{(X2,X3,X4) in I2 x I3 x I4 : S = 9t (mod 3^(m+2)), v_3(S)=2} for t a unit mod 3^m (here m=6, t mod 729).
Relative coordinates u=X3-X2, v=X4-X2: S = 2^X2 * c(u,v), c = 2^v - 2^u - 3 (an exact integer identity, 2^X2 a unit, so v_3(S)=v_3(c)).
For fixed (u,v) the admissible X2 form an interval; per parity the values X2 = w0 + 2k give t = (2^w0 c/9) 4^k, a run of consecutive discrete logs base 4.
The coverage function of the runs (computed by endpoint sweep and by expansion) is compared with exhaustive enumeration at every unit residue."""
import numpy as np, sys
m=6; MOD=3**m; P=3**(m-1); inv2=pow(2,-1,MOD)
def dlog4(a):
    assert a%3==1
    k=0
    for j in range(2,m+1):
        for i in range(3):
            kk=k+i*3**(j-2)
            if pow(4,kk,3**j)==a%3**j: k=kk; break
        else: raise AssertionError
    return k
def pos(t):
    c=t%3
    return c, dlog4(t%MOD if c==1 else (t*inv2)%MOD)
def v3(n):
    k=0
    while n%3==0: n//=3; k+=1
    return k
def check(L):
    W=3**(m+2)
    p2=[pow(2,x,W) for x in range(5*L)]
    # exhaustive
    A2=np.array(p2[2*L:3*L]); A3=np.array(p2[3*L:4*L]); A4=np.array(p2[4*L:5*L])
    S=(A4[None,None,:]-A3[None,:,None]-3*A2[:,None,None])%W
    S=S.ravel(); S=S[(S%9==0)&((S//9)%3!=0)]
    Hb=np.bincount((S//9)%MOD,minlength=MOD)
    # runs
    runs={1:[],2:[]}; nruns=0
    for u in range(1,2*L):
        for v in range(1,3*L):
            lo=max(2*L,3*L-u,4*L-v); hi=min(3*L-1,4*L-1-u,5*L-1-v)
            if lo>hi: continue
            c=2**v-2**u-3
            if v3(c)!=2: continue
            c9=(c//9)%MOD
            for par in (0,1):
                w0=lo if lo%2==par else lo+1
                if w0>hi: continue
                ell=(hi-w0)//2+1
                t0=(pow(2,w0,MOD)*c9)%MOD; cl,s=pos(t0); runs[cl].append((s,ell)); nruns+=1
    mism=0
    for cl in (1,2):
        cover=np.zeros(P,dtype=np.int64)
        for s,l in runs[cl]:
            for k in range(l): cover[(s+k)%P]+=1
        base=1 if cl==1 else 2
        mism+=sum(1 for k in range(P) if int(Hb[(base*pow(4,k,MOD))%MOD])!=int(cover[k]))
    return len(A2)**3,nruns,mism,int(Hb.sum())
print("r=4 blocks; histogram over (X2,X3,X4); columns: window length L, exhaustive assignments, admissible runs (u,v,parity), histogram mismatches over all 486 unit residues, sum of unit-class counts")
for L in (6,12,18,24,30):
    print(L,*check(L))
