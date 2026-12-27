"""Exhaustive-ish search over small integer weight vectors (with generic tie-break) for the level problem h(k,a)
and for full g(k). Tie-break: lexicographic (integer weight, then a fixed generic perturbation)."""
import sys, itertools, math, numpy as np
sys.path.insert(0,'.')
from level import combos

def level_count_int(u,masks,k,tb):
    # sort by (integer sum, tie-break sum); count disjoint consecutive
    s=np.zeros(len(masks),dtype=np.int64); t=np.zeros(len(masks))
    for i in range(k):
        sel=((masks>>i)&1)==1; s[sel]+=u[i]; t[sel]+=tb[i]
    o=np.lexsort((t,s)); m=masks[o]
    return int(np.count_nonzero((m[:-1]&m[1:])==0))
if __name__=="__main__":
    k,a,U=map(int,sys.argv[1:4])
    masks=combos(k,a); rng=np.random.default_rng(0)
    best=0
    for u in itertools.combinations(range(1,U+1),k):
        for trial in range(3):
            tb=rng.random(k)
            c=level_count_int(np.array(u),masks,k,tb)
            if c>best: best=c; print(best,u,flush=True)
