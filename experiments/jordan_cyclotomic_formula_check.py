"""Compare the conjectured block pattern with exact data. Pattern (CONJECTURE): for the factors Phi_{3^i} and Phi_{2*3^i}, 0<=i<a, exactly one Jordan block
has size s_i = max(1, min(v+1, a) - i) and every other block has size 1, where v = v_3(c) (v = infinity for c = 0 mod 3^a, i.e. use v=a)."""
import sys; sys.path.insert(0,'.')
from jordan_cyclotomic_decomposition import analyse
def v3(c,a):
    if c%(3**a)==0: return a
    v=0
    while c%3==0: c//=3; v+=1
    return v
bad=0; n=0
for a,cs in ((2,(0,1,2,3,6,9,18,27,-3)),(3,(0,1,3,9,27,-9,81)),(4,(0,1,3,9,27,81,-27))):
    for c in cs:
        res=analyse(a,c); v=v3(c,a); n+=1
        for i in range(a):
            s=max(1,min(v+1,a)-i)
            for d in (3**i,2*3**i):
                mult,sizes=res[f"Phi_{d}"]
                exp=[s]+[1]*(mult-s)
                if sizes!=exp: bad+=1; print("MISMATCH",a,c,d,sizes,exp)
print(f"cases {n}; mismatches {bad}")
