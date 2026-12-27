"""Given real weights, find small-integer weights realising the same subset-sum order (LP: consecutive gaps >= 1,
minimise total), then verify exactly."""
import numpy as np, json, sys
from scipy.optimize import linprog
from fractions import Fraction
def order(w):
    k=len(w); n=1<<k; masks=np.arange(n); s=np.zeros(n)
    for i in range(k): s[((masks>>i)&1)==1]+=w[i]
    return masks[np.argsort(s)]
def realise(w):
    k=len(w); m=order(w)
    A=[];b=[]
    for x,y in zip(m[:-1],m[1:]):
        row=[((y>>i)&1)-((x>>i)&1) for i in range(k)]   # s(y)-s(x) >= 1
        A.append([-r for r in row]); b.append(-1)
    res=linprog(np.ones(k),A_ub=A,b_ub=b,bounds=[(1,None)]*k,method='highs')
    u=res.x
    # try to get integers: scale by small factors until rounding reproduces order
    for scale in range(1,200):
        ui=np.round(u*scale).astype(np.int64)
        mm=order(ui.astype(float)+1e-9*np.arange(k)) 
        # check exact: all sums distinct and same order
        k2=len(ui); n=1<<k2; masks=np.arange(n); s=np.zeros(n,dtype=np.int64)
        for i in range(k2): s[((masks>>i)&1)==1]+=ui[i]
        if len(set(s.tolist()))==n and np.array_equal(masks[np.argsort(s)],m): return ui
    return None
if __name__=="__main__":
    for k in map(int,sys.argv[1:]):
        L=[json.loads(l) for l in open(f'runs/k{k}.jsonl')]; b=max(L,key=lambda d:d['best'])
        ui=realise(np.array(b['w'])); print(k,b['best'],sorted(ui.tolist()) if ui is not None else None)
