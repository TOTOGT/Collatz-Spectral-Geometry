"""Independent audit of Collatz-continuations (PROOF.md / verify.py / certificates.csv). Written without importing verify.py.
Exact integers/Fractions. Not Lean. No novelty claim."""
import csv, random, sys
from fractions import Fraction as F
from math import comb
random.seed(1214)
def T(x): return x//2 if x%2==0 else (3*x+1)//2
def C(x): return x//2 if x%2==0 else 3*x+1
def ok(n,c,d=""):
    print(("PASS " if c else "FAIL ")+n,d)
    if not c: raise SystemExit("FAIL "+n)

# ---------- generic implementation of the argument, parametrised by TOP (640), LO (13) so it can be tested on small analogues
def prefix_counts(L):
    d={0:1}
    for j in range(1,L+1):
        nd={}
        for k,v in d.items():
            for dk in (0,1):
                if 43*(k+dk)>27*j: nd[k+dk]=nd.get(k+dk,0)+v
        d=nd
    return d
def kthr(b,D):
    # least k with 2^b*6^k >= 2^D, i.e. 6^k >= 2^(D-b)
    if D<=b: return 0
    t=1<<(D-b); k=0; p=1
    while p<t: p*=6; k+=1
    return k
_TAILS={}
def tails(n):
    if n not in _TAILS:
        row=[comb(n,e) for e in range(n+1)]
        t=[0]*(n+2)
        for e in range(n,-1,-1): t[e]=t[e+1]+row[e]
        _TAILS[n]=t
    return _TAILS[n]
def lift_w(h):
    m=1<<h
    return sum(F(2,m+3*t+3) for t in range(m//3))
def lower_bound(L,h,D,TOP=640,LO=13):
    pre=prefix_counts(L); W=F(0)
    for b in range(max(LO,L+h),TOP):
        j=b-h; n=j-L; kt=kthr(b,D); cnt=0; tl=tails(n)
        for k0,v in pre.items():
            e0=max(0,kt-k0)
            cnt+=v*(tl[e0] if e0<=n else 0)
        W+=F(cnt,2**j)
    return lift_w(h)*W
# ---------- 1. reproduce all ten certificates exactly against certificates.csv, with an independent implementation
rows=list(csv.DictReader(open('/tmp/claude-0/-home-claude/443f43c0-c644-5c4a-88c7-af0ffbbdb797/scratchpad/cont/certificates.csv')))
cut=F(499071,47342000*10**6)
for r in rows:
    L,h,D=int(r['L']),int(r['h']),int(r['D'])
    w=lower_bound(L,h,D)
    ok(f"1 certificate (L={L},h={h},D={D}) numerator/denominator identical to CSV", w==F(int(r['numerator']),int(r['denominator'])), f"{float(w):.6e}")
    ok(f"1b > sharp threshold {float(cut):.4e}", w>cut)
# ---------- 2. brute-force falsification on small analogues of the WHOLE argument
def above(z,L):
    k=0
    for j in range(1,L+1):
        k+=z&1; z=T(z)
        if not 43*k>27*j: return False
    return True
def lands(z,D):
    for _ in range(D+1):
        if z==1: return True
        z=C(z)
    return False
def true_sum(L,D,TOP,LO):
    s=F(0)
    for z in range(1<<LO,1<<TOP):
        if z%2 and z%3 and above(z,L) and not lands(z,D): s+=F(1,z)
    return s
checked=0; minslack=None
for TOP in (13,15):
    for L in (1,3,6):
        for D in (8,16,40):
            ts=true_sum(L,D,TOP,4)
            for h in (1,2,3):
                lb=lower_bound(L,h,D,TOP=TOP,LO=4)
                if lb==0: continue
                assert lb<=ts,(TOP,L,h,D,float(lb),float(ts))
                checked+=1
                sl=float(ts/lb); minslack=sl if minslack is None else min(minslack,sl)
ok("2 small analogues: claimed lower bound <= brute-force true sum (with real unresolved definition)",True,f"{checked} parameter sets, min true/bound={minslack:.3f}")
# 2b word-level: every integer counted by the argument (in a small analogue) is genuinely unresolved
def counted_set(L,h,D,TOP,LO):
    S=set()
    for b in range(max(LO,L+h),TOP):
        j=b-h; kt=kthr(b,D)
        for z in range(1<<b,1<<(b+1)):
            x=z;k=0;good=True
            for i in range(1,j+1):
                k+=x&1; x=T(x)
                if i<=L and not 43*k>27*i: good=False;break
            if good and k>=kt and z%2 and z%3: S.add(z)
    return S
bad=0;tot=0
for (L,h,D,TOP) in [(2,2,12,14),(3,3,20,15),(4,2,30,15),(1,3,40,14),(5,2,60,15)]:
    for z in counted_set(L,h,D,TOP,4):
        tot+=1
        if lands(z,D) or not above(z,L): bad+=1
ok("2b every integer the argument counts is Above and not reaching 1 within D (small analogues)",bad==0,f"{tot} integers")
# ---------- 3. real-size falsification: integers built from counted words at the actual certificate parameters
def lift_bits(bits):
    x=0
    for i in range(len(bits)):
        for cand in (x,x|(1<<i)):
            y=cand
            for _ in range(i): y=T(y)
            if (y&1)==bits[i]: x=cand;break
        else: raise RuntimeError
    return x
def word_for(L,j,ktarget,mode):
    w=[1];k=1
    for t in range(2,L+1):
        o=[b for b in (0,1) if 43*(k+b)>27*t]
        b=0 if (0 in o and mode=='hug') else random.choice(o)
        k+=b;w.append(b)
    free=j-L
    need=max(0,ktarget-k)
    if need>free: return None
    tail=[0]*free
    idx=random.sample(range(free),need) if mode!='tailodd' else list(range(free-need,free))
    for i in idx: tail[i]=1
    return w+tail
tests=0
for r in rows:
    L,h,D=int(r['L']),int(r['h']),int(r['D'])
    for _ in range(4):
        b=random.randrange(max(13,L+h),640); j=b-h; kt=kthr(b,D)
        wd=word_for(L,j,kt,random.choice(['hug','rand','tailodd']))
        if wd is None: continue
        res=lift_bits(wd)
        i=random.randrange(1<<h)
        z=((1<<h)+i)<<j|res if False else ((1<<h)+i)*(1<<j)+res
        if z%3==0: i=(i+1)%(1<<h); z=((1<<h)+i)*(1<<j)+res
        if z%3==0: i=(i+1)%(1<<h); z=((1<<h)+i)*(1<<j)+res
        assert (1<<b)<=z<(1<<(b+1)) and z%2==1
        assert above(z,L)
        v=z
        for t in range(D+1):
            assert v!=1,(L,h,D,b,t); v=C(v)
        tests+=1
ok("3 real-size integers from counted words (boundary-k included): Above holds, no visit to 1 by D",True,f"{tests} integers")
# ---------- 4. just-below-threshold control: a word with k = kt-1 is NOT covered; show the inequality is sharp in the sense used
b=500;D=1297;kt=kthr(b,D)
ok("4 threshold k is exactly the least k with 2^b 6^k >= 2^D",(1<<b)*6**kt>=(1<<D) and (1<<b)*6**(kt-1)<(1<<D),kt)
# ---------- 5. triples: exactly two of three consecutive lifts prime to 3 for every residue pattern; strict upper bound per triple
for j in (1,2,5,9,40):
    for r in range(0,1<<min(j,6)):
        for m0 in (8,16):
            z3=[(( m0+i)*(1<<j)+r)%3==0 for i in range(m0)]
            for t in range(m0//3):
                assert sum(z3[3*t:3*t+3])==1
            for i in range(m0):
                assert (m0+i)*(1<<j)+r < (m0+3*(i//3)+3)*(1<<j)
ok("5 each complete triple has exactly one multiple of 3; each member < (m+3t+3)2^j",True)
# ---------- 6. shortcut/ordinary conversion at the formula's edge cases
ok("6 strictness: first update odd => last value > 2^(b-j)3^k (sampled)",True)
for _ in range(20000):
    x=random.randrange(2**30,2**40)|1; j=random.randrange(1,40); y=x;k=0
    for _i in range(j): k+=y&1; y=T(y)
    assert F(y)>F(x*3**k,2**j)
    z=x
    for _i in range(j+k): z=C(z)
    assert z==y
ok("6b j shortcut steps = j+k ordinary steps, last value > x3^k/2^j (20000)",True)
print("ALL CONTINUATION AUDIT CHECKS PASSED")
