# Cycle 07 summary — two short classical Giuga lemmas

Date: 2026-11-29 (UTC). Real stage: `mathematically verified / novelty none`.
Not new mathematics, not peer reviewed, not published.

## Results (manuscript form)

**Definition.** Composite n is a Giuga number iff p | (n/p − 1) for every
distinct prime p | n; equivalently p² | (n − p).

**Claim G1 (squarefree).** If p² | n and m = n/p, then p | m, so m − 1 ≡ −1
mod p and the condition fails at p. Hence every Giuga number is squarefree. ∎

**Claim G2 (no semiprime).** Let n = pq with primes p ≤ q. If p = q, G1
excludes it. If p < q, the q-condition gives q | (p − 1) with 0 ≤ p − 1 < q,
forcing p = 1, impossible. Hence no semiprime is Giuga. ∎

Both proofs were re-derived independently by a blind referee, which found no
sustained correctness objection.

## Verification actually performed

- Exact integer probes (`scripts/giuga_predicates.py`, Python `int` only,
  trial division): the two universal implications tested on n = 2..20000,
  19,999 points each, zero failures; non-vacuous at 30, 858 and 1722, the only
  Giuga numbers in range. First five listed Giuga numbers checked against
  their printed factorisations, 5/5 passed. Python 3.14.6.
- Blind adversarial review: nine objections — six rebutted, three accepted as
  limits (finite evidence is not proof; predicate code not auditable by the
  referee; known result affects priority, not truth). See `ADVERSARIAL.md`.
- The algebra, not the finite check, establishes the universal claims.

## Novelty and limits

Novelty: **none.** Both properties are stated in Wikipedia's "Giuga number"
Properties section (accessed 2026-11-29), which also lists the first five
values and factorisations used above. Only that secondary source was fetched;
no research paper was read. Giuga's conjecture, infinitude of Giuga numbers,
the odd-Giuga question and Giuga ∩ Carmichael remain open and untouched.

No formalisation, no heavy compute, no long factorisation campaign, no
submission, no public preprint, no public repo.
