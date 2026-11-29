# Cycle 08 summary — uniqueness of the three-prime Giuga number

Date: 2026-11-29 (UTC). Real stage: `mathematically verified / novelty none`.
Known elementary result, not peer reviewed, not published.

## Result (manuscript form)

**Claim G3.** If n = p*q*r with distinct primes p < q < r is a Giuga number,
then (p,q,r) = (2,3,5) and n = 30.

*Proof.* Let k = (pq-1)/r; from r | pq-1 and r > q we get 1 <= k < p < q.
The q-condition gives q | pr-1; multiplying by k gives
k(pr-1) = p^2 q - p - k, so q | p+k; since 0 < p+k < 2q, k = q-p and
r = (pq-1)/(q-p). Multiplying the p-condition by (q-p):
(q-p)(qr-1) = p q^2 - 2q + p, and gcd(q-p,p)=1, so p | 2q, hence p = 2.
Since k = q-p <= p-1, p = 2 gives q = 3, k = 1 and r = 5, so n = 30. ∎
The blind referee supplied this sharper final step.

## Verification actually performed

- Exact integer probes (`scripts/giuga_three_prime_predicate.py`, Python
  `int` only): the implication tested on n = 2..200000 (199,999 points, 0
  failures); the derived pair constraint tested on 10,000 decoded (p,q)
  pairs, 0 failures. Python 3.14.6.
- An initial run failed with `ModuleNotFoundError` because the probe loads
  predicates by file path; fixed by adding the predicate directory to
  `sys.path`, then both probes passed. The failure is recorded in
  `VERIFICATION.md`.
- Symbolic cross-check: SymPy 1.14.0 confirmed the step-3 algebra
  `(q-p)(qr-1) - (p q^2 - 2q + p) = 0`.
- Blind adversarial review: six objections — three rebutted, one sustained against the finite evidence only, two accepted as limits; zero sustained against correctness. The referee sharpened the last proof step and supplied the novelty basis. See `ADVERSARIAL.md`.

## Novelty and limits

Novelty: **none**. Wikipedia states the known Giuga list is complete for
numbers with 8 or fewer prime factors and its only three-factor entry is
30 = 2*3*5 (OEIS A007850); the blind referee fetched that article and drew
this conclusion, downgrading the initial `unresolved` classification.
MathWorld (fetched 2026-11-29) gives the same list. Primary research papers
cited there were not read; no specific theorem citation is claimed.

The proof, not the finite check, establishes the claim. No formalisation, no
submission, no public preprint. Giuga's conjecture, infinitude, odd Giuga
numbers and Giuga ∩ Carmichael remain open. No new Erdős–Straus repo was
created; that work stays in the single consolidated repo.
