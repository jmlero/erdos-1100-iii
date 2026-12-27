"""Numba version of automaton.py (same rule), for wide searches. Results are re-checked with automaton.py."""
import numpy as np, numba as nb, random, sys, time, json, math
@nb.njit(cache=True)
def extrema(w,z):
    b=w.shape[0]; B=0
    for i in range(b): B+=w[i]
    Pm=-np.ones(B+1,np.int64); Pz=np.zeros(B+1,np.int64); Qm=-np.ones(B+1,np.int64); Qz=np.zeros(B+1,np.int64)
    for msk in range(1<<b):
        x=0; s=0
        for i in range(b):
            if (msk>>i)&1: x+=w[i]; s+=z[i]
        if Pm[x]<0 or s>Pz[x]: Pm[x]=msk; Pz[x]=s
        if Qm[x]<0 or s<Qz[x]: Qm[x]=msk; Qz[x]=s
    return Pm,Pz,Qm,Qz,B
@nb.njit(cache=True)
def trans(a,u,v,r,s,Pm,Pz,Qm,Qz,B,L,d,out,cnt):
    n=0
    for x in range(B+1):
        lo=max(0,x-v); hi=min(B,x+u); ok=True
        for j in range(lo,hi+1):
            if Pz[j]>Pz[x]: ok=False; break
        if not ok: continue
        for y in range(B+1):
            t=a+d+x-y
            if t%L!=0: continue
            if Pm[x]&Qm[y]: continue
            lo2=max(0,y-s); hi2=min(B,y+r); ok2=True
            for j in range(lo2,hi2+1):
                if Qz[j]<Qz[y]: ok2=False; break
            if not ok2: continue
            ns0=t//L; ns1=(x+u)//L; ns2=(B-x+v)//L; ns3=(y+r)//L; ns4=(B-y+s)//L
            found=-1
            for q in range(n):
                if out[q,0]==ns0 and out[q,1]==ns1 and out[q,2]==ns2 and out[q,3]==ns3 and out[q,4]==ns4: found=q; break
            if found<0:
                out[n,0]=ns0;out[n,1]=ns1;out[n,2]=ns2;out[n,3]=ns3;out[n,4]=ns4;cnt[n]=1;n+=1
            else: cnt[found]+=1
    return n
def rate(w,z,L,d,maxstates=300):
    w=np.array(w,np.int64); z=np.array(z,np.int64)
    Pm,Pz,Qm,Qz,B=extrema(w,z)
    if (Pm<0).any(): return 0.0
    out=np.zeros((4*(B+1)**2+4,5),np.int64); cnt=np.zeros(4*(B+1)**2+4,np.int64)
    idx={(0,0,0,0,0):0}; order=[(0,0,0,0,0)]; edges=[]; i=0
    while i<len(order):
        st=order[i]; n=trans(*st,Pm,Pz,Qm,Qz,B,L,d,out,cnt)
        for q in range(n):
            ns=tuple(int(x) for x in out[q]); 
            if ns not in idx:
                idx[ns]=len(order); order.append(ns)
                if len(order)>maxstates: return 0.0
            edges.append((i,idx[ns],int(cnt[q])))
        i+=1
    N=len(order); M=np.zeros((N,N))
    for a,b2,c in edges: M[a,b2]+=c
    acc=[k for k,s in enumerate(order) if s[0]==0]
    co=set(acc); ch=True
    while ch:
        ch=False
        for a,b2,c in edges:
            if b2 in co and a not in co: co.add(a); ch=True
    keep=sorted(co)
    if not keep: return 0.0
    return float(max(abs(np.linalg.eigvals(M[np.ix_(keep,keep)]))))
def complete(w): return w[0]==1 and all(w[i]<=1+sum(w[:i]) for i in range(len(w)))
if __name__=="__main__":
    seed=int(sys.argv[1]); secs=float(sys.argv[2]); rng=random.Random(seed); best=0; t0=time.time(); evals=0
    while time.time()-t0<secs:
        b=rng.choice([6,7,7,8,8,9])
        # structured complete sequences: start small then near-doubling with perturbations
        while True:
            k0=rng.randint(2,4); w=sorted(rng.sample(range(1,6),k0)) if rng.random()<0.5 else [1,2,3,4][:k0]
            if w[0]!=1: w=[1]+w[1:]
            while len(w)<b:
                S=sum(w); w.append(max(w[-1],min(S+1, S+rng.choice([0,0,1,-1,-2,-S//4]))))
            w=sorted(w)
            if complete(w): break
        exps=rng.sample(range(b+1),b); z=[rng.choice([-1,1])*2**e for e in exps]
        B=sum(w)
        for _ in range(8):
            L=rng.choice([B,B+1,B-1,B//2,(2*B)//3,B//3,rng.randint(max(2,B//4),B+1)]); L=max(2,min(L,B+1))
            d=rng.choice([L//3,L//2,(2*L)//3,L//4,rng.randint(1,L-1)]); d=max(1,min(d,L-1))
            r=rate(w,z,L,d); evals+=1
            v=r**(1/b) if r>0 else 0
            if v>best:
                best=v; print(json.dumps({"val":v,"rho":r,"b":b,"w":w,"z":z,"L":L,"d":d}),flush=True)
    print(json.dumps({"evals":evals}),flush=True)
