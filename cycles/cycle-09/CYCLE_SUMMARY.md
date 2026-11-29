# Cycle 09 summary — at-most-four-prime Giuga classification

Date: 2026-11-29 (UTC). Real stage: `mathematically verified / novelty none`.
Known elementary classification, not peer reviewed, not published.

## Result (manuscript form)

**Claim G4.** The only Giuga numbers with at most four distinct prime
factors are 30 = 2*3*5, 858 = 2*3*11*13 and 1722 = 2*3*7*41.

*Proof.* For squarefree n with prime divisors p_i,
sum 1/p_i - 1/n = (sum n/p_i - 1)/n. For each i the numerator is congruent
to n/p_i - 1 mod p_i, so the fraction is an integer exactly when n satisfies
the Giuga congruences. For k <= 2 the sum is < 1, so no Giuga numbers occur.
For k = 3 or 4 the sum is < 2, so the integer must be 1.

k = 3: bounding forces p = 2 and q = 3; then 5/6 + 5/(6r) = 1 gives r = 5,
n = 30. k = 4: bounding forces p = 2 and q = 3; then
rs - 6r - 6s + 1 = 0, i.e. (r-6)(s-6) = 35, whose factor pairs give
(r,s) = (7,41) and (11,13), hence n = 1722 and n = 858. ∎

## Verification actually performed

- Exact probes (`scripts/giuga_four_prime_predicate.py`, Python `int` and
  `fractions.Fraction`): classification implication on n = 2..200000
  (199,999 points, 0 failures); integrality characterization on squarefree
  2..4-prime n in 2..20000 (19,999 points, 0 failures). Python 3.14.6.
- Blind adversarial review: six objections — four rebutted, one accepted as a limit of finite evidence, one sustained on novelty but rebutted on truth; zero sustained correctness objections. Referee strengthened Lemma I (integrality forces squarefreeness) and independently brute-forced n <= 300000. See `ADVERSARIAL.md`.

## Novelty and limits

Novelty: **none.** Wikipedia states its Giuga list is complete for numbers
with 8 or fewer prime factors and its only entries with at most four primes
are 30, 858 and 1722. Primary research papers were not read; no specific
theorem citation is claimed. The proofs, not the finite checks, establish
the universal statements. No formalisation, submission or public preprint.
Giuga's conjecture, infinitude, odd Giuga numbers and Giuga ∩ Carmichael
remain open. All Erdős–Straus work stays in the single consolidated repo.
