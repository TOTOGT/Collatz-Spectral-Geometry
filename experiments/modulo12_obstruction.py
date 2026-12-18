"""Exact check: no function of n mod 12 determines (Collatz step n) mod 12, hence none determines the embedding of the successor
when the embedding depends only on n mod 12 (simpleEmbedding in AXLE: (n % 12)/12 on even indices, 0 on odd). Standard map C(n)=n/2 (even), 3n+1 (odd)."""
C=lambda n: n//2 if n%2==0 else 3*n+1
clash={}
for r in range(12):
    imgs={}
    for n in range(1,2000):
        if n%12==r: imgs.setdefault(C(n)%12,[]).append(n)
    if len(imgs)>1: clash[r]=({k:v[:2] for k,v in imgs.items()})
print('residues r mod 12 whose successor residue is NOT determined by r:',sorted(clash))
print('example r=2:',clash[2],' C(2)=',C(2),' C(14)=',C(14))
assert C(2)==1 and C(14)==7 and 2%12==14%12 and 1%12!=7%12
# embedding values differ for successors 1 and 7
emb=lambda n:(n%12)/12
assert emb(2)==emb(14) and emb(C(2))!=emb(C(14))
print('OBSTRUCTION CONFIRMED: E(2)=E(14) but E(C(2))!=E(C(14))')
