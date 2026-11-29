# Cycle 13 — manuscript note (research in progress)

## Abundance of Giuga numbers

Let n be a Giuga number and let p_1, ..., p_k be its distinct prime divisors.
By G1 the number n is squarefree, so n = p_1 ... p_k and

    sigma(n)/n = prod_{i=1}^k (1 + 1/p_i).

By Lemma I (cycles 09, 11), S = sum_i 1/p_i - 1/n is a positive integer, so
sum_i 1/p_i >= 1 + 1/n > 1. For nonnegative a_i, prod_i (1 + a_i) >=
1 + sum_i a_i. With a_i = 1/p_i,

    sigma(n)/n >= 1 + sum_i 1/p_i >= 2 + 1/n > 2.

Hence sigma(n) > 2n, and since both sides are integers, sigma(n) >= 2n + 1.
No Giuga number is perfect or deficient.

For the published Giuga numbers the stronger identity S = 1 holds, giving the
exact ratios sigma(n)/n = 12/5, 336/143, 96/41, 25920/11033 and
110592/47057 for n = 30, 858, 1722, 66198 and 2214408306, respectively.

## Status

Mathematically verified by a short proof; novelty none (elementary corollary
of the standard characterization). No formalisation, no peer review, no
submission, no preprint, no public release. Finite checks in VERIFICATION.md
are corroboration, not the proof.

## Honest limits

- The universal claim rests on the proof, not on the finite probes.
- No claim about odd Giuga numbers beyond G5, and no claim about infinitude.
- No priority claim; primary literature not read.
