"""Independent adversarial audit of Collatz-460.py (written without importing it).
Exact integers / Fractions only. Each check prints PASS or raises. No Lean. No novelty claim.
Source argument: sufficient test excluded for L<=460, D<=1209 (unreviewed, not attributed to Banthia)."""
import random, math, sys
from fractions import Fraction
from math import comb
random.seed(20261214)
LOG=[]
def ok(name, cond, detail=""):
    LOG.append((name, bool(cond), detail)); print(("PASS " if cond else "FAIL ")+name, detail)
    if not cond: raise SystemExit("FAILED: "+name)

def T(x): return x//2 if x%2==0 else (3*x+1)//2
def C(x): return x//2 if x%2==0 else 3*x+1

# --- 1. Parity correspondence: parity word of length j <-> residue mod 2^j (bijection), exhaustive j<=16
for j in range(1,17):
    seen=set()
    for x in range(1<<j):
        y=x; w=0
        for i in range(j):
            w|=(y&1)<<i; y=T(y)
        seen.add(w)
    assert len(seen)==1<<j
ok("1 parity-word <-> residue mod 2^j bijection (exhaustive j<=16)", True)
# periodicity: parity word of x depends only on x mod 2^j
for j in (5,9,13):
    for x in range(0,300):
        def word(v):
            w=[]
            for _ in range(j): w.append(v&1); v=T(v)
            return w
        assert word(x)==word(x+(1<<j))
ok("1b parity prefix periodic mod 2^j", True)

# --- 2. Shortcut vs ordinary time: j shortcut steps with k odd inputs = j+k ordinary steps and same value
for _ in range(20000):
    x=random.randrange(1,10**12); j=random.randrange(1,60)
    y=x; k=0
    for _i in range(j):
        k+=y&1; y=T(y)
    z=x
    for _i in range(j+k): z=C(z)
    assert z==y
ok("2 j shortcut steps == j+oddCount ordinary steps (20000 random)", True)
# and intermediate ordinary values >= x*3^k_i/2^i (lower bound used in the proof)
for _ in range(5000):
    x=random.randrange(1,10**9); y=x; k=0
    for i in range(1,80):
        k+=y&1; y=T(y)
        assert Fraction(y)>=Fraction(x*3**k,2**i)
ok("2b T^i(x) >= x*3^k/2^i", True)

# --- 3. Counting survivors: three independent methods
def dp_count(n, p=27, q=43):
    d={0:1}
    for j in range(1,n+1):
        nd={}
        for k,v in d.items():
            for dk in (0,1):
                kk=k+dk
                if q*kk>p*j: nd[kk]=nd.get(kk,0)+v
        d=nd
    return d
def brute_residues(n,p=27,q=43):
    cnt=0
    for x in range(1<<n):
        y=x;k=0;good=True
        for j in range(1,n+1):
            k+=y&1; y=T(y)
            if not q*k>p*j: good=False;break
        cnt+=good
    return cnt
for n in range(1,23):
    ok(f"3 n={n} brute residues == DP", brute_residues(n)==sum(dp_count(n).values()), sum(dp_count(n).values()))
    if n>=10: break_after=None
d460=dp_count(460); w=sum(d460.values())
def first_bad_count(n):
    bad={}
    for j in range(1,n+1):
        k=27*j//43
        bad[j]=comb(j,k)-sum(v*comb(j-i,k-27*i//43) for i,v in bad.items())
    return 2**n-sum(v*2**(n-i) for i,v in bad.items())
ok("3b first-bad-prefix inclusion-exclusion == DP at n=460", first_bad_count(460)==w)
# third: exact path count via reflection-free recursion on (j,k) with memo, different code path
from functools import lru_cache
import sys; sys.setrecursionlimit(10000)
@lru_cache(None)
def paths(j,k):  # number of words of length j ending at count k, never violating
    if j==0: return 1 if k==0 else 0
    if not 43*k>27*j: return 0
    return paths(j-1,k)+(paths(j-1,k-1) if k>0 else 0)
ok("3c memoised recursion == DP at n=460", sum(paths(460,k) for k in range(0,461))==w)
ok("3d first letter forced odd (k>=1 at j=1)", min(dp_count(1))==1 and dp_count(1)=={1:1})

# --- 4. Boundary values
kmin=min(d460)
ok("4a min odd count at 460 is 289", kmin==289 and 43*289>27*460 and not 43*288>27*460, (43*289,27*460))
ok("4b 4*3^289 > 2^460 (margin)", 4*3**289>2**460, f"ratio={Fraction(4*3**289,2**460):.10f}")
ok("4c 4*3^288 <= 2^460 (k=288 would fail; bound is tight in k)", not 4*3**288>2**460)
ok("4d 460+289=749, 749+460=1209", 460+289==749 and 749+460==1209)
ok("4e shells b=462..639 count 178; m>=4 at b=462", len(range(462,640))==178 and 2**(462-460)==4)
# ceil(m/3)<=m/2 for m=2^e, e>=2 ; and false for m=2 (why b starts at 462)
ok("4f m-ceil(m/3)>=m/2 for m=2^e,e>=2", all(m-(-(-m//3))>=Fraction(m,2) for m in (2**e for e in range(2,200))))
ok("4g (m=2 would also pass? record) ", 2-(-(-2//3))>=1, "m=2: 2-1=1>=1")
# boundary for D: if D=1210 the argument fails at the final step? record the first possible reach time
# value after 460 shortcut steps V>=4*3^289>2^460 ; reaching 1 needs >=461 more halvings? V>2^460 => after 460 halvings V/2^460>1
ok("4h after 460 halvings value still >1 (needs V>2^460 strictly)", 4*3**289>2**460)

# --- 5. Divisibility by 3 in a shell: exact for adversarial residues
for e in (2,3,4,6,8):
    m=2**e
    for t0 in range(0,40):
        c=sum(1 for t in range(t0,t0+m) if (t*(2**460)+12345)%3==0)  # 2^460 coprime to 3
        assert c<=-(-m//3)
ok("5 at most ceil(m/3) multiples of 3 among m consecutive lifts (2^460 coprime to 3)", pow(2,460,3)==1)

# --- 6. Strict inequality, exact
bound=Fraction(178*w,2**462)
ok("6a bound > 10^-8 exactly", bound>Fraction(1,10**8), f"{float(bound):.12e}")
ok("6b bound > 1.14549122627e-8", bound>Fraction(114549122627,10**19), f"{float(bound):.15e}")
thr=Fraction(499071,10**6)/47342000   # p>1/2 threshold from finite_weight (0.999071-47342000*S<p)
ok("6c bound also exceeds the sharper p>1/2 threshold", bound>thr, f"thr={float(thr):.6e}")
ok("6d sufficient_weight threshold 1e-8 is below thr", Fraction(1,10**8)<thr and 47342000*Fraction(1,10**8)+Fraction(1,2)<Fraction(999071,10**6))
ok("6e 2^-462*178*w lower bound ratio to 1e-8", True, f"{float(bound*10**8):.6f}")

# --- 7. Empirical falsification attempt on the real objects at length 460
def lift_word(bits):  # bits: list of desired parities (0/1) for 460 steps -> residue x mod 2^n with that parity word
    x=0; n=len(bits)
    for i in range(n):
        # choose bit i of x (x mod 2^(i+1)) so that parity at step i matches
        for cand in (x, x|(1<<i)):
            y=cand; par=None
            for s in range(i+1):
                par=y&1; 
                if s<i: y=T(y)  # values mod 2^(i+1-s) determine parity at step s
            if par==bits[i]: x=cand;break
        else: raise RuntimeError
    return x
# parity at step s depends on x mod 2^(s+1); evaluate with the full integer is valid since lifts agree mod 2^(s+1)
def parity_word(x,n):
    w=[]
    for _ in range(n): w.append(x&1); x=T(x)
    return w
def random_surviving_word(n, greedy=0.0):
    w=[1]; k=1
    for j in range(2,n+1):
        need_odd = not 43*k>27*j   # must take odd to stay above? staying above needs 43*k'>27j
        if 43*k>27*j and (43*(k)>27*j):
            opts=[0,1]
        else: opts=[1]
        if not 43*k>27*j: opts=[1]
        # with k already > 27j/43? also check even option
        opts=[b for b in (0,1) if 43*(k+b)>27*j]
        if not opts: return None
        # greedy hugging: prefer even if allowed
        b = 0 if (0 in opts and random.random()<greedy) else random.choice(opts)
        k+=b; w.append(b)
    return w
def check_z(z, L=460, D=1209):
    assert z%2==1 and z%3!=0 and 8192<=z<2**640
    y=z;k=0
    for j in range(1,L+1):
        k+=y&1; y=T(y)
        if not 43*k>27*j: return "notAbove"
    v=z
    for i in range(D+1):
        if v==1: return "reaches1@%d"%i
        v=C(v)
    return "unresolved"
res={"unresolved":0,"other":0}
mins=[]
for trial in range(60):
    g=random.choice([0,0.5,0.9,0.99,1.0])
    wd=None
    while wd is None: wd=random_surviving_word(460,g)
    r=lift_word(wd)
    assert parity_word(r,460)==wd
    for _ in range(5):
        b=random.randrange(462,640); m=2**(b-460)
        while True:
            t=random.randrange(m); z=r+(t<<460)+(1<<b)  # z in [2^b,2^(b+1)) iff r+t*2^460 + 2^b ... adjust
            z=(1<<b)+ ((r-(1<<b))%(1<<460)) + (t<<460)
            if (z>>b)==1 and z%3!=0 and z%2==1: break
        assert z%(1<<460)==r
        s=check_z(z)
        res["unresolved" if s=="unresolved" else "other"]+=1
        if s!="unresolved": print("COUNTEREXAMPLE?",s,b)
ok("7 random + boundary-hugging surviving words at length 460: all lifts unresolved at (L,D)=(460,1209)", res["other"]==0, str(res))
# extreme-minimal-k word (always even whenever allowed) hits k=289 exactly:
wd=random_surviving_word(460,1.0); ok("7b boundary-hugging word has k=289", sum(wd)==289, sum(wd))
# --- 8. Tightness probe: does the argument survive D=1210+? (it does by monotonicity; record minimal ordinary reach time lower bound for hugging word)
z=lift_word(wd); z=(1<<462)+((z-(1<<462))%(1<<460))
z+=(0 if z%3 else (1<<460)); 
ok("8 constructed z in shell 462, odd, not div by 3", z%2==1 and z%3!=0 and 2**462<=z<2**463)
v=z; steps=0
while v!=1 and steps<5000: v=C(v); steps+=1
print("   ordinary steps to reach 1 for that hugging z:", steps if v==1 else ">5000 (not reached)")
# --- 9. Heuristic slack (not part of the proof): expected true sum ~ (2/3) ln2 * 178 * w / 2^460 ; proof uses 178*w/2^462
true_est=Fraction(2,3)*Fraction(693147,1000000)*178*w/2**460
print("   heuristic slack factor true/bound ~ %.3f (heuristic only)"%float(true_est/bound))
print("ALL AUDIT CHECKS PASSED")
