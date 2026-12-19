"""Local supersolution certificates for the class-level stationary-mass recursion (Phase IX).

Operator (c=1), classes c mod 3^j, delta c = 2c, L = 2*3^(j-1) = order of 2:
  R_w(c) = [2c = 1 mod 3] * G_w(((2c-1)/3) mod 3^(j-1)),  G_w(e) = max{ w(s) : s unit mod 3^j, s = e mod 3^(j-1) }  (0 if no unit lift),
  (F_j w)(c) = sum_{k>=0} 2^-(k+1) R_w(delta^k c) / (1 - 2^-L).
A LOCAL certificate is an integer pair (w, u) with, for every class c,
  (1) 2 u(c) >= u(2c) + R_w(c)        (local, one successor per class)
  (2) D u(c) <= R w(c)                (R/D is the rate)
Comparison principle (Lean: LocalCertificate.comparison): (1) and delta^L = id give F_j w <= u, so (2) gives F_j w <= (R/D) w.
Checking (1),(2) is linear in the number of classes, exact integer arithmetic, no truncated series.
u is CONSTRUCTED from a truncated series (K=54) plus slack: u = ceil(S/2^K) + 2, S(c)=sum_{k<K} 2^(K-1-k) R_w(delta^k c);
the checker does not depend on how u was found.
This script establishes finite arithmetic facts for the printed (w,u); it proves nothing about stationary masses by itself.
"""
import sys, time, hashlib, json
K = 54; S0 = 10**12; D = 10**9
def build(j, iters=110):
    n = 3**j; n1 = n//3; L = 2*n1
    xs = [1]*L
    for i in range(1, L): xs[i] = (xs[i-1]*2) % n
    assert len(set(xs)) == L and all(x % 3 for x in xs)
    pos = {x: i for i, x in enumerate(xs)}
    # z-class and indicator for each cycle index
    zc = [None]*L
    for i, y in enumerate(xs):
        if (2*y) % 3 == 1: zc[i] = ((2*y-1)//3) % n1
    def Rvec(w):
        g = [0]*n1
        for s in range(n):
            if s % 3: 
                e = s % n1
                if w[s] > g[e]: g[e] = w[s]
        return [g[zc[i]] if zc[i] is not None else 0 for i in range(L)]   # indexed by cycle position
    def S_of(R):
        S = [0]*L
        S[0] = sum((1 << (K-1-k))*R[k % L] for k in range(K))
        for i in range(L-1):
            S[i+1] = 2*S[i] - (1 << K)*R[i] + R[(i+K) % L]
        return S
    w = [0]*n
    for x in xs: w[x] = S0
    for _ in range(iters):
        R = Rvec(w); S = S_of(R); m = max(S)
        w = [0]*n
        for i, x in enumerate(xs): w[x] = (S[i]*S0)//m
    assert min(w[x] for x in xs) > 0
    R = Rvec(w); S = S_of(R)
    u = [(-(-S[i] // (1 << K))) + 2 for i in range(L)]       # indexed by cycle position (units only; non-units: u=0,w=0)
    return n, L, xs, w, R, u
def check(j, n, L, xs, w, R, u):
    """exact integer check of (1) and (2) on all unit classes; non-unit classes have w=u=R=0 (trivial)."""
    ok1 = all(2*u[i] >= u[(i+1) % L] + R[i] for i in range(L))
    wu = [w[x] for x in xs]
    rate = max(-(-(D*u[i]) // wu[i]) for i in range(L))
    ok2 = all(D*u[i] <= rate*wu[i] for i in range(L))
    return ok1, ok2, rate
if __name__ == "__main__":
    lo, hi = int(sys.argv[1]), int(sys.argv[2])
    for j in range(lo, hi+1):
        t0 = time.time(); n, L, xs, w, R, u = build(j); t1 = time.time()
        ok1, ok2, rate = check(j, n, L, xs, w, R, u); t2 = time.time()
        h = hashlib.sha256(json.dumps([[w[x] for x in xs], u]).encode()).hexdigest()
        print("j=%2d classes(units)=%6d  local(1)=%s  rate(2)=%s  rho<=%.9f  max|u|=%d bits  build %.1fs  check %.2fs  sha256(w,u by cycle)=%s" %
              (j, L, ok1, ok2, rate/D, max(u).bit_length(), t1-t0, t2-t1, h), flush=True)
