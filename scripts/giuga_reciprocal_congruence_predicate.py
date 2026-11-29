"""Cycle 18 exact predicates: reciprocal-sum congruence for Giuga numbers.

Claim G12: for composite n >= 4, n is a Giuga number iff
    S(n) = sum over distinct primes p | n of (n / p)  satisfies  S(n) == 1 (mod n).

Claim G13: for a Giuga number n and every integer k >= 1,
    sum over distinct primes p | n of (n / p)^k == 1 (mod n).
More generally, for any integer polynomial f with f(0) = 0,
    sum over distinct primes p | n of f(n / p) == f(1) (mod n).

Reason (not used by the probes): n squarefree and n/p == 1 (mod p) at each
prime p | n; reduce the sum modulo each p_i and lift by CRT.

Only Python int arithmetic in the decision path. No floating point, no
external factorisation library; exact trial division is reused from
scripts/giuga_predicates.py. Large published values are checked from their
printed exact factorisations (verified by exact product), never by trial
division.

Predicates for exact_probe.py:
  giuga_reciprocal_equivalence(n): composite-domain equivalence over [2, N].
  giuga_power_sum_implication(n): Giuga => k=2 power-sum congruence.
  giuga_polynomial_implication(n): Giuga => f(t)=t^2+t gives sum == 2 (mod n).
  prime_power_congruence_fails(n): control, no prime power p^a (a>=2) passes.
  known_reciprocal_congruence(k): first five published Giuga numbers.
  published_reciprocal_congruence(k): all 13 published Giuga numbers.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from giuga_predicates import (  # noqa: E402
    distinct_primes,
    is_giuga_condition,
    prime_factors,
)
from giuga_even_prime_crt_predicate import PUBLISHED  # noqa: E402


def reciprocal_sum(n):
    """S(n) = sum n/p over distinct primes p | n, exact integers."""
    return sum(n // p for p in distinct_primes(prime_factors(n)))


def power_sum(n, k):
    """sum (n/p)^k over distinct primes p | n, exact integers."""
    return sum((n // p) ** k for p in distinct_primes(prime_factors(n)))


def giuga_reciprocal_equivalence(n):
    # The claim is about COMPOSITE n >= 4. A prime p has S(p)=p/p=1, so it
    # satisfies S == 1 (mod p) trivially while not being Giuga; primes must
    # be excluded from the domain rather than counted as failures.
    if n < 4:
        return (True, "n=%d outside composite domain n>=4" % n)
    if len(prime_factors(n)) < 2:
        return (True, "n=%d is prime, outside composite domain" % n)
    g = is_giuga_condition(n)
    c = (reciprocal_sum(n) - 1) % n == 0
    if g != c:
        return (False, "mismatch at n=%d (giuga=%s, congruence=%s)" % (n, g, c))
    return (True, "n=%d ok (giuga=%s)" % (n, g))


def giuga_power_sum_implication(n):
    if n < 2:
        return (False, "domain: n >= 2")
    if is_giuga_condition(n):
        s = power_sum(n, 2)
        if (s - 1) % n != 0:
            return (False, "k=2 power-sum congruence fails at n=%d" % n)
    return (True, "n=%d ok" % n)


def giuga_polynomial_implication(n):
    """f(t) = t^2 + t has f(0)=0 and f(1)=2; expect sum == 2 (mod n)."""
    if n < 2:
        return (False, "domain: n >= 2")
    if is_giuga_condition(n):
        s = sum((n // p) ** 2 + (n // p)
                for p in distinct_primes(prime_factors(n)))
        if (s - 2) % n != 0:
            return (False, "polynomial congruence fails at n=%d" % n)
    return (True, "n=%d ok" % n)


def prime_power_congruence_fails(n):
    """Control: a prime power p^a with a>=2 must NOT satisfy S == 1 (mod n)."""
    fs = prime_factors(n)
    if len(set(fs)) == 1 and len(fs) >= 2:
        s = n // fs[0]
        if (s - 1) % n == 0:
            return (False, "prime power n=%d satisfies the congruence" % n)
    return (True, "n=%d ok" % n)


def _check_published(k, table):
    if k < 0 or k >= len(table):
        return (False, "domain: k = 0..%d" % (len(table) - 1))
    n, primes = table[k]
    product = 1
    for p in primes:
        product *= p
    if product != n:
        return (False, "printed factorization mismatch for k=%d" % k)
    if len(primes) != len(distinct_primes(primes)):
        return (False, "repeated prime for k=%d" % k)
    s1 = sum(n // p for p in primes)
    s2 = sum((n // p) ** 2 for p in primes)
    if (s1 - 1) % n != 0:
        return (False, "S congruence failed for k=%d" % k)
    if (s2 - 1) % n != 0:
        return (False, "k=2 congruence failed for k=%d" % k)
    return (True, "n=%d (%d primes): S-1 and Q-1 both divisible by n"
            % (n, len(primes)))


def known_reciprocal_congruence(k):
    return _check_published(k, PUBLISHED[:5])


def published_reciprocal_congruence(k):
    return _check_published(k, PUBLISHED)


if __name__ == "__main__":
    for k in range(len(PUBLISHED)):
        print("k=%d" % k, published_reciprocal_congruence(k))
