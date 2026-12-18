"""Empirical falsification attempt at frontier certificates: construct real integers and simulate (no proof content)."""
import random, json
random.seed(7)
def T(x): return x//2 if x%2==0 else (3*x+1)//2
def C(x): return x//2 if x%2==0 else 3*x+1
cert=json.load(open('exclusion_boundary_certificates.json'))
def lift(bits):
    x=0
    for i in range(len(bits)):
        for cand in (x,x|(1<<i)):
            y=cand
            for _ in range(i): y=T(y)
            if (y&1)==bits[i]: x=cand;break
        else: raise RuntimeError
    return x
def word(n,greedy):
    w=[1];k=1
    for j in range(2,n+1):
        o=[b for b in (0,1) if 43*(k+b)>27*j]
        b=0 if (0 in o and random.random()<greedy) else random.choice(o)
        k+=b;w.append(b)
    return w
tot=0
for L in (100,200,300,400,460,468):
    r=cert[L-1]['sharp']
    if not r: print(L,"no certificate");continue
    Dm,c=r['Dmax'],r['c']
    for g in (0.0,0.7,1.0):
        wd=word(L,g); res=lift(wd)
        for _ in range(3):
            b=random.randrange(L+c,640)
            while True:
                z=(1<<b)+((res-(1<<b))%(1<<L))+(random.randrange(1<<(b-L))<<L)
                if z%3 and z%2 and (1<<b)<=z<(1<<(b+1)) and z%(1<<L)==res: break
            y=z;k=0
            for j in range(1,L+1):
                k+=y&1;y=T(y); assert 43*k>27*j
            v=z
            for i in range(Dm+1):
                assert v!=1,(L,c,b,i); v=C(v)
            tot+=1
print("spot-checks passed:",tot)
