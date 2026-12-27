"""h(k,a): max # consecutive disjoint pairs among a-subsets of [k] ordered by sum of generic weights u.
(Near-equal weights 1+eps*u_i make level a a contiguous block of the full subset order, so g(k) >= sum_a h(k,a).)"""
import numpy as np, numba as nb, sys, json, itertools, math

def combos(k,a):
    return np.array([sum(1<<i for i in c) for c in itertools.combinations(range(k),a)],dtype=np.int64)

@nb.njit(cache=True)
def sums_of(masks,u):
    k=u.shape[0]; s=np.zeros(masks.shape[0])
    for t in range(masks.shape[0]):
        m=masks[t]; acc=0.0
        for i in range(k):
            if (m>>i)&1: acc+=u[i]
        s[t]=acc
    return s

@nb.njit(cache=True)
def split(S,M,bit,uj):
    n=S.shape[0]; c=0
    for i in range(n):
        if M[i]&bit: c+=1
    A=np.empty(n-c); AM=np.empty(n-c,dtype=np.int64); B=np.empty(c); BM=np.empty(c,dtype=np.int64)
    x=0;y=0
    for i in range(n):
        if M[i]&bit:
            B[y]=S[i]-uj; BM[y]=M[i]; y+=1
        else:
            A[x]=S[i]; AM[x]=M[i]; x+=1
    return A,AM,B,BM

@nb.njit(cache=True)
def mergecount(A,AM,B,BM,uj,build):
    na=A.shape[0]; nb_=B.shape[0]; a=0;b=0;prev=-1;c=0;t=0
    out=np.empty(na+nb_ if build else 0); om=np.empty(na+nb_ if build else 0,dtype=np.int64)
    ps=-1e300; mg=1e300
    while a<na or b<nb_:
        if b>=nb_ or (a<na and A[a]<=B[b]+uj):
            cur=AM[a]; cs=A[a]; a+=1
        else:
            cur=BM[b]; cs=B[b]+uj; b+=1
        if prev>=0:
            if (prev&cur)==0: c+=1
            if cs-ps<mg: mg=cs-ps
        if build:
            out[t]=cs; om[t]=cur
        t+=1; prev=cur; ps=cs
    return c,mg,out,om

@nb.njit(cache=True)
def anneal(masks,u,iters,T0,T1,seed):
    np.random.seed(seed); k=u.shape[0]
    s=sums_of(masks,u); o=np.argsort(s); S=s[o]; M=masks[o]
    cur=0
    for i in range(S.shape[0]-1):
        if (M[i]&M[i+1])==0: cur+=1
    best=cur; bu=u.copy()
    for it in range(iters):
        T=T0*(T1/T0)**(it/iters)
        j=np.random.randint(k); bit=1<<j
        A,AM,B,BM=split(S,M,bit,u[j])
        r=np.random.random()
        if r<0.5: nu=u[j]*np.exp(np.random.normal()*0.3*np.random.random())
        elif r<0.85: nu=u[j]+np.random.normal()*0.03*np.random.random()
        else: nu=np.random.random()*2
        if nu<=1e-6: continue
        c,mg,_,_=mergecount(A,AM,B,BM,nu,False)
        if mg<1e-9: continue
        if c>=cur or np.random.random()<np.exp((c-cur)/T):
            u[j]=nu; _,_,S,M=mergecount(A,AM,B,BM,nu,True); cur=c
            if cur>best: best=cur; bu=u.copy()
    return best,bu

if __name__=="__main__":
    k,a,iters,seed=map(int,sys.argv[1:5])
    masks=combos(k,a); rng=np.random.default_rng(seed)
    u=rng.random(k)+0.5
    b,bu=anneal(masks,u,iters,3.0,0.05,seed)
    print(json.dumps({"k":k,"a":a,"best":int(b),"binom":math.comb(k,a),"fib_term":math.comb(k-a,a),"u":[float(x) for x in bu]}))
