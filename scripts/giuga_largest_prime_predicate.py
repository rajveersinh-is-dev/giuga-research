"""Cycle 12 exact predicates: largest prime factor of a Giuga number.

Claim G6: if n is a Giuga number and P is its largest prime factor, then
P^2 < n (equivalently, with M = n/P, M > P and M == 1 (mod P), so
M = t*P + 1 for an integer t >= 1 and n = t*P^2 + P >= P^2 + P).

Proof sketch (full proof in cycles/cycle-12/VERIFICATION.md): the defining
Giuga congruence at P gives P | (n/P - 1) = M - 1.  Since n is squarefree
(G1), P does not divide M, and M >= 2.  Hence M - 1 is a positive multiple
of P, so M >= P + 1 > P, giving P^2 < n.  For a semiprime p*q (p < q) this
says M = p < q = P, a contradiction, so G6 strictly generalises G2.

Only Python int arithmetic in the decision path; no floating point, no
external factorisation library.  Trial division on exact integers is reused
from scripts/giuga_predicates.py.

Predicates for exact_probe.py:
  largest_prime_sq_lt_n(n): implication over n in [2, N].  A Giuga number
      with largest prime P must satisfy P*P < n.
  known_giuga_largest_prime(k): k = 0..4 selects the first five listed
      Giuga numbers with their printed factorisations and checks both the
      definition and G6 exactly (non-vacuity, including tight cases).
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from giuga_predicates import distinct_primes, is_giuga_condition, prime_factors

KNOWN = [
    (30, [2, 3, 5]),
    (858, [2, 3, 11, 13]),
    (1722, [2, 3, 7, 41]),
    (66198, [2, 3, 11, 17, 59]),
    (2214408306, [2, 3, 11, 23, 31, 47057]),
]


def largest_prime(n):
    """Largest distinct prime factor of n, or None if n < 2."""
    ps = distinct_primes(prime_factors(n))
    return ps[-1] if ps else None


def cofactor_at_largest(n, p):
    """n / p for the largest prime p; exact integer division."""
    return n // p


def largest_prime_sq_lt_n(n):
    """Giuga => (largest prime)^2 < n, for n in [2, 200000]."""
    if n < 2:
        return (False, "domain: n >= 2")
    if not is_giuga_condition(n):
        return (True, "n=%d not Giuga (vacuous)" % n)
    p = largest_prime(n)
    m = cofactor_at_largest(n, p)
    if p * p < n:
        return (True, "n=%d P=%d M=%d P^2=%d < n; M mod P=%d" %
                (n, p, m, p * p, m % p))
    return (False, "n=%d is Giuga but P=%d, M=%d, P^2=%d >= n" %
            (n, p, m, p * p))


def known_giuga_largest_prime(k):
    """Check G6 on the first five listed Giuga numbers; k = 0..4."""
    if k < 0 or k >= len(KNOWN):
        return (False, "domain: k = 0..%d" % (len(KNOWN) - 1))
    n, primes = KNOWN[k]
    product = 1
    for p in primes:
        product *= p
    if product != n:
        return (False, "printed factorization mismatch for k=%d" % k)
    if len(primes) != len(distinct_primes(primes)):
        return (False, "repeated prime in printed factorization k=%d" % k)
    if not is_giuga_condition(n):
        return (False, "Giuga condition failed for n=%d" % n)
    p = largest_prime(n)
    m = cofactor_at_largest(n, p)
    if p != primes[-1]:
        return (False, "largest prime mismatch n=%d P=%d" % (n, p))
    if p * p >= n:
        return (False, "G6 failed: n=%d P=%d P^2=%d >= n" % (n, p, p * p))
    if (m - 1) % p != 0:
        return (False, "cofactor congruence failed n=%d M=%d P=%d" % (n, m, p))
    tight = (m == p + 1)
    return (True, "n=%d P=%d M=%d P^2=%d<n; M=tP+1 t=%d; tight(M=P+1)=%s" %
            (n, p, m, p * p, (m - 1) // p, tight))


if __name__ == "__main__":
    for k in range(len(KNOWN)):
        print("k=%d" % k, known_giuga_largest_prime(k))
