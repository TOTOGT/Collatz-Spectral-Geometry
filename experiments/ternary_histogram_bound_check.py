"""Phase VII-G audit at (q,r,L)=(4,3,96): N(y)=#{(X1,X2,X3) in I1xI2xI3 : 2^X3-2^X2 = 3*2^X1+9+27y (mod 3^7)} = sum_{X1} H(2^X1+3+9y mod 729),
H(t)=#{(X2,X3): 2^X3-2^X2 = 3t (mod 2187)}.  Lower bound at ternary depth k: group the 96 values 2^X1 by class mod 3^k (distinct mod 729 because ord(2)=486>96);
for target y the 96 evaluation points t=2^X1+3+9y are distinct residues mod 729, n_c of them in class c; hence N(y) >= sum_c (sum of the n_c smallest H over t=c mod 3^k).
Exact integers throughout; direct full-assignment enumeration used as the cross-check."""
import numpy as np
q,r,L=4,3,96; N=3**(q+r); M=729
I1=range(L,2*L); I2=range(2*L,3*L); I3=range(3*L,4*L)
assert len({pow(2,x,M) for x in I1})==L
H=np.zeros(M,dtype=np.int64)
for x2 in I2:
    for x3 in I3:
        d=(pow(2,x3,N)-pow(2,x2,N))%N
        if d%3==0: H[(d//3)%M]+=1
print("pair evaluations:",L*L,"; sum H =",int(H.sum()))
pw=[pow(2,x,M) for x in I1]
def bound(y,k):
    mod=3**k; cls={}
    for a in pw: cls.setdefault((a+3+9*y)%mod,[]).append(a)
    tot=0
    for c,lst in cls.items():
        vals=sorted(int(H[t]) for t in range(c,M,mod))
        assert len(lst)<=len(vals)
        tot+=sum(vals[:len(lst)])
    return tot
exact=[sum(int(H[(a+3+9*y)%M]) for a in pw) for y in range(3**q)]
print("exact N(y) from H: min",min(exact),"max",max(exact))
# direct enumeration cross-check (no H): all 96^3 assignments
F=(-3*np.array([pow(2,x,N) for x in I1])[:,None,None]-np.array([pow(2,x,N) for x in I2])[None,:,None]+np.array([pow(2,x,N) for x in I3])[None,None,:])%N
h=np.bincount(F.ravel(),minlength=N); direct=[int(h[(9+27*y)%N]) for y in range(3**q)]
print("direct enumeration equals the H-based exact counts for all 81 targets:",direct==exact)
prev=0
for k in range(1,7):
    b=[bound(y,k) for y in range(3**q)]; m=min(b)
    print("depth k=%d (mod %d): certified minimum over the 81 targets = %d"%(k,3**k,m)); assert m>=prev and all(bound_y<=e for bound_y,e in zip(b,exact)); prev=m
print("class sizes: t = 1 mod 3 entries",len(range(1,M,3)),", t = 2 mod 3 entries",len(range(2,M,3)))
print("k=1 pieces:",[sum(sorted(int(H[t]) for t in range(c,M,3))[:48]) for c in (1,2)])
