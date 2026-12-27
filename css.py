import numpy as np, math
def tau_int(u):
    """exact count for integer utilities with all subset sums distinct"""
    k=len(u); n=1<<k; masks=np.arange(n,dtype=np.int64); s=np.zeros(n,dtype=np.int64)
    for i in range(k): s[((masks>>i)&1)==1]+=u[i]
    o=np.argsort(s,kind='stable'); ss=s[o]
    assert np.all(np.diff(ss)>0), "ties"
    m=masks[o]; return int(np.count_nonzero((m[:-1]&m[1:])==0))
phi=(1+5**.5)/2
for n in range(3,21):
    q=((-1)**(n+1)+2**n)//3
    if q%2==0: continue
    u=[2**i for i in range(1,n+1)]+[q]
    t=tau_int(u); k=n+1
    print(k,t,'t/phi^k=%.3f'%(t/phi**k),'t^(1/k)=%.4f'%(t**(1/k)))
