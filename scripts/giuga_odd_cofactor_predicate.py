"""Cycle 15 exact predicates: odd-Giuga cofactor congruence.

Decisions use Python int only (exact trial division); no floating point.

Claim G9: if n is an odd Giuga number and p is a prime divisor, then
n/p == 1 (mod 2p), hence n == p (mod 2p^2) and n >= 2p^2 + p.
"""


def _prime_divisors(n):
    """Distinct prime divisors of n by exact trial division."""
    out = []
    m = n
    d = 2
    while d * d <= m:
        if m % d == 0:
            out.append(d)
            while m % d == 0:
                m //= d
        d += 1 if d == 2 else 2
    if m > 1:
        out.append(m)
    return out


def is_giuga(n):
    """Composite n such that p | (n/p - 1) for every prime p | n."""
    if n < 4:
        return False
    ps = _prime_divisors(n)
    if len(ps) < 2:
        return False
    for p in ps:
        if (n // p - 1) % p != 0:
            return False
    return True


def odd_cofactor_engine(n):
    """Engine lemma: odd composite n, every p|n with p|(n/p-1) has n/p == 1 (mod 2p).

    Also checks the resulting bound n/p >= 2p+1. Out-of-domain n pass trivially.
    """
    if n < 4 or n % 2 == 0:
        return True
    ps = _prime_divisors(n)
    if len(ps) < 2:
        return True
    for p in ps:
        q = n // p
        if (q - 1) % p == 0:
            if (q - 1) % (2 * p) != 0:
                return False
            if q < 2 * p + 1:
                return False
    return True


def odd_giuga_cofactor(n):
    """If n is an odd Giuga number, n == p (mod 2p^2) and n >= 2p^2+p for all p|n.

    Vacuous on odd n with no odd Giuga number; the engine predicate above is
    the non-vacuous finite test of the underlying parity + congruence step.
    """
    if n < 4 or n % 2 == 0:
        return True
    if not is_giuga(n):
        return True
    for p in _prime_divisors(n):
        if n % (2 * p * p) != p:
            return False
        if n < 2 * p * p + p:
            return False
    return True
