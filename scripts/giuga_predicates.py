"""Cycle 07 exact predicates: two short classical Giuga-number lemmas.

Definitions (Wikipedia, "Giuga number", accessed 2026-11-29):
  n composite is a Giuga number iff for every distinct prime p | n,
  p divides (n/p - 1).

Claim G1: a Giuga number is squarefree.
Claim G2: no semiprime (two prime factors counted with multiplicity) is Giuga.

Only Python int arithmetic in the decision path. No floating point, no
external factorisation library; trial division on exact integers.

Predicates for exact_probe.py:
  giuga_implies_squarefree(n): implication over n in [2, N].
  giuga_implies_not_semiprime(n): implication over n in [2, N].
  giuga_known(k): k=0..4 selects the first five Giuga numbers listed on
      Wikipedia, with their printed prime factorisations, and checks the
      defining condition exactly.
"""

KNOWN = [
    (30, [2, 3, 5]),
    (858, [2, 3, 11, 13]),
    (1722, [2, 3, 7, 41]),
    (66198, [2, 3, 11, 17, 59]),
    (2214408306, [2, 3, 11, 23, 31, 47057]),
]


def prime_factors(n):
    """Prime factors with multiplicity, by exact trial division."""
    out = []
    m = n
    if m < 2:
        return out
    d = 2
    while d * d <= m:
        while m % d == 0:
            out.append(d)
            m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        out.append(m)
    return out


def distinct_primes(fs):
    seen = []
    for p in fs:
        if p not in seen:
            seen.append(p)
    return seen


def is_giuga_condition(n):
    """Defining congruence condition; true only for composite n >= 4."""
    if n < 4:
        return False
    fs = prime_factors(n)
    if len(fs) < 2:
        return False
    for p in distinct_primes(fs):
        if (n // p - 1) % p != 0:
            return False
    return True


def is_squarefree(n):
    fs = prime_factors(n)
    return len(fs) == len(distinct_primes(fs))


def is_semiprime(n):
    return len(prime_factors(n)) == 2


def giuga_implies_squarefree(n):
    if n < 2:
        return (False, "domain: n >= 2")
    if is_giuga_condition(n) and not is_squarefree(n):
        return (False, "Giuga condition holds but n is not squarefree: %d" % n)
    return (True, "n=%d ok" % n)


def giuga_implies_not_semiprime(n):
    if n < 2:
        return (False, "domain: n >= 2")
    if is_giuga_condition(n) and is_semiprime(n):
        return (False, "Giuga condition holds for semiprime %d" % n)
    return (True, "n=%d ok" % n)


def giuga_known(k):
    if k < 0 or k >= len(KNOWN):
        return (False, "domain: k = 0..4")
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
    if not is_squarefree(n) or is_semiprime(n):
        return (False, "lemma failed for n=%d" % n)
    return (True, "n=%d primes=%s" % (n, primes))


if __name__ == "__main__":
    for k in range(len(KNOWN)):
        print("k=%d" % k, giuga_known(k))
