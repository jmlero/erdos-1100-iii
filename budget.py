import numpy as np, json, sys, glob
def analyse(w):
    w=np.asarray(w,float); k=len(w); n=1<<k; masks=np.arange(n)
    s=np.zeros(n)
    for i in range(k): s[((masks>>i)&1)==1]+=w[i]
    o=np.argsort(s); m=masks[o]
    full=n-1; tot=0; N=0; hist={}
    for x,y in zip(m[:-1],m[1:]):
        if x&y==0:
            c=k-bin(x|y).count('1'); tot+=2**c; N+=1; hist[c]=hist.get(c,0)+1
    return N,tot,n-1,hist
rng=np.random.default_rng(5)
worst=0
for f in sorted(glob.glob('runs/k*.jsonl')):
    for l in open(f):
        d=json.loads(l); N,tot,adj,h=analyse(d['w']); worst=max(worst,tot/adj)
        if tot>adj: print('VIOLATION',d['k'],N,tot,adj)
print('optimised configs: max sum 2^|U| / (2^k-1) =',round(worst,4))
for k in range(3,15):
    mx=0
    for t in range(300):
        w=rng.random(k)**rng.uniform(0.2,4)
        N,tot,adj,h=analyse(w); mx=max(mx,tot/adj)
    print(k,'random: max ratio',round(mx,4))
