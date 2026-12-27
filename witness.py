"""Turn real weights (from search.py) into distinct primes realising the same divisor order; exact check via verify.py."""
import numpy as np, json, sys, math
sys.path.insert(0,'.')
from verify import is_prime, tau_perp_from_primes
def nextprime(n):
    n=max(n,2)
    while not is_prime(n): n+=1
    return n
def primes_for(w, target):
    w=np.sort(np.asarray(w,float)); w=w/w[0]
    for lam in np.exp(np.linspace(math.log(0.5),math.log(60),400)):
        ps=[nextprime(int(math.exp(lam*x))) for x in w]
        if len(set(ps))<len(ps): continue
        if max(ps)>10**22: break
        t=tau_perp_from_primes(sorted(ps))
        if t>=target: return ps,t
    return None,None
if __name__=="__main__":
    out=[]
    for f in sys.argv[1:]:
        L=[json.loads(l) for l in open(f)]; b=max(L,key=lambda d:d['best'])
        ps,t=primes_for(b['w'],b['best'])
        print(b['k'],b['best'],t,ps,flush=True)
        if ps: out.append({"k":b['k'],"claim":t,"primes":ps})
    json.dump(out,open('witnesses_new.json','w'),indent=1)
