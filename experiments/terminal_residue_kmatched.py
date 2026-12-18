"""Item 4 control: compare terminal residue c_w mod 3^a of slope-test survivors vs ALL words with the SAME odd-count k.
If the survivor/all difference vanishes after k-matching, the dependence is only the k-bias of the slope test (mechanical), not new structure."""
import numpy as np
L=24
def run(a):
    m=3**a; inv=pow(2**L,-1,m)
    cur={(0,0,True):1}
    for t in range(L):
        nxt={}; p=pow(2,t,m)
        for (B,k,al),v in cur.items():
            for b in (0,1):
                B2=(3*B+p)%m if b else B; k2=k+b
                key=(B2,k2,al and 43*k2>27*(t+1)); nxt[key]=nxt.get(key,0)+v
        cur=nxt
    S={};A={}
    for (B,k,al),v in cur.items():
        if k<a: continue
        r=(B*inv)%m
        A.setdefault(k,np.zeros(m))[r]+=v
        if al: S.setdefault(k,np.zeros(m))[r]+=v
    return S,A
for a in (1,2,3):
    S,A=run(a); m=3**a
    num=0.0; tot=0.0; rows=[]
    for k in sorted(S):
        s=S[k]; al=A[k]
        tv=0.5*np.abs(s/s.sum()-al/al.sum()).sum()
        # multinomial noise level for TV with n=s.sum() draws on the support of al
        rng=np.random.default_rng(1); p=al/al.sum()
        nz=np.mean([0.5*np.abs(rng.multinomial(int(s.sum()),p)/s.sum()-p).sum() for _ in range(20)])
        rows.append((k,int(s.sum()),tv,nz)); num+=tv*s.sum(); tot+=s.sum()
    print("a=%d  k-matched weighted TV(surv|k vs all|k)=%.4f"%(a,num/tot))
    for r in rows[::3]: print("   k=%2d n=%7d TV=%.4f noise=%.4f"%r)
