# Cycle 13 — claim

Run date: 2026-11-29 (UTC).

## Claim G7

Every Giuga number n is abundant: if n is composite and p | (n/p - 1)
for every distinct prime divisor p of n, then sigma(n) > 2n, where sigma
is the sum-of-divisors function. Equivalently sigma(n) >= 2n + 1.

Two immediate corollaries: no Giuga number is perfect or deficient.

## Ingredients (all previously established in this lab or elementary)

- G1 (cycle 07): a Giuga number is squarefree.
- Lemma I (cycles 09 and 11): for a Giuga number n,
  S(n) = sum_{p|n} 1/p - 1/n is a positive integer, so S(n) >= 1.
  For squarefree n, 1/n = prod_{p|n} 1/p, so S(n) = sum 1/p - prod 1/p.
  Wikipedia's definition section states exactly this characterization.
- Elementary inequality: for nonnegative reals a_1,...,a_k,
  prod_i (1 + a_i) >= 1 + sum_i a_i (induction on k).

## Status before review

Proved by a short argument (see VERIFICATION.md) and exactly probed on a
finite domain. Novelty expected to be none: an elementary consequence of
Lemma I. Awaiting independent blind adversarial review before promotion.
