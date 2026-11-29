"""Cycle 14 exact predicates: Giuga prime-congruence criterion.

Claim G8: for composite n, n is a Giuga number iff for every prime p | n,
    n == p (mod p^2), equivalently p^2 | (n - p).
This is a one-line reformulation of the defining congruence p | (n/p - 1);
see cycles/cycle-14/VERIFICATION.md.

Corollaries checked here:
    C1: if n is even and Giuga then n == 2 (mod 4) (v2(n) = 1).
    C2: if 3 | n and n is Giuga then n == 3 (mod 9).
    C3: if 6 | n and n is Giuga then n == 30 (mod 36) (CRT of C1, C2).
Remark: n = p + t p^2 with t >= 1 gives n > p^2 for every prime p | n,
    strengthening claim G6 (which covered only the largest prime factor).

Only Python int arithmetic in the decision path. No floating point, no
external factorisation library; exact trial division reused from
scripts/giuga_predicates.py.

Predicates for exact_probe.py:
  congruence_implication(n): implication over n in [2, N]; for Giuga n check
      n % p^2 == p for every distinct prime p | n.
  criterion_equivalence(n): for composite squarefree n check that the Giuga
      condition holds iff the congruence holds for every p | n.
  even_two_adic_implication(n): if n is an even Giuga number, n % 4 == 2.
  three_adic_implication(n): if 3 | n and n is Giuga, n % 9 == 3.
  size_all_primes_implication(n): if n is Giuga, n > p^2 for every p | n.
  known_giuga_congruence(k): k = 0..4 selects the first five published Giuga
      numbers and checks the criterion and all corollaries exactly.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from giuga_predicates import (  # noqa: E402
    KNOWN,
    distinct_primes,
    is_giuga_condition,
    is_squarefree,
    prime_factors,
)


def congruence_holds_for_all(n):
    """Return (bool, list of failing primes) for n == p mod p^2 at every p|n."""
    bad = []
    for p in distinct_primes(prime_factors(n)):
        if (n - p) % (p * p) != 0:
            bad.append(p)
    return (len(bad) == 0, bad)


def congruence_implication(n):
    if n < 2:
        return (False, "domain: n >= 2")
    if is_giuga_condition(n):
        ok, bad = congruence_holds_for_all(n)
        if not ok:
            return (False, "Giuga but congruence fails: n=%d p=%s" % (n, bad))
    return (True, "n=%d ok" % n)


def criterion_equivalence(n):
    if n < 4:
        return (False, "domain: n >= 4")
    if not is_squarefree(n) or len(prime_factors(n)) < 2:
        return (True, "n=%d outside squarefree composite domain" % n)
    ok, _ = congruence_holds_for_all(n)
    if is_giuga_condition(n) != ok:
        return (False, "criterion mismatch at n=%d (giuga=%s congruence=%s)"
                % (n, is_giuga_condition(n), ok))
    return (True, "n=%d ok" % n)


def even_two_adic_implication(n):
    if n < 2:
        return (False, "domain: n >= 2")
    if is_giuga_condition(n) and n % 2 == 0 and n % 4 != 2:
        return (False, "even Giuga with v2 != 1: n=%d" % n)
    return (True, "n=%d ok" % n)


def three_adic_implication(n):
    if n < 2:
        return (False, "domain: n >= 2")
    if is_giuga_condition(n) and n % 3 == 0 and n % 9 != 3:
        return (False, "Giuga divisible by 3 but n %% 9 != 3: n=%d" % n)
    return (True, "n=%d ok" % n)


def size_all_primes_implication(n):
    if n < 2:
        return (False, "domain: n >= 2")
    if is_giuga_condition(n):
        for p in distinct_primes(prime_factors(n)):
            if n <= p * p:
                return (False, "Giuga with n <= p^2: n=%d p=%d" % (n, p))
    return (True, "n=%d ok" % n)


def known_giuga_congruence(k):
    if k < 0 or k >= len(KNOWN):
        return (False, "domain: k = 0..4")
    n, primes = KNOWN[k]
    product = 1
    for p in primes:
        product *= p
    if product != n or len(primes) != len(distinct_primes(primes)):
        return (False, "known factorization invalid for k=%d" % k)
    if not is_giuga_condition(n):
        return (False, "Giuga condition failed for n=%d" % k)
    ok, bad = congruence_holds_for_all(n)
    if not ok:
        return (False, "congruence failed for n=%d p=%s" % (n, bad))
    if n % 2 == 0 and n % 4 != 2:
        return (False, "C1 failed for n=%d" % n)
    if n % 3 == 0 and n % 9 != 3:
        return (False, "C2 failed for n=%d" % n)
    if n % 6 == 0 and n % 36 != 30:
        return (False, "C3 failed for n=%d" % n)
    for p in distinct_primes(prime_factors(n)):
        if n <= p * p:
            return (False, "size remark failed for n=%d p=%d" % (n, p))
    return (True, "n=%d p^2|n-p for all p; n%%4=%d n%%9=%d n%%36=%d"
            % (n, n % 4, n % 9, n % 36))


if __name__ == "__main__":
    for k in range(len(KNOWN)):
        print("k=%d" % k, known_giuga_congruence(k))
