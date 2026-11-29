"""Cycle 08 exact predicates: uniqueness of the three-prime Giuga number.

Claim G3: n = 30 is the only Giuga number with exactly three distinct
prime factors. Derived from p | qr-1, q | pr-1, r | pq-1 for n = pqr,
p < q < r.

Only Python int arithmetic; no floating point in the decision path.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from giuga_predicates import distinct_primes, is_giuga_condition, prime_factors


def is_prime_exact(m):
    if m < 2:
        return False
    fs = prime_factors(m)
    return len(fs) == 1 and fs[0] == m


def _primes_upto(limit):
    return [m for m in range(2, limit + 1) if is_prime_exact(m)]


PRIMES = _primes_upto(2000)


def three_prime_giuga_only_30(n):
    """Implication: a three-distinct-prime Giuga n must be 30."""
    if n < 2:
        return (False, "domain: n >= 2")
    fs = prime_factors(n)
    if len(fs) == 3 and len(distinct_primes(fs)) == 3:
        if is_giuga_condition(n) and n != 30:
            return (False, "three-prime Giuga other than 30: %d" % n)
    return (True, "n=%d ok" % n)


def derived_pair_check(k):
    """Probe the proof's derived pair constraint over decoded (p,q)."""
    if k < 0:
        return (False, "domain: k >= 0")
    i = k % 40
    j = k // 40 + i + 1
    if j >= len(PRIMES):
        return (True, "pair beyond generated prime range")
    p, q = PRIMES[i], PRIMES[j]
    if not (p < q and q < 2 * p):
        return (True, "q >= 2p: p=%d q=%d" % (p, q))
    d = q - p
    if (p * q - 1) % d != 0:
        return (True, "r not integral: p=%d q=%d" % (p, q))
    r = (p * q - 1) // d
    if r <= q or not is_prime_exact(r):
        return (True, "r not a larger prime: p=%d q=%d r=%d" % (p, q, r))
    if is_giuga_condition(p * q * r):
        if p == 2 and q == 3 and r == 5:
            return (True, "only case: n=30")
        return (False, "unexpected Giuga triple: %d %d %d" % (p, q, r))
    return (True, "triple not Giuga: p=%d q=%d r=%d" % (p, q, r))


if __name__ == "__main__":
    print("primes generated:", len(PRIMES))
    print("n=30", three_prime_giuga_only_30(30))
    print("p=2,q=3", derived_pair_check(0))
