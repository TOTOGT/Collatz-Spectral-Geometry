"""Check of the mod-5 gateway claims (accelerated map S(n)=(3n+1)/2^v2(3n+1)). Exact integers. Elementary facts; no novelty claim."""
from collections import Counter
N=10**6
sv=bytearray([1])*(N+1); sv[0]=sv[1]=0
for i in range(2,1001):
    if sv[i]: sv[i*i::i]=bytearray(len(sv[i*i::i]))
P=[p for p in range(7,N+1) if sv[p]]
def S(n):
    n=3*n+1
    while n%2==0: n//=2
    return n
print("primes 7..1e6:",len(P))
M=Counter((p%5,S(p)%5) for p in P)
for a in range(5): print(a,[M[(a,b)] for b in range(5)])
assert all(S(n)%5==0 for n in range(3,10**5,2) if n%5==3)
assert all(S(n)%5!=0 for n in range(1,10**5,2) if n%5!=3)
for k in range(1,6):
    m=5**k; r=(-pow(3,-1,m))%m
    assert all((S(n)%m==0)==(n%m==r) for n in range(1,200001,2)); print(m,r,"ok")
for t in (13,53,23,83):
    x=t; tr=[x]
    for _ in range(4): x=S(x); tr.append(x)
    print(tr)
