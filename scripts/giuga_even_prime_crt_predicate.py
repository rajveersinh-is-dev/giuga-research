"""Cycle 17 exact predicates: even-Giuga parity-lifted prime congruence.

Claim G11: if n is an even Giuga number and p is an odd prime divisor of n,
    n == p + (2 - p) p^2  (mod 4 p^2),
equivalently  n/p == 1 + (2 - p) p  (mod 4 p).

Reason: an even Giuga number has n == 2 (mod 4) (the p = 2 instance of the
defining congruence); the defining congruence at p gives n == p (mod p^2);
gcd(4, p^2) = 1 for odd p, and p^2 == 1 (mod 4), so CRT yields the class.

Only Python int arithmetic in the decision path. No floating point, no
external factorisation library; exact trial division reused from
scripts/giuga_predicates.py.

Predicates for exact_probe.py:
  even_prime_crt_implication(n): implication on n in [2, N]; for an even Giuga
      n check the CRT congruence at every odd prime p | n.
  even_crt_equivalence(n): for even composite n, Giuga iff n == 2 (mod 4) and
      the CRT congruence holds at every odd prime p | n.
  known_even_prime_crt(k): k = 0..4, first five published Giuga numbers.
  published_even_prime_crt(k): k = 0..12, all 13 published Giuga numbers, each
      with its printed prime factorisation checked by exact product.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from giuga_predicates import (  # noqa: E402
    distinct_primes,
    is_giuga_condition,
    prime_factors,
)


def crt_residue(p):
    """The class p + (2-p)p^2 modulo 4p^2, reduced to [0, 4p^2)."""
    return (p + (2 - p) * p * p) % (4 * p * p)


def crt_holds_at_all_odd_primes(n):
    """Return (bool, list of odd primes where the CRT congruence fails)."""
    bad = []
    for p in distinct_primes(prime_factors(n)):
        if p == 2:
            continue
        if n % (4 * p * p) != crt_residue(p):
            bad.append(p)
    return (len(bad) == 0, bad)


def even_prime_crt_implication(n):
    if n < 2:
        return (False, "domain: n >= 2")
    if is_giuga_condition(n) and n % 2 == 0:
        ok, bad = crt_holds_at_all_odd_primes(n)
        if not ok:
            return (False, "even Giuga n=%d fails CRT at p=%s" % (n, bad))
    return (True, "n=%d ok" % n)


def even_crt_equivalence(n):
    if n < 4 or n % 2 != 0:
        return (True, "n=%d outside even-composite domain" % n)
    giuga = is_giuga_condition(n)
    crt = n % 4 == 2 and crt_holds_at_all_odd_primes(n)[0]
    if giuga != crt:
        return (False, "equivalence mismatch at n=%d (giuga=%s crt=%s)"
                % (n, giuga, crt))
    return (True, "n=%d ok" % n)


# First five published Giuga numbers (as in scripts/giuga_predicates.py).
KNOWN = [
    (30, [2, 3, 5]),
    (858, [2, 3, 11, 13]),
    (1722, [2, 3, 7, 41]),
    (66198, [2, 3, 11, 17, 59]),
    (2214408306, [2, 3, 11, 23, 31, 47057]),
]

# All 13 published Giuga numbers, Wikipedia "Giuga number", oldid 1378676030.
PUBLISHED = [
    (30, [2, 3, 5]),
    (858, [2, 3, 11, 13]),
    (1722, [2, 3, 7, 41]),
    (66198, [2, 3, 11, 17, 59]),
    (2214408306, [2, 3, 11, 23, 31, 47057]),
    (24423128562, [2, 3, 7, 43, 3041, 4447]),
    (432749205173838, [2, 3, 7, 59, 163, 1381, 775807]),
    (14737133470010574, [2, 3, 7, 71, 103, 67213, 713863]),
    (550843391309130318, [2, 3, 7, 71, 103, 61559, 29133437]),
    (244197000982499715087866346,
     [2, 3, 11, 23, 31, 47137, 28282147, 3892535183]),
    (554079914617070801288578559178,
     [2, 3, 11, 23, 31, 47059, 2259696349, 110725121051]),
    (1910667181420507984555759916338506,
     [2, 3, 7, 43, 1831, 138683, 2861051, 1456230512169437]),
    (4200017949707747062038711509670656632404195753751630609228764416142557211582098432545190323474818,
     [2, 3, 11, 23, 31, 47059, 2217342227, 1729101023519,
      8491659218261819498490029296021, 58254480569119734123541298976556403]),
]


def _giuga_from_primes(n, primes):
    """Defining congruence using a supplied exact factorisation (no factoring)."""
    for p in primes:
        if (n // p - 1) % p != 0:
            return False
    return True


def _crt_from_primes(n, primes):
    """CRT residues at the supplied odd primes (no factoring of large n)."""
    bad = []
    for p in primes:
        if p == 2:
            continue
        if n % (4 * p * p) != crt_residue(p):
            bad.append(p)
    return (len(bad) == 0, bad)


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
    # Trial division of the largest published value is infeasible; use the
    # printed factorisation for both the Giuga check and the CRT residues.
    if not _giuga_from_primes(n, primes) or n % 4 != 2:
        return (False, "Giuga/v2 check failed for k=%d" % k)
    ok, bad = _crt_from_primes(n, primes)
    if not ok:
        return (False, "CRT failed for k=%d at p=%s" % (k, bad))
    return (True, "n=%d: %d odd primes, all CRT residues match"
            % (n, len(primes) - 1))


def known_even_prime_crt(k):
    return _check_published(k, KNOWN)


def published_even_prime_crt(k):
    return _check_published(k, PUBLISHED)


if __name__ == "__main__":
    for k in range(len(PUBLISHED)):
        print("k=%d" % k, published_even_prime_crt(k))
