"""Integer checks of the bounds on the stable exception counts."""
from math import gcd, isqrt

def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))

def shifts(k, m):
    return [a**k - 1 for a in range(2, m + 1)]

def check(p):
    D = p**(p-1)
    H = (p-1)*(D-2)//2
    even = shifts(p-1, (p+1)//2)
    assert gcd(*even) == p
    C = (even[0]//p - 1)*(even[-1]//p)
    assert p*p*C < 3*D
    assert 4*H > p**p
    for k in (p-2, p):
        m = 5 if k in (11, 23) else 3
        if p >= 29:
            m = isqrt(4*p-1)+1
        s = shifts(k, m)
        assert gcd(*s) == 1
        U = (s[0]-1)*s[-1]
        assert U < H
        if p < 29:
            print(f"p={p}, k={k}, m={m}, capped quotient={min(10, H//U)}")
        if p >= 29:
            assert U**2 < (25*p)**p
            assert p**p > 16*25**p
        if p >= 193:
            assert 2*p*H*2**p > U*3**p

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions by omitting -O.")
    primes = [p for p in range(7, 500) if prime(p)]
    for p in primes:
        check(p)
    print("Small primes checked:", [p for p in primes if p < 29])
    print("Both adjacent comparisons and peak bounds hold for", len(primes), "primes from 7 through 499.")
    print("Exponential ratio bound holds for", sum(p >= 193 for p in primes), "primes from 193 through 499.")
