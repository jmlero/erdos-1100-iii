import numpy as np, numba as nb, sys, math
@nb.njit(cache=True)
def sorted_int_sums(u):
    k=u.shape[0]; S=np.zeros(1,dtype=np.int64); M=np.zeros(1,dtype=np.int64)
    for i in range(k):
        n=S.shape[0]; out=np.empty(2*n,dtype=np.int64); om=np.empty(2*n,dtype=np.int64); a=0;b=0;t=0
        while a<n or b<n:
            if b>=n or (a<n and S[a]<=S[b]+u[i]): out[t]=S[a]; om[t]=M[a]; a+=1
            else: out[t]=S[b]+u[i]; om[t]=M[b]|(1<<i); b+=1
            t+=1
        S=out; M=om
    return S,M
@nb.njit(cache=True)
def count_with(S,M,v,bit):
    n=S.shape[0]; a=0;b=0;prev=-1;c=0;ps=-1;tie=False
    while a<n or b<n:
        if b>=n or (a<n and S[a]<=S[b]+v): cur=M[a]; cs=S[a]; a+=1
        else: cur=M[b]|bit; cs=S[b]+v; b+=1
        if prev>=0:
            if cs==ps: tie=True
            if (prev&cur)==0: c+=1
        prev=cur; ps=cs
    return c,tie
def best_extension(u):
    u=np.array(sorted(u),dtype=np.int64)*2; k=len(u)
    S,M=sorted_int_sums(u); best=(-1,None)
    for v in range(1,int(u.sum())+2,2):
        c,tie=count_with(S,M,v,1<<k)
        if not tie and c>best[0]: best=(c,v)
    return best, u
if __name__=="__main__":
    u=list(map(int,sys.argv[1:]))
    F=[0,1]
    for i in range(80): F.append(F[-1]+F[-2])
    for step in range(10):
        k=len(u)
        S,M=sorted_int_sums(np.array(u,dtype=np.int64))
        (c,v),u2=best_extension(u)
        u=sorted(u2.tolist()+[v]); k+=1
        print(k,c,'pred',F[k+2]+math.comb(k-4,2)+1,'v=',v,'max',max(u),flush=True)
        if max(u)>2**40: break
