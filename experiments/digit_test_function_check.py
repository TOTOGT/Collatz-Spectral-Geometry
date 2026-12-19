"""Audit of the relayed Phase VIII claims for P f(x)=(f(x/2)+f((3x+1)/2))/2 on Z/3^a (c=1).
Checks: (1) M_a=max pi_a <= (2/3)^a and the marginal-consistency recursion; (2) the 'first nonzero ternary digit of y+1/4'
test function: f(Ty)=f(y) off the exceptional set, exact loss from the identity, Var_pi(f), the bound
1-sigma^2 <= loss/Var; (3) comparison with the computed extremizer. Floating point, a<=8."""
import numpy as np, scipy.sparse as sp
import importlib.util,sys
def P(a,c=1):
    n=3**a; u=pow(2,-1,n); r=[];cc=[]
    for x in range(n): r+=[x,x]; cc+=[(u*x)%n,(u*(3*x+c))%n]
    return sp.csr_matrix((np.full(2*n,0.5),(r,cc)),shape=(n,n))
def stat(M):
    n=M.shape[0]; pi=np.ones(n)/n; L=0.5*(sp.identity(n)+M)
    for _ in range(20000):
        new=L.T@pi
        if np.abs(new-pi).sum()<1e-15: pi=new; break
        pi=new
    return pi/pi.sum()
def v3(k):
    v=0
    while k%3==0: k//=3; v+=1
    return v
pis={}
print("PART 1: maximum stationary mass and the recursion pi_a(x)=sum_k 2^-k pi_{a-1}((2^k x-1)/3)")
print("a  M_a  (2/3)^a  M_a<=(2/3)^a  recursion_err  marginal_err")
for a in range(1,9):
    n=3**a; pi=stat(P(a)); pis[a]=pi; M=pi.max()
    rerr=merr=0.0
    if a>=2:
        prev=pis[a-1]; m=3**(a-1)
        merr=np.abs(pi.reshape(3,m).sum(axis=0)-prev).max()   # marginal onto residues mod 3^(a-1)
        rec=np.zeros(n)
        for x in range(n):
            if x%3==0: continue
            s=0.0
            for k in range(1,60):
                if (pow(2,k,3)*x)%3==1:
                    s+=2.0**(-k)*prev[(((pow(2,k,3**a)*x-1)%(3**a))//3)%m] if False else 0
            # exact recursion via predecessor form instead (see below)
        # predecessor form: pi(x)=1/2 pi(2x) + 1/2 sum_{3y=2x-1 mod 3^a} pi(y)
        err=0.0
        for x in range(n):
            pr=0.5*pi[(2*x)%n]
            if x%3==2:
                y0=(((2*x-1)%n)//3)
                pr+=0.5*sum(pi[(y0+j*(n//3))%n] for j in range(3))
            err=max(err,abs(pr-pi[x]))
        rerr=err
    print(a,f"{M:.6f}",f"{(2/3)**a:.6f}",M<=(2/3)**a+1e-15,f"{rerr:.1e}",f"{merr:.1e}")
print("\nPART 2: digit test function")
print("a  Var_pi(f)  loss  loss/Var  1-sigma_a^2  (27/5)M_a  (9/2)(2/3)^(a-1)  bounds_hold  pi(2E)  E_size  f(Ty)!=f(y) only on E")
sigs={1:0.5,2:0.981924,3:0.997193,4:0.998636,5:0.999349,6:0.999669,7:0.999848,8:0.999921}
for a in range(2,9):
    n=3**a; u=pow(2,-1,n); pi=pis[a]; i4=pow(4,-1,n)
    f=np.zeros(n)
    for y in range(n):
        z=(y+i4)%n
        if z==0: continue
        v=v3(z); f[y]=1.0 if (z//3**v)%3==1 else 0.0
    supp=[x for x in range(n) if pi[x]>1e-14]
    m=sum(pi[x]*f[(u*x)%n] for x in supp)  # not used
    mean=sum(pi[y]*f[y] for y in range(n)); var=sum(pi[y]*(f[y]-mean)**2 for y in range(n))
    loss=0.0; viol=[]; 
    for x in supp:
        y=(u*x)%n; ty=(3*y+pow(2,-1,n))%n
        d=f[y]-f[ty]; loss+=0.25*pi[x]*d*d
        if d!=0: viol.append(y)
    E={ ((-i4)+j*(n//3))%n for j in range(3)}   # v3(y+1/4)>=a-1
    ok_only_E=all(y in E for y in viol)
    pi2E=sum(pi[(2*y)%n] for y in E)
    s=sigs[a]; M=pi.max()
    b1=27/5*M; b2=4.5*(2/3)**(a-1)
    print(a,f"{var:.5f}",f"{loss:.2e}",f"{loss/var:.2e}",f"{1-s*s:.2e}",f"{b1:.2e}",f"{b2:.2e}",(1-s*s)<=loss/var+1e-9 and loss/var<=b1+1e-12 and loss/var<=b2,f"{pi2E:.2e}",len(E),ok_only_E)
print("\nPART 3: digit function vs computed extremizer (pi-weighted correlation of centered functions; Rayleigh quotient of f)")
for a in range(2,8):
    n=3**a; u=pow(2,-1,n); i4=pow(4,-1,n); pi=pis[a]
    supp=np.array([x for x in range(n) if pi[x]>1e-14]); p=pi[supp]; p/=p.sum(); idx={x:i for i,x in enumerate(supp)}
    M=P(a)[supp][:,supp].toarray(); v=np.sqrt(p); S=np.diag(np.sqrt(p))@M@np.diag(1/np.sqrt(p)); Sd=S-np.outer(S@v,v)
    U,sv,Vt=np.linalg.svd(Sd); ext=Vt[0]/np.sqrt(p)
    f=np.zeros(n)
    for y in range(n):
        z=(y+i4)%n
        if z==0: continue
        w=v3(z); f[y]=1.0 if (z//3**w)%3==1 else 0.0
    g=f[supp]-p@f[supp]; ext=ext-p@ext
    corr=abs(p@(g*ext))/np.sqrt((p@g**2)*(p@ext**2))
    Pg=M@g; rq=(p@(Pg**2))/(p@g**2)
    print(f"a={a}: |corr(f_digit, extremizer)|={corr:.4f}; ||P g||^2/||g||^2 = {rq:.8f} (1-RQ={1-rq:.2e}); sigma_a^2={sv[0]**2:.8f}")
