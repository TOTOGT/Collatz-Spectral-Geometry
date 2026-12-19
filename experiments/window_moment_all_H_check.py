"""Floating-point check, small tau only: E_s|W_H(s)|^2 for ALL 0<=H<=M against the piecewise formula
H (H<=M/3), M/3 (M/3<=H<=2M/3), M-H (2M/3<=H<=M). F(x)=e(b 2^x/3^tau), M=2*3^(tau-1)."""
import numpy as np, cmath, math
worst=0; n=0
for tau in range(2,8):
    M=2*3**(tau-1); m3=3**tau
    for b in (1,2,4,5,7,8,10,11,13):
        F=np.array([cmath.exp(2j*math.pi*((b*pow(2,x,m3))%m3)/m3) for x in range(M)])
        cs=np.concatenate([[0],np.cumsum(np.concatenate([F,F]))])
        for H in range(0,M+1):
            W=cs[H:H+M]-cs[:M]; mom=(abs(W)**2).mean()
            want=H if 3*H<=M else (M/3 if 3*H<=2*M else M-H)
            worst=max(worst,abs(mom-want)/max(1,want)); n+=1
print("cases",n,"worst relative error",worst)
