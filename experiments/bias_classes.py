import json, numpy as np
d=json.load(open("bias_exact_tables.json")); b={int(k):v for k,v in d["bias"].items()}
print("cross-check vs earlier independent DP (a=1 k-matched TV): L=24 %.4f (0.0722) L=48 %.4f (0.0651) L=96 %.4f (0.0687) L=200 %.4f (0.0632)"%(b[24],b[48],b[96],b[200]))
def s0(L): return 43*(27*L//43+1)-27*L
rows=[]
print("class s0 | bias at L in [430,472] | [860,902] | [1278,1320] | fit b_inf (a+c/L^p, p in {0.5,1}) from L>=300 in class")
for s in range(1,44):
    Ls=[L for L in range(300,1321) if s0(L)==s]
    v=[b[L] for L in Ls]
    def at(lo,hi):
        z=[b[L] for L in range(lo,hi+1) if s0(L)==s]; return z[0]
    x=np.array(Ls,float); y=np.array(v)
    fits=[]
    for p in (0.5,1.0):
        M=np.vstack([np.ones_like(x),x**-p]).T; coef,res,_,_=np.linalg.lstsq(M,y,rcond=None)
        fits.append((coef[0],np.sqrt(np.mean((M@coef-y)**2))))
    rows.append((s,at(430,472),at(860,902),at(1278,1320),fits))
    print("%2d | %.5f | %.5f | %.5f | p=.5: %.5f (rms %.1e)   p=1: %.5f (rms %.1e)"%(s,rows[-1][1],rows[-1][2],rows[-1][3],fits[0][0],fits[0][1],fits[1][0],fits[1][1]))
a=np.array([[r[1],r[2],r[3]] for r in rows])
print("\nrange over classes at L~460: %.4f..%.4f ; at L~880: %.4f..%.4f ; at L~1300: %.4f..%.4f"%(a[:,0].min(),a[:,0].max(),a[:,1].min(),a[:,1].max(),a[:,2].min(),a[:,2].max()))
print("max |change| from L~460 to L~1300 within a class: %.4f ; typical %.4f"%(np.abs(a[:,2]-a[:,0]).max(),np.median(np.abs(a[:,2]-a[:,0]))))
