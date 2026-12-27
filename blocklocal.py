import sys, random, time, json, math
sys.path.insert(0,'.')
from automaton import build, growth
def complete(w): 
    w=sorted(w); return w[0]==1 and all(w[i]<=1+sum(w[:i]) for i in range(len(w)))
def distinct(z):
    s=set()
    for msk in range(1<<len(z)):
        v=sum(z[i] for i in range(len(z)) if msk>>i&1)
        if v in s: return False
        s.add(v)
    return True
def evaluate(w,z,L,d):
    r=build(w,z,L,d,maxstates=300)
    if r is None: return 0
    rho=growth(*r); return rho**(1/len(w)) if rho>0 else 0
def mutate(rng,w,z,L,d):
    w=list(w); z=list(z); b=len(w)
    t=rng.random()
    if t<0.25:
        i=rng.randrange(b); w[i]=max(1,w[i]+rng.choice([-2,-1,1,2])); 
        order=sorted(range(b),key=lambda j:w[j]); w=[w[j] for j in order]; z=[z[j] for j in order]
    elif t<0.45: i=rng.randrange(b); z[i]=-z[i]
    elif t<0.6: i,j=rng.sample(range(b),2); z[i],z[j]=z[j],z[i]
    elif t<0.7: i=rng.randrange(b); z[i]=z[i]+rng.choice([-1,1])*rng.randint(1,4)
    elif t<0.85: L=L+rng.choice([-2,-1,1,2])
    else: d=d+rng.choice([-2,-1,1,2])
    B=sum(w)
    L=max(2,min(L,B+1)); d=max(1,min(d,L-1))
    return w,z,L,d
if __name__=="__main__":
    seed=int(sys.argv[1]); secs=float(sys.argv[2]); start=json.loads(sys.argv[3]); rng=random.Random(seed)
    w,z,L,d=start['w'],start['z'],start['L'],start['d']; cur=evaluate(w,z,L,d); best=cur; t0=time.time(); T=0.01
    print(json.dumps({"val":best,"w":w,"z":z,"L":L,"d":d}),flush=True)
    while time.time()-t0<secs:
        w2,z2,L2,d2=mutate(rng,w,z,L,d)
        if not complete(w2) or not distinct(z2): continue
        v=evaluate(w2,z2,L2,d2)
        if v>=cur or rng.random()<math.exp((v-cur)/T):
            w,z,L,d,cur=w2,z2,L2,d2,v
            if v>best:
                best=v; print(json.dumps({"val":best,"w":w,"z":z,"L":L,"d":d}),flush=True)
