"""Independent implementation of the counting rule of Osorio Oviedo, 'Redundant digits and coprime adjacent
divisors' (27 Dec 2026), Proposition 2, for block-structured systems:
 block primary weights w (complete: every 0..B is a subset sum), secondary z (distinct subset sums),
 radix L, shift digit d, m blocks. Returns transfer matrix and growth rate."""
import numpy as np, itertools, math
from collections import deque

def local_extrema(w,z):
    b=len(w); B=sum(w)
    P={};Q={}
    for mask in range(1<<b):
        x=sum(w[i] for i in range(b) if mask>>i&1); zz=sum(z[i] for i in range(b) if mask>>i&1)
        if x not in P or zz>P[x][1]: P[x]=(mask,zz)
        if x not in Q or zz<Q[x][1]: Q[x]=(mask,zz)
    # distinct secondary sums required
    sums=[sum(z[i] for i in range(b) if mask>>i&1) for mask in range(1<<b)]
    if len(set(sums))<len(sums): return None
    if any(x not in P for x in range(B+1)): return None
    return P,Q,B

def transitions(state,P,Q,B,L,d):
    a,u,v,r,s=state; out={}
    for x in range(B+1):
        # extremality test for P_x over j in [x-v, x+u]
        zp=P[x][1]
        if any(P[j][1]>zp for j in range(max(0,x-v),min(B,x+u)+1)): continue
        for y in range(B+1):
            if (a+d+x-y)%L: continue
            if P[x][0]&Q[y][0]: continue
            zq=Q[y][1]
            if any(Q[j][1]<zq for j in range(max(0,y-s),min(B,y+r)+1)): continue
            ns=((a+d+x-y)//L,(x+u)//L,(B-x+v)//L,(y+r)//L,(B-y+s)//L)
            out[ns]=out.get(ns,0)+1
    return out

def build(w,z,L,d,maxstates=400):
    le=local_extrema(w,z)
    if le is None: return None
    P,Q,B=le
    if not (2<=L<=B+1 and 0<d<L): return None
    start=(0,0,0,0,0); idx={start:0}; order=[start]; T={}
    dq=deque([start])
    while dq:
        st=dq.popleft(); tr=transitions(st,P,Q,B,L,d); T[st]=tr
        for ns in tr:
            if ns not in idx:
                idx[ns]=len(order); order.append(ns); dq.append(ns)
                if len(order)>maxstates: return None
    n=len(order); M=np.zeros((n,n),dtype=object)
    for st,tr in T.items():
        for ns,c in tr.items(): M[idx[st],idx[ns]]+=c
    return order,M

def counts(order,M,mmax):
    n=len(order); vec=np.zeros(n,dtype=object); vec[0]=1; res=[]
    acc=np.array([1 if s[0]==0 else 0 for s in order],dtype=object)
    for m in range(1,mmax+1):
        vec=vec.dot(M); res.append(int(vec.dot(acc)))
    return res

def growth(order,M):
    n=len(order); A=(M!=0)
    # co-reachable to accepting states
    acc={i for i,s in enumerate(order) if s[0]==0}
    co=set(acc); changed=True
    while changed:
        changed=False
        for i in range(n):
            if i not in co and any(A[i,j] and j in co for j in range(n)): co.add(i); changed=True
    keep=sorted(co)  # all states are reachable by construction
    if not keep: return 0.0
    Mf=np.array(M[np.ix_(keep,keep)],dtype=float)
    return max(abs(np.linalg.eigvals(Mf))) if len(keep) else 0.0

if __name__=="__main__":
    w=[1,2,3,6,12,24]; z=[2,1,4,-8,16,-32]
    order,M=build(w,z,48,16)
    print('states',order); print(M); print('counts',counts(order,M,4))
    rho=growth(order,M); print('rho',rho,'per coord',rho**(1/6))
