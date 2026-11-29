"""Cycle 09 exact predicates: Giuga numbers with at most four prime factors.

Claim G4: the only Giuga numbers with at most four distinct prime factors
are 30, 858 and 1722.

Uses Python int and fractions.Fraction only; no floating point in the
decision path.
"""

import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from giuga_predicates import distinct_primes, is_giuga_condition, prime_factors

CLASSIFIED = (30, 858, 1722)


def is_squarefree_exact(n):
    fs = prime_factors(n)
    return len(fs) == len(distinct_primes(fs))


def giuga_integral(n):
    """sum_{p|n} 1/p - 1/n is a positive integer (squarefree n only)."""
    if n < 2 or not is_squarefree_exact(n):
        return False
    s = -Fraction(1, n)
    for p in distinct_primes(prime_factors(n)):
        s += Fraction(1, p)
    return s.denominator == 1 and s > 0


def at_most_four_giuga_classified(n):
    """Every Giuga n with at most four distinct primes is in CLASSIFIED."""
    if n < 2:
        return (False, "domain: n >= 2")
    fs = prime_factors(n)
    if len(distinct_primes(fs)) <= 4 and is_giuga_condition(n):
        if n not in CLASSIFIED:
            return (False, "unclassified Giuga n=%d" % n)
    return (True, "n=%d ok" % n)


def integral_iff_giuga(n):
    """Check the integrality characterization on squarefree 2..4-prime n."""
    if n < 2:
        return (False, "domain: n >= 2")
    fs = prime_factors(n)
    d = len(distinct_primes(fs))
    if d < 2 or d > 4 or len(fs) != d:
        return (True, "outside squarefree 2..4-prime domain")
    if giuga_integral(n) != is_giuga_condition(n):
        return (False, "integrality/ Giuga mismatch at n=%d" % n)
    return (True, "n=%d ok" % n)


if __name__ == "__main__":
    for n in CLASSIFIED:
        print(n, is_giuga_condition(n), giuga_integral(n))
