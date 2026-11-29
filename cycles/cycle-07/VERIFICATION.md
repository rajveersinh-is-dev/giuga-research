# Cycle 07 — two short classical Giuga lemmas

Run date: 2026-11-29 (UTC). Status: `mathematically verified / novelty none`.
The two lemmas have complete short proofs and finite exact checks. They are
classical properties stated on Wikipedia; no new mathematics is claimed.
Giuga's conjecture (composite Giuga iff prime, etc.) is untouched. No
publication, submission, preprint or public release.

## Definition

A composite integer n is a Giuga number iff for every distinct prime p | n,

    p | (n/p - 1)        (equivalently p^2 | (n - p)).

## Claim G1 (proved): a Giuga number is squarefree

Suppose n is Giuga and p^2 | n for some prime p. Put m = n/p. Then p | m,
so m - 1 ≡ -1 (mod p) and p does not divide m - 1. This contradicts the
Giuga condition for p. Hence no prime square divides n. QED

## Claim G2 (proved): no semiprime is a Giuga number

Let n = p*q with primes p <= q, counted with multiplicity.

- If p = q, then p^2 | n, excluded by Claim G1.
- If p < q, apply the Giuga condition at the prime q: n/q - 1 = p - 1.
  Since 1 <= p - 1 < q, the prime q cannot divide p - 1. Contradiction.

Hence a semiprime never satisfies the Giuga condition. QED

The case p = 2 gives p - 1 = 1, which no q > 2 divides; the argument covers
it. No ordering, infinitude or parity claim is made.

## Domain and exact checks

Predicate `scripts/giuga_predicates.py`, Python `int` only; prime
factorisation by exact trial division, no floating point in the decision
path. `is_giuga_condition(n)` returns false for n < 4 and for primes.

Check 1 — implication G1 over n = 2..20000:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_predicates.py giuga_implies_squarefree 2 20000

Full output `exact_probe_squarefree.json`:

    {"end":20000,"failed":0,"first_failures":[],"passed":19999,
     "predicate":"giuga_implies_squarefree","start":2,"step":1,"tested":19999}

Check 2 — implication G2 over n = 2..20000:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_predicates.py giuga_implies_not_semiprime 2 20000

Full output `exact_probe_semiprime.json`:

    {"end":20000,"failed":0,"first_failures":[],"passed":19999,
     "predicate":"giuga_implies_not_semiprime","start":2,"step":1,"tested":19999}

These two implication probes are **non-vacuous** at n = 30, 858 and 1722,
the only integers in [2,20000] satisfying the Giuga condition; 66198 is the
next listed Giuga number and lies outside the bound. For all other n the
antecedent is false, so those points test nothing about the lemma.

Check 3 — first five listed Giuga numbers with their printed factorisations:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_predicates.py giuga_known 0 4

30=[2,3,5], 858=[2,3,11,13], 1722=[2,3,7,41], 66198=[2,3,11,17,59],
2214408306=[2,3,11,23,31,47057]. Full output `exact_probe_known.json`:

    {"end":4,"failed":0,"first_failures":[],"passed":5,
     "predicate":"giuga_known","start":0,"step":1,"tested":5}

Domain justification: 20000 is an arbitrary finite cutoff chosen for cheap
reproducibility, matching earlier cycles' bounds. The proofs, not the
probes, establish the lemmas for every n. n < 2 is outside the domain.

Environment `VERIFICATION_ENV.txt`: Python version recorded there. No
external factorisation library was used; the Giuga predicates use only
Python integers.

## Literature reassessment and novelty

Direct fetch of Wikipedia, "Giuga number" (accessed 2026-11-29):
https://en.wikipedia.org/wiki/Giuga_number

The page states, in its Properties section, that the prime factors of a
Giuga number must be distinct, with the same m - 1 divisibility argument,
and that semiprimes cannot be Giuga numbers, with the same p_1 - 1 < p_2
argument. It lists thirteen known Giuga numbers (first five factorisations
used above), notes all known ones are even, and records the open questions
(infinitude; Giuga ∩ Carmichael). Web search was not used this cycle; the
literature check is one encyclopedia page, not a survey.

Novelty classification: **none.** Both proofs are restatements of textbook
properties recorded on that page. No priority claim, no novelty beyond the
accessed source.

## Honest limits

- Finite checks support the lemmas; the short proofs establish them.
- Giuga's conjecture, infinitude of Giuga numbers, the odd-Giuga question
  and Giuga ∩ Carmichael are untouched and open.
- No formalisation, peer review, submission, preprint or public release.
- The Wikipedia page was fetched directly; full research papers (Borwein
  et al. 1996; Grau–Oller-Marcén) were not read. The literature check is a
  single secondary source, not an independent novelty audit.
