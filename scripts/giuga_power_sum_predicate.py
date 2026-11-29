"""Cycle 16 exact predicates: the Giuga power-sum congruence.

Claim G10: for composite n, n is a Giuga number iff

    S(n) = sum_{i=1}^{n-1} i^phi(n)  ==  -1 (mod n).

Every decision uses Python int only. pow(i, phi, n) is exact modular integer
arithmetic; no floating point appears anywhere in the decision path.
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


def is_composite(n):
    """Composite test by exact factorisation (n >= 4 and n not prime)."""
    if n < 4:
        return False
    ps = _prime_divisors(n)
    return not (len(ps) == 1 and ps[0] == n)


def totient(n):
    """Euler phi by exact integer arithmetic."""
    r = n
    for p in _prime_divisors(n):
        r = r // p * (p - 1)
    return r


def is_giuga(n):
    """Composite n with p | (n/p - 1) for every prime p | n."""
    if not is_composite(n):
        return False
    for p in _prime_divisors(n):
        if (n // p - 1) % p != 0:
            return False
    return True


def power_sum_mod(n):
    """Exact S(n) mod n by direct modular exponentiation, for n >= 2."""
    phi = totient(n)
    s = 0
    for i in range(1, n):
        s = (s + pow(i, phi, n)) % n
    return s


def power_sum_congruence(n):
    """For composite n: Giuga <=> S(n) == -1 (mod n). Out-of-domain pass.

    This is the full iff check: it fails if either direction fails.
    """
    if not is_composite(n):
        return True
    giuga = is_giuga(n)
    congr = power_sum_mod(n) == n - 1
    return giuga == congr


def power_sum_forward(n):
    """Forward direction only: Giuga composite n => S(n) == -1 (mod n)."""
    if not is_giuga(n):
        return True
    return power_sum_mod(n) == n - 1
