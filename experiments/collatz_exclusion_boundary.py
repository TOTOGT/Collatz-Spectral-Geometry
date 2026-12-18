"""Parameter-dependent exclusion boundary in (L,D) for the finite sufficient test.
Generalises Collatz-460 (baseline L=460,D=1209 reproduced as a special case). Exact integers/Fractions.
Conditional status: arithmetic certificate only; not Lean-verified; no novelty claim; unreviewed.
Setting (read from Test.lean): unresolved L D = {z in [8192,2^640): z odd, 3 not| z, Above 27 43 L z, lands D z = false}.
Certificate for a pair (L,c), L>=1, c>=1 integer ('headroom'):
  w_L  = number of parity words of length L with 43k>27j at every prefix (forced odd start => z odd).
  kmin = floor(27L/43)+1 (least odd count among survivors).
  Need 2^c*3^kmin > 2^L ... not required in general; instead define E = floor(c + kmin*log2 3) = bitlen(2^c*3^kmin)-1,
  the number of extra ordinary halvings that cannot yet reach 1 from the least possible value V>=2^c*3^kmin.
  Dmax = L + kmin + E: no start z>=2^(L+c) with a survivor word reaches 1 within Dmax ordinary steps.
  Shells b=L+c..639, m=2^(b-L) lifts per residue, at least m-ceil(m/3) not divisible by 3, each 1/z>2^-(b+1).
  S_low(L,c) = w_L * sum_b (m-ceil(m/3)) / 2^(b+1).
Exclusion: for all L'<=L, D'<=Dmax: sum_{unresolved L' D'} 1/z >= S_low(L,c) (monotonicity: Above L ⊆ Above L'; lands D false ⊆ lands D' false).
"""
from fractions import Fraction
from math import comb
import json, sys
TOP=640
THR_SHARP=Fraction(499071,10**6)/47342000
THR_CONS=Fraction(1,10**8)
NMAX=639
# counts w_L for all L by DP, cross-checked by inclusion-exclusion
w={}
d={0:1}; w[0]=1
for j in range(1,NMAX+1):
    nd={}
    for k,v in d.items():
        for dk in (0,1):
            if 43*(k+dk)>27*j: nd[k+dk]=nd.get(k+dk,0)+v
    d=nd; w[j]=sum(d.values())
bad={}
for j in range(1,NMAX+1):
    k=27*j//43
    bad[j]=comb(j,k)-sum(v*comb(j-i,k-27*i//43) for i,v in bad.items())
    assert w[j]==2**j-sum(v*2**(j-i) for i,v in bad.items()), j
print("w_L: DP == inclusion-exclusion for all L<=%d"%NMAX)
g=[Fraction((1<<e)-(-(-(1<<e)//3)),2**(e+1)) for e in range(0,TOP+1)]
P=[]; run=Fraction(0)
for e in range(TOP+1):
    run+=g[e]; P.append(run)
def Slow(L,c):
    emax=TOP-1-L
    if c>emax: return None
    G=P[emax]-(P[c-1] if c>0 else 0)
    return w[L]*G/2**L
def Dmax_of(L,c):
    kmin=27*L//43+1
    V=(1<<c)*3**kmin
    assert V>1 and V&(V-1)
    return L+kmin+V.bit_length()-1
def cert(L,c):
    S=Slow(L,c)
    return None if S is None else (Dmax_of(L,c),S)
# baseline
D460,S460=cert(460,2)
assert D460==1209
base_basic=Fraction(178*w[460],2**462)
assert S460>=base_basic and base_basic>THR_CONS
print("baseline L=460,c=2: Dmax=%d  S_low=%.6e (basic 178w/2^462=%.6e)"%(D460,float(S460),float(base_basic)))
# frontier
rows=[]
for L in range(1,NMAX):
    best={'sharp':None,'cons':None}
    for key,thr in (('sharp',THR_SHARP),('cons',THR_CONS)):
        lo,hi=1,TOP-1-L   # S_low decreasing in c; find largest c with S>thr
        if hi<1 or not Slow(L,1)>thr: continue
        while lo<hi:
            mid=(lo+hi+1)//2
            if Slow(L,mid)>thr: lo=mid
            else: hi=mid-1
        best[key]=(Dmax_of(L,lo),lo,Slow(L,lo))
    rows.append((L,best))
# monotone envelope: excluded (L',D') iff exists L>=L' with D'<=Dbound(L)
def envelope(key):
    env={}; run=-1
    for L in range(NMAX-1,0,-1):
        b=[r for r in rows if r[0]==L][0][1][key]
        if b: run=max(run,b[0])
        env[L]=run
    return env
env_s=envelope('sharp'); env_c=envelope('cons')
out=[]
for L,b in rows:
    out.append({'L':L,'w_digits':len(str(w[L])),
      'sharp': None if not b['sharp'] else {'Dmax':b['sharp'][0],'c':b['sharp'][1],'S_low':float(b['sharp'][2])},
      'cons': None if not b['cons'] else {'Dmax':b['cons'][0],'c':b['cons'][1],'S_low':float(b['cons'][2])},
      'envelope_sharp':env_s[L],'envelope_cons':env_c[L]})
maxL_s=max((r['L'] for r in out if r['sharp']),default=None)
maxL_c=max((r['L'] for r in out if r['cons']),default=None)
print("largest L with a certificate: sharp",maxL_s," conservative",maxL_c)
for L in (1,5,10,50,100,200,300,400,460,500,520,540,560,580,600):
    r=[x for x in out if x['L']==L][0]
    print(L, r['sharp'], r['envelope_sharp'])
json.dump(out,open('exclusion_boundary_certificates.json','w'),indent=0)
open('w_L_sha.txt','w').write('\n'.join('%d %s'%(L,__import__('hashlib').sha256(str(w[L]).encode()).hexdigest()) for L in range(0,NMAX+1)))
