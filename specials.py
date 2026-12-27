import numpy as np, numba as nb, sys, math
from extend import sorted_int_sums
@nb.njit(cache=True)
def merge_int(S,M,v,bit):
    n=S.shape[0]; out=np.empty(2*n,dtype=np.int64); om=np.empty(2*n,dtype=np.int64); a=0;b=0;t=0
    while a<n or b<n:
        if b>=n or (a<n and S[a]<=S[b]+v): out[t]=S[a]; om[t]=M[a]; a+=1
        else: out[t]=S[b]+v; om[t]=M[b]|bit; b+=1
        t+=1
    return out,om
@nb.njit(cache=True)
def count_tie(S,M,v,bit):
    n=S.shape[0]; a=0;b=0;prev=-1;c=0;ps=-1
    while a<n or b<n:
        if b>=n or (a<n and S[a]<=S[b]+v): cur=M[a]; cs=S[a]; a+=1
        else: cur=M[b]|bit; cs=S[b]+v; b+=1
        if prev>=0:
            if cs==ps: return -1
            if (prev&cur)==0: c+=1
        prev=cur; ps=cs
    return c
@nb.njit(cache=True)
def scan(S,M,n,Q):
    best=-1; bq=0; br=0
    for q in range(1,Q):
        S2,M2=merge_int(S,M,q,1<<n)
        # tie check within S2
        ok=True
        for i in range(S2.shape[0]-1):
            if S2[i]==S2[i+1]: ok=False; break
        if not ok: continue
        for r in range(q+1,Q):
            c=count_tie(S2,M2,r,1<<(n+1))
            if c>best: best=c; bq=q; br=r
    return best,bq,br
F=[0,1]
for i in range(80): F.append(F[-1]+F[-2])
for n in range(4,int(sys.argv[1])+1):
    base=np.array([2**(i+2) for i in range(n)],dtype=np.int64)  # 4,8,...
    S,M=sorted_int_sums(base)
    best,q,r=scan(S,M,n,4*2**n)
    k=n+2
    print(k,best,(q,r),'F_{k+1}+k-3=',F[k+1]+k-3,'F_{k+2}=',F[k+2],'pred',F[k+2]+math.comb(k-4,2)+1,flush=True)
