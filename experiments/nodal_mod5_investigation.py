"""Joint 2-adic / 5-adic investigation of the accelerated Collatz map. Exact integer computation; negative findings preserved.
S(n)=(3n+1)/2^v2(3n+1) on odd n. T(x)=x/2 (even), (3x+1)/2 (odd): shortcut map."""
import random, math, sys
from collections import Counter, defaultdict
from fractions import Fraction as F
random.seed(1214)
def S(n):
    n=3*n+1
    while n%2==0:n//=2
    return n
def v2(n):
    c=0
    while n%2==0:n//=2;c+=1
    return c
def T(x): return x//2 if x%2==0 else (3*x+1)//2
def ok(n,c,d=""):
    print(("PASS " if c else "FAIL ")+n,d, flush=True)
    if not c: raise SystemExit(1)
# ---- 1. matrix: observed vs theory, primes vs composites vs all odd
N=10**6
sv=bytearray([1])*(N+1); sv[0]=sv[1]=0
for i in range(2,1001):
    if sv[i]: sv[i*i::i]=bytearray(len(sv[i*i::i]))
inv2={1:1,2:3,3:2,4:4}   # not used; theory below
def theory_row(a):
    # P(v=t)=2^-t for odd n; target=(3a+1)*2^{-t} mod 5, 2^{-t} cycles with period 4
    p=[F(0)]*5
    for t in range(1,5):
        w=sum(F(1,2**s) for s in range(t,200,4))
        tgt=((3*a+1)*pow(2,-t,5))%5 if True else 0
        p[tgt]+=w
    return p
def chi(row,prow):
    n=sum(row); return sum((o-n*float(pe))**2/(n*float(pe)) for o,pe in zip(row,prow) if pe>0)
tab={'prime':Counter(),'composite':Counter()}
for n in range(7,N+1,2):
    typ='prime' if sv[n] else 'composite'
    tab[typ][(n%5,S(n)%5)]+=1
for typ in tab:
    print(typ)
    for a in range(5):
        row=[tab[typ][(a,b)] for b in range(5)]
        prow=theory_row(a)
        c=chi(row,prow) if sum(row) else 0
        print(" ",a,row,"theory",[round(float(x),4) for x in prow],"chi2=%.1f"%c)
ok("1 prime row sums/gateway: all node-3 primes land in node 0, node 0 absent for primes>5",tab['prime'][(3,0)]==sum(tab['prime'][(3,b)] for b in range(5)) and tab['prime'][(0,1)]==0)
# chi2 with 3 dof; accept < 25 (p~1e-5) as 'consistent' but report values
# ---- 2. exact CRT independence over a full period & gateway density through 5^k
a_=12; per=2**a_*5
cnt=Counter()
for n in range(per):
    if n%2: 
        cnt[(n%5, min(v2(3*n+1),a_-1))]+=1
# for v<=a_-1 the class of v is determined mod 2^a_; count must be equal across n mod 5
okq=all(len({cnt[(r,v)] for r in range(5)})==1 for v in range(1,a_))
ok("2a (n mod 5) and v2(3n+1) are exactly independent on a full period 2^12*5 (CRT)",okq)
for k in range(1,7):
    m=5**k; r=(-pow(3,-1,m))%m; period=2*m
    c=sum(1 for n in range(1,period,2) if S(n)%m==0)
    ok(f"2b gateway density 5^-{k}: odd n in a period with 5^{k}|S(n)",c==1 and True and (F(c,period//2)==F(1,m)), f"class {r}, {c}/{period//2}")
# ---- 3. gateway chain: predecessors of multiples of 5 are all in node 3; what follows node 0
ok("3a predecessors of multiples of 5 (odd n, S(n)=m, 5|m) always have n=3 mod 5",
   all(((m*2**v-1)//3)%5==3 for m in range(5,2000,10) for v in range(1,40) if (m*2**v-1)%3==0))
nx=Counter(S(5*u)%5 for u in range(1,20001,2) if True)
print("   from node 0, next node distribution (odd multiples of 5):",dict(nx))
# ---- 4. along real S-trajectories: node visit frequency, return times, growth conditional on node
def traj(n,cap=5000):
    out=[n]
    while n!=1 and len(out)<cap:
        n=S(n); out.append(n)
    return out
visits=Counter(); growth=defaultdict(list); gaps=Counter(); tot=0
for _ in range(20000):
    n=random.randrange(10**8,10**9)|1
    t=traj(n)
    last=None
    for i in range(len(t)-1):
        a=t[i]%5; visits[a]+=1; tot+=1
        growth[a].append(math.log2(t[i+1]/t[i]))
        if a==3:
            if last is not None: gaps[i-last]+=1
            last=i
print("   visit fractions per node along S-trajectories:",{a:round(visits[a]/tot,4) for a in range(5)})
print("   mean log2 growth per S-step by node:",{a:round(sum(g)/len(g),4) for a,g in sorted(growth.items())},"(log2 3 - 2 =",round(math.log2(3)-2,4),")")
ng=sum(gaps.values()); print("   return-time to node 3 (gap: freq):",{g:round(gaps[g]/ng,4) for g in range(1,9)})
# ---- 5. 'exceptional' trajectories: correlation of gateway-visit fraction with long trajectories (n<10^6 odd)
xs=[];ys=[]
for n in range(3,10**6,2):
    t=traj(n)
    if len(t)<2: continue
    c3=sum(1 for x in t[:-1] if x%5==3)
    xs.append(len(t)/math.log2(n)); ys.append(c3/(len(t)-1))
mx=sum(xs)/len(xs); my=sum(ys)/len(ys)
cov=sum((a-mx)*(b-my) for a,b in zip(xs,ys))/len(xs)
sx=(sum((a-mx)**2 for a in xs)/len(xs))**.5; sy=(sum((b-my)**2 for b in ys)/len(ys))**.5
print("   correlation(steps/log2 n, node-3 visit fraction) over odd n<1e6: %.4f; mean node-3 fraction %.4f"%(cov/(sx*sy),my))
# ---- 6. cross-classification of slope-test survivors with mod-5 trajectories (exact, CRT)
def surv_words(L):
    W=[([1],1)]
    for t in range(2,L+1):
        W=[(w+[b],k+b) for w,k in W for b in (0,1) if 43*(k+b)>27*t]
    return [w for w,k in W]
L=18
words=surv_words(L)
def mod5_traj(word,a):
    x=a; path=[x]
    for b in word:
        # T on residues mod 5: even -> x*3 (x/2), odd -> 4x+3 ((3x+1)/2); parity b given (CRT: parity free)
        x=(4*x+3)%5 if b else (3*x)%5
        path.append(x)
    return path
# verify against real integers (z = r mod 2^L with that word, z = a mod 5)
def lift_bits(bits):
    x=0
    for i in range(len(bits)):
        for cand in (x,x|(1<<i)):
            y=cand
            for _ in range(i): y=T(y)
            if (y&1)==bits[i]: x=cand;break
    return x
bad=0
for w in random.sample(words,200):
    r=lift_bits(w); M=1<<L
    for a in range(5):
        z=r+M*((a-r)*pow(M,-1,5)%5)   # z=r mod 2^L, z=a mod 5
        assert z%5==a
        y=z;path=[a]
        for _ in range(L): y=T(y); path.append(y%5)
        if path!=mod5_traj(w,a): bad+=1
ok("6a mod-5 trajectory is determined by (word, start residue) and every start residue is realised (CRT), 200 words x 5",bad==0)
# bijection: for a fixed word, the five start residues occupy five distinct residues at every time
ok("6b for each survivor word the 5 start residues never merge mod 5 (affine bijections)",
   all(len({mod5_traj(w,a)[t] for a in range(5)})==5 for w in random.sample(words,300) for t in range(L+1)))
# consequence: gateway visits per word summed over the 5 residues = L exactly
ok("6c over the five start residues a word makes exactly L gateway (node-3) visits in total, so the average per start is exactly 1/5 per step",
   all(sum(1 for a in range(5) for x in mod5_traj(w,a)[:L] if x==3)==L for w in random.sample(words,300)))
# gateway visit count vs odd count k for survivors
rows=defaultdict(list)
for w in random.sample(words,2000):
    k=sum(w)
    for a in range(5):
        rows[k].append(sum(1 for x in mod5_traj(w,a)[:L] if x==3))
print("   mean node-3 visits (first %d shortcut steps) by odd count k:"%L,{k:round(sum(v)/len(v),3) for k,v in sorted(rows.items())})
print("DONE")
