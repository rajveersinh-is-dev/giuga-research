# Cycle 11 summary

Run date: 2026-11-29 (UTC). Candidate: Giuga (secondary). Erdős–Straus not
advanced this cycle (see `FEASIBILITY.md`).

- Advanced: Claim G5 — every Giuga number with at most 8 distinct prime
  factors is even; equivalently an odd Giuga number has at least 9 distinct
  prime factors. Short proof: Giuga implies squarefree (G1) and makes
  S = sum 1/p - 1/n a positive integer (Lemma I), so sum 1/p > 1; if n is odd
  with k <= 8 distinct primes, its reciprocal sum is at most that of the 8
  smallest odd primes, 111429982/111546435 < 1. Contradiction.
- Exact checks (Python 3.14.6, int and Fraction only): extremal inequality
  k=1..10, 10/10 passed; odd n=3..200000 step 2, 99999/99999 passed; all
  subsets of size <= 8 from the first 12 odd primes, 3797 in-domain points,
  0 failures (one harness input error recorded and fixed).
- Literature: Wikipedia "Giuga number" (accessed 2026-11-29) states all known
  Giuga numbers are even and an odd one, if it exists, needs at least 14
  primes. Our method reaches only 9; novelty none. Primary papers not read.
- Adversarial review: see `ADVERSARIAL.md`.
- Status: mathematically verified / novelty none. No peer review,
  formalisation, submission, preprint or public release.
- Repo: private `rajveersinh-is-dev/odd-giuga-eight-primes-20261129T0743Z`.
