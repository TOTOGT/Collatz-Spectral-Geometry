"""Phase VII-I audit (independent implementation). (q,r,L)=(4,3,96), modulus 3^m with m=6 (t mod 729).
H(t)=#{(X2,X3) in [2L,3L) x [3L,4L): 2^X3-2^X2 = 3t mod 3^(m+1)}.  Write X3=X2+2h (the difference must be even), then
(2^X3-2^X2)/3 = 2^X2 * (4^h-1)/3 and v_3((4^h-1)/3)=v_3(h); for t a unit only 3 not| h contributes.  For fixed h and parity of X2 the admissible X2 form
a run of exactly min(h, L-h) same-parity values X2=w0+2k, so t = (2^w0 (4^h-1)/3) * 4^k: a run of consecutive discrete logs base 4 (4 generates {x = 1 mod 3} mod 3^m,
order 3^(m-1)); the class t = 2 mod 3 is the coset 2*{x=1 mod 3}.  Coverage of intervals on the cyclic group is computed by an endpoint sweep (no array of modulus size).
Discrete logs by ternary digit lifting.  Cross-checks against the brute-force pair histogram."""
import numpy as np
L=96; m=6; MOD=3**m; P=3**(m-1); BIG=3**(m+1)
def dlog4(a,m=m):
    assert a%3==1
    k=0
    for j in range(2,m+1):
        for i in range(3):
            kk=k+i*3**(j-2)
            if pow(4,kk,3**j)==a%3**j: k=kk; break
        else: raise AssertionError("lift failed")
    return k
inv2=pow(2,-1,MOD)
def pos(t):  # (class, position in Z/P)
    c=t%3
    return c, dlog4(t%MOD if c==1 else (t*inv2)%MOD)
def sweep(intervals,P):
    """intervals: list of (start,len) on Z/P. Returns list of (coverage value, number of positions) segments (including value 0 gaps)."""
    ev={}
    def add(a,b):  # [a,b) linear, 0<=a<b<=P
        ev[a]=ev.get(a,0)+1; ev[b]=ev.get(b,0)-1
    for s,l in intervals:
        s%=P
        if s+l<=P: add(s,s+l)
        else: add(s,P); add(0,s+l-P)
    pts=sorted(set(list(ev)+[0,P])); cur=0; segs=[]
    for a,b in zip(pts,pts[1:]):
        cur+=ev.get(a,0)
        segs.append((cur,b-a))
    return segs
def smallest_sum(segs,n):
    tot=0
    for v,c in sorted(segs):
        take=min(c,n); tot+=v*take; n-=take
        if n==0: break
    assert n==0; return tot
# ---- interval construction
ints={1:[],2:[]}; count=0
for h in range(1,L):
    if h%3==0: continue
    count+=1; ell=min(h,L-h)
    lo=max(2*L,3*L-2*h); hi=min(3*L-1,4*L-1-2*h)
    assert hi-lo+1==2*ell
    b=((4**h-1)//3)%MOD
    for par in (0,1):
        w0=lo if lo%2==par else lo+1
        t0=(pow(2,w0,MOD)*b)%MOD; c,s=pos(t0); ints[c].append((s,ell))
print("admissible differences (h in 1..95, 3 not| h):",count,"; intervals per class:",len(ints[1]),len(ints[2]),"; total interval length",sum(l for c in ints for s,l in ints[c]))
# ---- brute-force H and class comparison
Hb=np.zeros(MOD,dtype=np.int64)
for x2 in range(2*L,3*L):
    for x3 in range(3*L,4*L):
        d=(pow(2,x3,BIG)-pow(2,x2,BIG))%BIG
        if d%3==0: Hb[(d//3)%MOD]+=1
for c in (1,2):
    cover=np.zeros(P,dtype=np.int64)
    for s,l in ints[c]:
        for k in range(l): cover[(s+k)%P]+=1
    base=1 if c==1 else 2
    ok=all(int(Hb[(base*pow(4,k,MOD))%MOD])==int(cover[k]) for k in range(P))
    segs=sweep(ints[c],P)
    print("class %d: interval coverage equals brute histogram at all %d positions: %s ; sweep segments: %d ; sum of 48 smallest = %d (brute %d)"%(c,P,ok,len(segs),smallest_sum(segs,48),sum(sorted(int(Hb[(base*pow(4,k,MOD))%MOD]) for k in range(P))[:48])))
c1=smallest_sum(sweep(ints[1],P),48); c2=smallest_sum(sweep(ints[2],P),48)
print("certificate from intervals: %d + %d = %d"%(c1,c2,c1+c2))
# ---- scaling test of the digit-lifting discrete log at large modulus exponent
import random
for mm in (20,60,200):
    a=pow(4,random.randrange(3**(mm-1)),3**mm); k=dlog4(a,mm); assert pow(4,k,3**mm)==a
print("digit-lifting dlog verified at modulus exponents 20, 60, 200 (random elements)")
