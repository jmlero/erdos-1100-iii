"""Simulated annealing for g(k): maximise # consecutive disjoint pairs in subset-sum order of k positive reals.
Only numerical exploration; every reported witness is re-verified exactly with primes by verify.py."""
import numpy as np, numba as nb, sys, math, json, time

@nb.njit(cache=True)
def full_sort(w):
    k=w.shape[0]; n=1<<k
    s=np.zeros(n); m=np.arange(n)
    # build by repeated merging: sorted list of subsets of first i weights
    S=np.zeros(1); M=np.zeros(1,dtype=np.int64)
    for i in range(k):
        S,M=merge(S,M,w[i],1<<i)
    return S,M

@nb.njit(cache=True)
def merge(S,M,wj,bit):
    n=S.shape[0]; out=np.empty(2*n); om=np.empty(2*n,dtype=np.int64)
    a=0;b=0;t=0
    while a<n or b<n:
        if b>=n or (a<n and S[a]<=S[b]+wj):
            out[t]=S[a]; om[t]=M[a]; a+=1
        else:
            out[t]=S[b]+wj; om[t]=M[b]|bit; b+=1
        t+=1
    return out,om

@nb.njit(cache=True)
def count_merge(S,M,wj,bit):
    """count disjoint consecutive pairs in merge(S, S+wj) without materialising; also min gap"""
    n=S.shape[0]; a=0;b=0; prev=-1; prevs=-1e300; c=0; mg=1e300
    while a<n or b<n:
        if b>=n or (a<n and S[a]<=S[b]+wj):
            cur=M[a]; cs=S[a]; a+=1
        else:
            cur=M[b]|bit; cs=S[b]+wj; b+=1
        if prev>=0:
            if (prev&cur)==0: c+=1
            if cs-prevs<mg: mg=cs-prevs
        prev=cur; prevs=cs
    return c,mg

@nb.njit(cache=True)
def without(S,M,bit):
    n=S.shape[0]; out=np.empty(n//2); om=np.empty(n//2,dtype=np.int64); t=0
    for i in range(n):
        if (M[i]&bit)==0:
            out[t]=S[i]; om[t]=M[i]; t+=1
    return out,om

@nb.njit(cache=True)
def anneal(w,iters,T0,T1,seed,mingap):
    np.random.seed(seed)
    k=w.shape[0]
    S,M=full_sort(w)
    cur=0
    for i in range(S.shape[0]-1):
        if (M[i]&M[i+1])==0: cur+=1
    best=cur; bw=w.copy()
    for it in range(iters):
        T=T0*(T1/T0)**(it/iters)
        j=np.random.randint(k); bit=1<<j
        L,LM=without(S,M,bit)
        r=np.random.random()
        if r<0.5: nwj=w[j]*np.exp(np.random.normal()*0.3*np.random.random())
        elif r<0.8: nwj=w[j]+np.random.normal()*0.02*np.random.random()
        else: nwj=np.random.random()*2
        if nwj<=1e-6: continue
        c,mg=count_merge(L,LM,nwj,bit)
        if mg<mingap: continue
        if c>=cur or np.random.random()<np.exp((c-cur)/T):
            w[j]=nwj; S,M=merge(L,LM,nwj,bit); cur=c
            if cur>best: best=cur; bw=w.copy()
    return best,bw

if __name__=="__main__":
    k=int(sys.argv[1]); iters=int(sys.argv[2]); seed=int(sys.argv[3]) if len(sys.argv)>3 else 0
    rng=np.random.default_rng(seed)
    t=time.time()
    w=rng.random(k)+0.5
    b,bw=anneal(w,iters,3.0,0.05,seed,1e-9)
    print(json.dumps({"k":k,"best":int(b),"w":[float(x) for x in bw],"secs":round(time.time()-t,1)}))
