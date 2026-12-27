import sys,json,math,numpy as np
sys.path.insert(0,'.')
from level import combos, anneal
k,a,seeds,iters=map(int,sys.argv[1:5])
masks=combos(k,a); best=0
for seed in range(seeds):
    rng=np.random.default_rng(seed); u=rng.random(k)+0.5
    b,bu=anneal(masks,u,iters,2.0,0.05,seed)
    if b>best: best=b; BU=bu
print(json.dumps({"k":k,"a":a,"h":int(best),"fib":math.comb(k-a,a),"u":list(map(float,BU))}))
