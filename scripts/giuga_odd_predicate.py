"""Cycle 11 exact predicates: odd Giuga numbers need at least 9 prime factors.

Claim G5: every Giuga number with at most 8 distinct prime factors is even;
equivalently, every odd Giuga number has at least 9 distinct prime factors.

The proof rests on the exact rational inequality that the sum of reciprocals
of the first 8 odd primes is < 1 (while that of the first 9 is > 1).

Only Python int and fractions.Fraction are used in the decision path; no
floating point and no external factorisation library.

Predicates for exact_probe.py:
  extremal_odd_reciprocal(k): k=1..10; sum of reciprocals of the first k odd
      primes must be < 1 for k <= 8 and > 1 for k >= 9.
  odd_small_k_not_giuga(n): odd n with fewer than 9 distinct prime factors
      must fail the Giuga congruence condition.
"""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from giuga_predicates import distinct_primes, is_giuga_condition, prime_factors

FIRST_ODD_PRIMES = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41]


def first_k_odd_reciprocal_sum(k):
    """Exact sum of 1/p over the first k odd primes, as a Fraction."""
    if k < 1 or k > len(FIRST_ODD_PRIMES):
        raise ValueError("k out of range 1..%d" % len(FIRST_ODD_PRIMES))
    s = Fraction(0)
    for p in FIRST_ODD_PRIMES[:k]:
        s += Fraction(1, p)
    return s


def extremal_odd_reciprocal(k):
    """For k <= 8 the extremal sum is < 1; for k >= 9 it exceeds 1."""
    if k < 1 or k > len(FIRST_ODD_PRIMES):
        return (False, "domain: k = 1..%d" % len(FIRST_ODD_PRIMES))
    s = first_k_odd_reciprocal_sum(k)
    if k <= 8:
        ok = s < 1
    else:
        ok = s > 1
    return (ok, "k=%d sum=%s (<1)=%s (>1)=%s" % (k, s, s < 1, s > 1))


def odd_subset_reciprocal_lt_one(mask):
    """Every subset of <= 8 odd primes among the first 12 has reciprocal sum < 1.

    The integer mask selects primes from FIRST_ODD_PRIMES[:12]; bit i selects
    the i-th odd prime. Subsets of size >= 9 are outside the claim.
    """
    if mask < 0 or mask >= (1 << 12):
        return (False, "domain: mask = 0..4095")
    chosen = [FIRST_ODD_PRIMES[i] for i in range(12) if mask & (1 << i)]
    if len(chosen) >= 9:
        return (True, "outside k<9 domain")
    s = Fraction(0)
    for p in chosen:
        s += Fraction(1, p)
    if s >= 1:
        return (False, "subset %s has sum %s >= 1" % (chosen, s))
    return (True, "k=%d sum=%s < 1" % (len(chosen), s))


def odd_small_k_not_giuga(n):
    """Odd n with < 9 distinct prime factors cannot satisfy Giuga congruences."""
    if n < 3 or n % 2 == 0:
        return (True, "outside odd domain")
    k = len(distinct_primes(prime_factors(n)))
    if k >= 9:
        return (True, "outside k<9 domain")
    if is_giuga_condition(n):
        return (False, "odd n=%d with k=%d is Giuga" % (n, k))
    return (True, "n=%d k=%d not Giuga" % (n, k))


if __name__ == "__main__":
    for k in range(1, len(FIRST_ODD_PRIMES) + 1):
        print("k=%d" % k, extremal_odd_reciprocal(k))
