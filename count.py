import numpy as np
def tau_perp(w):
    """w: k positive weights (log p_i). Returns (# consecutive disjoint pairs in subset-sum order, min gap)."""
    w=np.asarray(w,dtype=np.float64); k=len(w)
    masks=np.arange(1<<k,dtype=np.int64)
    s=np.zeros(1<<k)
    for i in range(k): s[(masks>>i)&1==1]+=w[i]
    o=np.argsort(s,kind='stable'); ss=s[o]
    m=masks[o]
    return int(np.count_nonzero((m[:-1]&m[1:])==0)), np.diff(ss).min()
