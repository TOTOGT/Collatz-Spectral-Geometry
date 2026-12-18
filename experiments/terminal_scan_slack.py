"""Bias of the parity of trailing-even count (= a=1 terminal-residue TV) for consecutive L, with minimal slack s0 = 43*kmin - 27*L (kmin=floor(27L/43)+1)."""
import numpy as np
from terminal_pattern import alive_counts
from terminal_mechanism_lib import d0_stats, bias
rows=[]
for L in range(436,461):
    P=alive_counts(L); r=d0_stats(L,P); t,per=bias(r); kmin=27*L//43+1
    s0=43*kmin-27*L; share=per[kmin][0]/sum(v[0] for v in per.values())
    print("L=%d kmin=%d s0=%2d  bias=%.4f  mass share at kmin=%.3f  bias at kmin=%.3f"%(L,kmin,s0,t,share,per[kmin][1]),flush=True)
