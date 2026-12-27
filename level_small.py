import sys,json,math,numpy as np
sys.path.insert(0,'.')
from level import combos, anneal
k=int(sys.argv[1]); a=int(sys.argv[2])
masks=combos(k,a); best=0
for seed in range(int(sys.argv[3])):
    rng=np.random.default_rng(seed); u=rng.random(k)+0.5
    b,_=anneal(masks,u,20000,2.0,0.05,seed); best=max(best,b)
print(k,a,best,math.comb(k-a,a))
