#!/usr/bin/env python3
"""Independent exact checker (no numpy, no floats).
Usage: python3 verify.py witnesses.json
For each entry {"k":..,"claim":..,"primes":[...]} it checks: the primes are distinct primes
(deterministic Miller-Rabin, valid below 3.3e24), n = product, and counts i with gcd(d_i, d_{i+1}) = 1
over the sorted divisors d_1 < ... < d_{2^k} of n. Positive and negative controls are run first."""
import json, sys
from math import gcd

def is_prime(n):
    if n < 2: return False
    small = [2,3,5,7,11,13,17,19,23,29,31,37,41]
    for p in small:
        if n % p == 0: return n == p
    assert n < 3317044064679887385961981, "deterministic MR bound exceeded"
    d, s = n - 1, 0
    while d % 2 == 0: d //= 2; s += 1
    for a in small:
        x = pow(a, d, n)
        if x in (1, n - 1): continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1: break
        else: return False
    return True

def tau_perp_from_primes(ps):
    divs = [1]
    for p in ps: divs += [d * p for d in divs]
    divs.sort()
    assert all(a < b for a, b in zip(divs, divs[1:]))
    return sum(1 for a, b in zip(divs, divs[1:]) if gcd(a, b) == 1)

def tau_perp_bruteforce(n):
    divs = [d for d in range(1, n + 1) if n % d == 0]
    return sum(1 for a, b in zip(divs, divs[1:]) if gcd(a, b) == 1)

def controls():
    # positive controls: known values (Erdos-Hall: tau_perp(30)=4; primorial 2310 gives 12 per the literature)
    assert tau_perp_from_primes([2, 3, 5]) == tau_perp_bruteforce(30) == 4
    assert tau_perp_from_primes([2, 3, 5, 7, 11]) == tau_perp_bruteforce(2310) == 12
    for ps in ([2, 3, 7], [3, 5, 7, 11], [2, 5, 7, 13, 19]):
        n = 1
        for p in ps: n *= p
        assert tau_perp_from_primes(ps) == tau_perp_bruteforce(n)
    # p_i > product of previous primes gives tau_perp = omega (Erdos-Hall)
    assert tau_perp_from_primes([2, 3, 7, 43, 1811]) == 5
    assert not is_prime(1) and not is_prime(561) and is_prime(1000003) and not is_prime(3215031751)
    # negative controls: the checker must reject a wrong count, a composite and a repeated prime
    assert check_entry({"k": 5, "claim": 13, "primes": [2, 3, 5, 7, 11]}) is False
    assert check_entry({"k": 3, "claim": 4, "primes": [2, 3, 9]}) is False
    assert check_entry({"k": 3, "claim": 4, "primes": [2, 3, 3]}) is False
    assert check_entry({"k": 5, "claim": 12, "primes": [2, 3, 5, 7, 11]}) is True
    print("controls OK")

def check_entry(e, show=False):
    ps = e["primes"]; k = e["k"]
    good = len(ps) == k and len(set(ps)) == k and all(is_prime(p) for p in ps)
    t = tau_perp_from_primes(sorted(ps)) if good else None
    res = bool(good and t == e["claim"])
    if show:
        print(f"k={k:2d} claim={e['claim']:6d} computed={t} {'OK' if res else 'FAIL'}")
    return res

if __name__ == "__main__":
    controls()
    W = json.load(open(sys.argv[1]))
    if not W:
        print("FAIL: no entries"); sys.exit(1)
    ok = all([check_entry(e, show=True) for e in W])
    sys.exit(0 if ok else 1)
