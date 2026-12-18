# Adversarial numerical audit of the persistent terminal-residue bias theorem.
# NUMERICAL EVIDENCE ONLY. h = closed-form harmonic function (h_exact.npy, indexed by s, normalised h(7)=1; rescaled so h(s)-s -> const).
import numpy as np
from fractions import Fraction as F
hn = np.real(np.load('h_exact.npy')); N=len(hn)-1
c = (2000+6.78891)/hn[2000]; h = hn*c
s_ = np.arange(N+1)
print('rescale c=%.6f'%c, ' h(s)-s on s=1..%d: min %.5f max %.5f (claim in [0,15])'%(N-100, (h-s_)[1:N-100].min(), (h-s_)[1:N-100].max()))
p,q = 27/43,16/43
def H(t):
    return h[t] if 0<t<=N else (0.0 if t<=0 else None)
# (A) bracket >= 12 for all t>=-15 over range
mn = min(H(t+27)-H(t) for t in range(-15, N-27))
print('(A) min over t>=-15 of h(t+27)-h(t) =', mn, '(claim >=12)')
# (B) P_s(e) sums to 1 and O_s vs bounds
worst=1e9; res={}
for s in range(1,401):
    tot=0; O=0
    for e in range(0,120):
        t=s+27*e-16
        if t>N: break
        pe=p*q**e*H(t)/h[s]; tot+=pe
        if e%2: O+=pe
    res[s]=(tot,O)
    bound = 12*q/(1+q)**2/h[s]
    assert abs(tot-1)<1e-9, (s,tot)
    worst=min(worst,(O-16/59)/bound)
print('(B) sum_e P_s(e)=1 verified s=1..400 (|err|<1e-9); min (O_s-16/59)/(12q/((1+q)^2 h(s))) =', worst, '(must be >=1)')
print('    O_s examples:', {s:round(res[s][1],5) for s in (1,2,7,16,17,27,43,100,400)}, ' 16/59=%.5f'%(16/59))
print('    min_s (O_s-16/59)*(s+15) over s<=400:', min((res[s][1]-16/59)*(s+15) for s in res), ' vs 8256/3481=%.5f'%(8256/3481))
# (C) class limits B(s0) with weights h(s_m) r^m ; compare with proof bound
r=16/27
def Bclass(s0):
    ws=[];Os=[]
    m=0
    while True:
        s=s0+43*m
        if s>N-27*60 or r**m<1e-14: break
        tot=0;O=0
        for e in range(0,60):
            t=s+27*e-16
            if t>N: break
            pe=p*q**e*H(t)/h[s]; tot+=pe
            if e%2:O+=pe
        ws.append(h[s]*r**m); Os.append(O); m+=1
    ws=np.array(ws); return float((ws*(np.array(Os)-16/59)).sum()/ws.sum())
Bs=[Bclass(s0) for s in range(0) for s0 in []]
Bs=[Bclass(s0) for s0 in range(1,44)]
print('(C) B(s0), s0=1..43: min %.6f (s0=%d) max %.6f ; claimed numeric range 0.048-0.069; proof bound >0.0196'%(min(Bs),1+int(np.argmin(Bs)),max(Bs)))
lb=[8256/(3481*(s0+15+688/11)) for s0 in range(1,44)]
print('    per-class ratio B/proof_bound min %.2f ; all B >= bound: %s'%(min(b/l for b,l in zip(Bs,lb)), all(b>=l for b,l in zip(Bs,lb))))
# (D) exact rational constants
q_=F(16,43); print('(D) q/(1+q)=',q_/(1+q_),' 12q/(1+q)^2=',12*q_/(1+q_)**2,' sum r^m=',1/(1-F(16,27)),' sum m r^m*43 =',43*F(16,27)/(1-F(16,27))**2)
S0=1/(1-F(16,27)); S1=43*F(16,27)/(1-F(16,27))**2
print('    Sr/(15*Sr+S1) check: (688/11)=',S1/S0,' bound at s0=43:',float(F(8256,3481)/(43+15+F(688,11))),' at s0=1:',float(F(8256,3481)/(1+15+F(688,11))))
# (E) distribution of 1/h: check bound is attained order: O_s-16/59 ~ ? for large s
print('(E) large s: s*(O_s-16/59) at s=300,400:', [(s, round(s*(res[s][1]-16/59),4)) for s in (300,400)])
