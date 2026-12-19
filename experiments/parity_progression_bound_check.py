"""Phase VII-H audit at (q,r,L)=(4,3,96): N(y)=F_0(y)+F_1(y), F_e(y)=sum_{k=0}^{47} H(2^(96+e) 4^k + 3 + 9y mod 729) (X1 = 96+e+2k covers [96,192) exactly once).
N(y) >= min_z F_0(z) + min_z F_1(z). Also checks v_3(4^k-1)=1+v_3(k) (lifting the exponent, p=3 odd, 3 | 4-1) for k=1..2000 and the order of 4 mod 3^j."""
exec(open('ternary_histogram_bound_check.py').read().split("print(\"pair evaluations")[0])
import numpy as np
F=[[sum(int(H[(pow(2,96+e,729)*pow(4,k,729)+3+9*y)%729]) for k in range(48)) for y in range(81)] for e in (0,1)]
N_=[F[0][y]+F[1][y] for y in range(81)]
exact=[sum(int(H[(pow(2,x,729)+3+9*y)%729]) for x in range(96,192)) for y in range(81)]
assert N_==exact
print("direct check: F_0+F_1 equals N(y) for all 81 targets")
for e in (0,1):
    m=min(F[e]); print("parity %d: min F = %d at targets %s"%(e,m,[y for y in range(81) if F[e][y]==m]))
print("combined lower bound:",min(F[0])+min(F[1]),"; exact min N(y):",min(exact),"at",[y for y in range(81) if exact[y]==min(exact)],"; ratio %.5f"%((min(F[0])+min(F[1]))/min(exact)))
v3=lambda n: next(j for j in range(60) if n%3**(j+1)!=0)
assert all(v3(4**k-1)==1+v3(k) for k in range(1,2001)); print("v_3(4^k-1)=1+v_3(k) verified for k=1..2000")
for j in range(1,8):
    o=next(k for k in range(1,3**j+1) if pow(4,k,3**j)==1); print("order of 4 mod 3^%d = %d (3^(j-1)=%d)"%(j,o,3**(j-1)))
