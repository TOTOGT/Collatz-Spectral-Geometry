import random, math
from collections import defaultdict
random.seed(99)
def S(n):
    n=3*n+1
    while n%2==0:n//=2
    return n
def traj(n):
    o=[n]
    while n!=1: n=S(n);o.append(n)
    return o
for trim in (0,12):
    g=defaultdict(list)
    for _ in range(30000):
        t=traj(random.randrange(10**9,10**10)|1)
        for i in range(len(t)-1-trim): g[t[i]%5].append(math.log2(t[i+1]/t[i]))
    print("trim",trim,{a:(round(sum(v)/len(v),4),round(1.41/len(v)**.5,4)) for a,v in sorted(g.items())},"target",round(math.log2(3)-2,4))
# correlation test restricted to a fixed-length window to remove stopping-time effects: first 30 steps only
import statistics
xs=[];ys=[]
for _ in range(20000):
    t=traj(random.randrange(10**9,10**10)|1)
    w=t[:30]
    ys.append(sum(1 for x in w if x%5==3)/len(w)); xs.append(len(t))
mx,my=statistics.mean(xs),statistics.mean(ys)
c=sum((a-mx)*(b-my) for a,b in zip(xs,ys))/len(xs)
print("corr(total S-steps, node-3 fraction in first 30 steps) = %.4f"%(c/(statistics.pstdev(xs)*statistics.pstdev(ys))))
