import numpy as np, json, sys
from count import tau_perp
def pairs(w):
    w=np.asarray(w,float); k=len(w); n=1<<k; masks=np.arange(n); s=np.zeros(n)
    for i in range(k): s[((masks>>i)&1)==1]+=w[i]
    m=masks[np.argsort(s)]
    return [(int(x),int(y)) for x,y in zip(m[:-1],m[1:]) if x&y==0]
for k in map(int,sys.argv[1:]):
    L=[json.loads(l) for l in open(f'runs/k{k}.jsonl')]
    for b in sorted(L,key=lambda d:-d['best'])[:3]:
        w=np.array(b['w']); o=np.argsort(w); w=w[o]   # element i = rank i
        P=pairs(w); top=1<<(k-1); top2=1<<(k-2)
        inside=sum(1 for x,y in P if not (x|y)&top)
        cross=len(P)-inside
        sub=tau_perp(w[:-1])[0]; sub2=tau_perp(w[:-2])[0]
        print(k,len(P),'inside',inside,'(=tau of k-1 subconfig',sub,') cross',cross,' tau(k-2 sub)',sub2)
