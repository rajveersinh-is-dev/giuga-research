# Cycle 18 claims

Definition used throughout: a composite integer n is a **Giuga number** iff
for every distinct prime p | n one has p | (n/p - 1). Let P(n) be the set of
distinct prime divisors of n.

## Claim G12 (reciprocal-sum congruence)

For every composite n >= 4, with
    S(n) = sum_{p in P(n)} n/p,
n is a Giuga number **iff** S(n) == 1 (mod n).

Equivalently, multiplying the standard integrality criterion by n: n is
Giuga iff S(n) = a n + 1 for some integer a >= 1.

## Claim G13 (power and polynomial extension)

If n is a Giuga number, then for every integer k >= 1,
    Q_k(n) = sum_{p in P(n)} (n/p)^k == 1 (mod n).
More generally, for every integer polynomial f with f(0) = 0,
    sum_{p in P(n)} f(n/p) == f(1) (mod n).

**No converse is asserted for k >= 2.** Modulo p the congruence only gives
(n/p)^k == 1, which need not force n/p == 1 when gcd(k, p-1) > 1. G12 is the
k = 1 case, where the converse does hold because the congruence is linear.

Composite hypothesis is essential for G12: a prime p has S(p) = 1, so the
congruence holds trivially while p is not a Giuga number. n = 1 has an empty
sum and is not composite.

## Status before verification

Conjecture / one-line consequence of known results. Novelty expected none
(pending literature reassessment). Both claims are proved in VERIFICATION.md
and checked exactly; see ADVERSARIAL.md for the blind review.
