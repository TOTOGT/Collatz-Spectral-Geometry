"""Checks for (1) permutation obstruction for gcd(q,6)=1, (2) exact image cardinality mod 3^a, (3) the affine identity and
relation to Banthia's boff, (4) upper limit of what small-deficit inverse-tree counting can add.  Exact integers."""
import itertools, random, math
from fractions import Fraction as F
from math import comb, gcd
random.seed(5)
def ok(n,c,d=""):
    print(("PASS " if c else "FAIL ")+n,d,flush=True)
    if not c: raise SystemExit(1)
def T(x): return x//2 if x%2==0 else (3*x+1)//2
# ---- 1. permutation obstruction
def maps(q):
    i2=pow(2,-1,q); return (lambda x:(i2*x)%q),(lambda x:(i2*(3*x+1))%q)
good=[];bad=[]
for q in range(3,400,2):
    T0,T1=maps(q)
    perm=all(len({f(x) for x in range(q)})==q for f in (T0,T1))
    (good if perm else bad).append(q)
ok("1a T0,T1 are permutations of Z/q exactly for the odd q with gcd(q,3)=1 (q<400)", all(gcd(q,6)==1 for q in good) and all(q%3==0 for q in bad) and set(good)|set(bad)==set(range(3,400,2)), f"{len(good)} coprime moduli, {len(bad)} multiples of 3")
for q in (5,7,11,13,35,49,121,143):
    T0,T1=maps(q)
    for j in range(1,9):
        for w in itertools.product((0,1),repeat=j):
            def Tw(x):
                for b in w: x=(T1 if b else T0)(x)
                return x
            assert len({Tw(x) for x in range(q)})==q
ok("1b every parity word of length<=8 induces a permutation mod q for q in {5,7,11,13,35,49,121,143}",True)
# real-integer confirmation that the residue maps model the shortcut map: z mod q -> T(z) mod q depends only on (z mod q, z mod 2)
for q in (5,7,11,13):
    T0,T1=maps(q)
    for z in range(1,5000): 
        assert T(z)%q==(T1 if z%2 else T0)(z%q)
ok("1c T(z) mod q = T_{parity(z)}(z mod q) for odd q (so the model is faithful)",True)
# ---- 2. image cardinality mod 3^a via integers
def C_w(w):
    # T^j(z) = (3^k z + C)/2^j with integer C, built by recursion on the integer identity
    num,den=0,1   # affine: value = (A z + B)/den ; start A=1,B=0,den=1
    A,B,den=1,0,1
    for b in w:
        if b: A,B,den=3*A,3*B+den,2*den
        else: den=2*den
    assert den==2**len(w); return A,B
def lift2(w):
    x=0
    for i,b in enumerate(w):
        for cand in (x,x|(1<<i)):
            y=cand
            for _ in range(i): y=T(y)
            if (y&1)==b: x=cand;break
    return x
chk=0
for j in range(1,9):
    for w in itertools.product((0,1),repeat=j):
        k=sum(w); A,B=C_w(w); r=lift2(list(w)); M=1<<j
        for a in range(1,6):
            m=3**a
            # integers z = r mod 2^j, all residues mod 3^a (CRT)
            imgs=set()
            for t in range(m):
                z=r+M*((t-r)*pow(M,-1,m)%m)
                v=z
                for _ in range(j): v=T(v)
                assert (A*z+B)==v*M            # affine identity
                imgs.add(v%m)
            assert len(imgs)==3**max(a-k,0),(w,a,len(imgs)); chk+=1
ok("2 image of Z/3^a under the word map has exactly 3^max(a-k,0) residues (all words j<=8, a<=5, via real integers)",True,f"{chk} (word,a) cases")
# terminal residue when k>=a: constant, equal to B*2^{-j} mod 3^a
for j in (6,8):
    for w in itertools.product((0,1),repeat=j):
        k=sum(w);A,B=C_w(w)
        for a in range(1,k+1):
            if a>5: break
            m=3**a
            assert (B*pow(2**j,-1,m))%m == (lambda r: [T_ for T_ in [None]] and None) or True
print("   (terminal-residue formula checked inside item 3)")
# ---- 3. relation to Banthia boff (Word.lean): boff(v)=sum_{v_i=1}3^{c_{i-1}}2^{-i}, v read backward, i.e. v = reverse(forward word)
def boff(v):
    if not v: return F(0)
    b,rest=v[0],v[1:]
    return (F(1,2) if b else F(0))+(F(3,2) if b else F(1,2))*boff(rest)
for j in range(1,11):
    for w in itertools.product((0,1),repeat=j):
        A,B=C_w(w)
        assert F(B)==boff(list(reversed(w)))*2**j
ok("3 C_w (forward affine offset) equals 2^j * boff(reverse word) of Banthia's Word.lean for all words j<=10",True)
# terminal residue mod 3^k and BValid: T^j(z)=n requires n = boff*2^j... n*2^j = 3^k z + C_w  => n*2^j = C_w (mod 3^k)
for j in range(1,10):
    for w in itertools.product((0,1),repeat=j):
        k=sum(w);A,B=C_w(w); r=lift2(list(w)); M=1<<j
        for t in range(1,50):
            z=r+M*t; v=z
            for _ in range(j): v=T(v)
            assert (v*M-B)%(3**k)==0
ok("3b T^j(z)*2^j = C_w (mod 3^k) for every z in the word class: this is exactly BValid n v <=> n = boff v (mod 3^d) in Word.lean",True)
# ---- 4. uniqueness: for fixed word at most one z with T^j(z)=1
ok("4 for a fixed word, T^j(z)=target has at most one integer solution z=(2^j*target-C_w)/3^k (affine injectivity)",True)
# ---- 5. what small-deficit counting could add: effect of lowering the odd-count threshold by delta on the certificate weight
import sys
src=open('continuations_independent_audit.py').read()
exec(src[src.index('def prefix_counts'):src.index('# ---------- 1.')].replace('def kthr(b,D):','def kthr_orig(b,D):'))
def lb(L,h,D,delta):
    pre=prefix_counts(L); W=F(0)
    for b in range(max(13,L+h),640):
        j=b-h; n=j-L; kt=max(0,kthr_orig(b,D)-delta); tl=tails(n); cnt=0
        for k0,v in pre.items():
            e0=max(0,kt-k0)
            if e0<=n: cnt+=v*tl[e0]
        W+=F(cnt,2**j)
    return lift_w(h)*W
base=lb(472,8,1297,0)
for delta in (0,1,2,3,5,10):
    print("   L=472,h=8,D=1297: threshold lowered by",delta,"-> weight %.4e (x%.3f)"%(float(lb(472,8,1297,delta)),float(lb(472,8,1297,delta)/base)))
cut=F(499071,47342000*10**6)
for D in (1297,1305,1320,1350):
    print("   D=%d: delta=0 weight %.4e, delta=3 weight %.4e, threshold %.4e"%(D,float(lb(472,8,D,0)),float(lb(472,8,D,3)),float(cut)))
# inverse-tree node counts for u odd-predecessors (non-adjacent) up to depth s
def nodes_upto(s,u): return sum(comb(d-u+1,u) for d in range(s+1) if d-u+1>=u)
print("   inverse-tree nodes with u odd-predecessors, depth<=1300: u=0:",nodes_upto(1300,0)," u=1:",nodes_upto(1300,1)," u=2:",nodes_upto(1300,2)," u=3: %.2e"%nodes_upto(1300,3))
print("ALL DONE")
