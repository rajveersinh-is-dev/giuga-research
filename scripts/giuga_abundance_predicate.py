"""Cycle 13 exact predicates: every Giuga number is abundant.

Claim G7: if n is a Giuga number then sigma(n) > 2n, i.e. n is abundant.
Proof relies on Lemma I (sum_{p|n} 1/p - 1/n is a positive integer) and
G1 (n squarefree); see cycles/cycle-13/VERIFICATION.md.

Only Python int and fractions.Fraction in the decision path. No floating
point; exact trial division for prime factorisation.

Predicates for exact_probe.py:
  abundance_implication(n): Implication over n in [2, N]. Vacuous pass for
      non-Giuga n; non-vacuous at the published Giuga numbers in range.
  reciprocal_integer_implication(n): Re-check of Lemma I on the same domain:
      for Giuga n, sum 1/p - 1/n is an integer >= 1.
  known_giuga_abundance(k): k = 0..4 selects the first five published Giuga
      numbers and checks sigma(n) > 2n, Lemma I, and prod(1+1/p) > 1+sum(1/p).
"""

import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from giuga_predicates import (  # noqa: E402
    KNOWN,
    distinct_primes,
    is_giuga_condition,
    prime_factors,
)


def sigma(n):
    """Exact sum of divisors from the prime factorisation (multiplicative)."""
    if n < 1:
        return 0
    result = 1
    fs = prime_factors(n)
    for p in distinct_primes(fs):
        m = fs.count(p)
        result *= (p ** (m + 1) - 1) // (p - 1)
    return result


def is_abundant(n):
    return sigma(n) > 2 * n


def reciprocal_integer(n):
    """Lemma I quantity sum_{p|n} 1/p - 1/n as an exact Fraction."""
    total = Fraction(0, 1)
    for p in distinct_primes(prime_factors(n)):
        total += Fraction(1, p)
    return total - Fraction(1, n)


def abundance_implication(n):
    if n < 2:
        return (False, "domain: n >= 2")
    if is_giuga_condition(n) and not is_abundant(n):
        return (False, "Giuga but not abundant: n=%d sigma=%d" % (n, sigma(n)))
    return (True, "n=%d ok" % n)


def reciprocal_integer_implication(n):
    if n < 2:
        return (False, "domain: n >= 2")
    if is_giuga_condition(n):
        q = reciprocal_integer(n)
        if q.denominator != 1 or q < 1:
            return (False, "Lemma I failed: n=%d q=%s" % (n, q))
    return (True, "n=%d ok" % n)


def known_giuga_abundance(k):
    if k < 0 or k >= len(KNOWN):
        return (False, "domain: k = 0..4")
    n, primes = KNOWN[k]
    product = 1
    for p in primes:
        product *= p
    if product != n or not is_giuga_condition(n):
        return (False, "known Giuga number invalid for k=%d" % k)
    s = sigma(n)
    if not (s > 2 * n):
        return (False, "not abundant: n=%d sigma=%d" % (n, s))
    q = reciprocal_integer(n)
    if q.denominator != 1 or q < 1:
        return (False, "Lemma I failed: n=%d q=%s" % (n, q))
    prod_term = Fraction(1, 1)
    sum_term = Fraction(0, 1)
    for p in primes:
        prod_term *= Fraction(1, 1) + Fraction(1, p)
        sum_term += Fraction(1, p)
    if not (prod_term > 1 + sum_term and 1 + sum_term > 2):
        return (False, "product inequality failed: n=%d" % n)
    if prod_term != Fraction(s, n):
        return (False, "sigma/n != prod(1+1/p): n=%d" % n)
    return (True, "n=%d sigma=%d sigma/n=%s" % (n, s, Fraction(s, n)))


if __name__ == "__main__":
    for k in range(len(KNOWN)):
        print("k=%d" % k, known_giuga_abundance(k))
