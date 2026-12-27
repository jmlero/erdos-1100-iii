"""Brute-force count of eligible starts for the m-block system (independent of automaton.py)."""
import numpy as np
def eligible_bruteforce(w,z,L,d,m):
    b=len(w); H=2+sum(abs(x) for x in z)
    W=[L**h*wi for h in range(m) for wi in w]; Z=[H**h*zi for h in range(m) for zi in z]
    R_m=sum(L**j for j in range(m)); D=d*R_m
    n=len(W); N=1<<n
    masks=np.arange(N,dtype=np.int64)
    ps=np.zeros(N,dtype=object); ss=np.zeros(N,dtype=object)
    ps=[0]*N; ss=[0]*N
    for msk in range(N):
        p=0;s=0;mm=msk;i=0
        while mm:
            if mm&1: p+=W[i]; s+=Z[i]
            mm>>=1;i+=1
        ps[msk]=p; ss[msk]=s
    assert len(set(ss))==N, "secondary ties"
    U={};V={}
    for msk in range(N):
        t=ps[msk]
        if t not in U or ss[msk]>ss[U[t]]: U[t]=msk
        if t not in V or ss[msk]<ss[V[t]]: V[t]=msk
    return sum(1 for t in U if (t+D) in V and (U[t]&V[t+D])==0)
if __name__=="__main__":
    import sys, random
    sys.path.insert(0,'.')
    from automaton import build, counts
    print('published block, m=1..3:',[eligible_bruteforce([1,2,3,6,12,24],[2,1,4,-8,16,-32],48,16,m) for m in (1,2,3)], '(automaton: 13, 251, 4853)')
    rng=random.Random(1); tested=0; bad=0
    while tested<150:
        b=rng.randint(3,6); w=[1]
        while len(w)<b: w.append(rng.randint(1,sum(w)+1))
        w.sort()
        if any(w[i]>1+sum(w[:i]) for i in range(b)): continue
        z=[rng.choice([-1,1])*2**p for p in rng.sample(range(b+1),b)]
        B=sum(w); L=rng.randint(2,B+1); d=rng.randint(1,L-1)
        r=build(w,z,L,d)
        if r is None: continue
        order,M=r; m=2 if b>=5 else 3
        c=counts(order,M,m)
        bf=[eligible_bruteforce(w,z,L,d,j) for j in range(1,m+1)]
        tested+=1
        if c!=bf: bad+=1; print('MISMATCH',w,z,L,d,c,bf)
    print('tested',tested,'mismatches',bad)
