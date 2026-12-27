import numpy as np
def count_lex(V):
    """V: (k, d) integer matrix; element i has weight vector V[i]; order subsets lexicographically by vector sum
    (column 0 most significant). Last column should be a generic tie-breaker. Returns (#consecutive disjoint pairs, #ties)."""
    V=np.asarray(V,dtype=np.int64); k,d=V.shape
    masks=np.arange(1<<k,dtype=np.int64)
    S=np.zeros((d,1<<k),dtype=np.int64)
    for i in range(k):
        sel=((masks>>i)&1)==1
        S[:,sel]+=V[i][:,None]
    o=np.lexsort(S[::-1])
    Ss=S[:,o]; m=masks[o]
    ties=int(np.count_nonzero(np.all(Ss[:,1:]==Ss[:,:-1],axis=0)))
    return int(np.count_nonzero((m[:-1]&m[1:])==0)), ties
