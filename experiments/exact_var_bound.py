"""Exact rational stationary law on Z/9 and Z/3 for the Collatz transfer chain
x -> x/2 (prob 1/2), x -> (3x+1)/2 (prob 1/2), and the exact variance lower bound for the
digit test function. Corrects the relayed claim pi(y = 5 mod 9) >= 1/6 (false).
Exact arithmetic (fractions); no floating point."""
from fractions import Fraction as F
def stat(n):
    u=pow(2,-1,n)
    # P^T pi = pi : pi(x') = 1/2 sum over x with ux=x' + 1/2 sum over x with u(3x+1)=x'
    import itertools
    # solve linear system by fraction Gaussian elimination
    A=[[F(0)]*n for _ in range(n)]
    for x in range(n):
        for t in ((u*x)%n,(u*(3*x+1))%n):
            A[t][x]+=F(1,2)
    M=[[A[i][j]-(1 if i==j else 0) for j in range(n)] for i in range(n)]
    M[-1]=[F(1)]*n; b=[F(0)]*(n-1)+[F(1)]
    for c in range(n):
        p=next(r for r in range(c,n) if M[r][c]!=0)
        M[c],M[p]=M[p],M[c]; b[c],b[p]=b[p],b[c]
        piv=M[c][c]; M[c]=[v/piv for v in M[c]]; b[c]/=piv
        for r in range(n):
            if r!=c and M[r][c]!=0:
                f=M[r][c]; M[r]=[M[r][k]-f*M[c][k] for k in range(n)]; b[r]-=f*b[c]
    return b
p3=stat(3); p9=stat(9)
print("pi_1 (Z/3):",p3); print("pi_2 (Z/9):",p9)
assert all(sum(p9[x] for x in range(9) if x%3==r)==p3[r] for r in range(3)), "marginal"
# f = 1 iff first nonzero ternary digit of z=y+1/4 is 1, y=x/2.  At level a=2 only z=3 mod 9 contributes:
# state s = 5 mod 9 (f is a function on states; Var is taken under pi on states).
# (An earlier draft of this script mislabelled this as pi(1 mod 9); corrected: matches Var_pi(f)=236/3969 at a=2.)
p0=p9[5]
print("pi_2(state=5 mod 9) =",p0,float(p0))
q=p3[1]  # f=0 whenever state = 1 mod 3
print("pi(state=1 mod 3) =",q)
print("p0 >= 1/6 ? ",p0>=F(1,6),"  (relayed claim false)")
V=p0*(1-p0); print("Var lower bound p0(1-p0) =",V,float(V))
print("then 1-sigma_a^2 <= (3/4)(2/3)^a / V =", float(F(3,4)/V),"* (2/3)^a")
