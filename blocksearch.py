import sys, random, time, json, math
sys.path.insert(0,'.')
from automaton import build, growth
def rand_complete(rng,b,Bmax):
    while True:
        w=[1]
        while len(w)<b: w.append(rng.randint(1,min(sum(w)+1,Bmax)))
        w.sort()
        if all(w[i]<=1+sum(w[:i]) for i in range(b)) and sum(w)<=Bmax: return w
def rand_z(rng,b):
    if rng.random()<0.6:
        return [rng.choice([-1,1])*2**p for p in rng.sample(range(b+1),b)]
    while True:
        z=[rng.choice([-1,1])*rng.randint(1,3*2**b) for _ in range(b)]
        sums=set()
        ok=True
        for msk in range(1<<b):
            s=sum(z[i] for i in range(b) if msk>>i&1)
            if s in sums: ok=False;break
            sums.add(s)
        if ok: return z
if __name__=="__main__":
    seed=int(sys.argv[1]); secs=float(sys.argv[2]); rng=random.Random(seed)
    best=0; t0=time.time()
    while time.time()-t0<secs:
        b=rng.choice([5,6,6,7,7,8]); Bmax=rng.choice([2**b,int(1.5*2**b),3*2**(b-1)])
        w=rand_complete(rng,b,Bmax); z=rand_z(rng,b); B=sum(w)
        for _ in range(6):
            L=rng.randint(max(2,B//4),B+1); d=rng.randint(1,L-1)
            r=build(w,z,L,d,maxstates=200)
            if r is None: continue
            rho=growth(*r); val=rho**(1/b) if rho>0 else 0
            if val>best:
                best=val
                print(json.dumps({"val":val,"rho":rho,"b":b,"w":w,"z":z,"L":L,"d":d,"states":len(r[0])}),flush=True)
