# Cycle 14 — manuscript note (research in progress)

## The p² | (n − p) criterion for Giuga numbers

Let n be composite and let p be a prime divisor. Write m = n/p. Then

    p | (m − 1)   iff   m = 1 + tp for an integer t
                 iff   n = p + tp²
                 iff   p² | (n − p).

Hence n is a Giuga number exactly when p² | (n − p) for every prime p | n.
The equivalence requires no squarefreeness hypothesis and is a direct
restatement of the definition.

Three small corollaries follow at once. An even Giuga number satisfies
n ≡ 2 (mod 4), so v2(n) = 1. If 3 | n then n ≡ 3 (mod 9). If 6 | n then the
Chinese remainder theorem gives n ≡ 30 (mod 36). All five published Giuga
numbers satisfy these congruences.

Finally, n composite forces m ≥ 2, hence t ≥ 1 and n ≥ p² + p > p² for every
prime p | n. This is the largest-prime bound of cycle 12, now valid for every
prime factor.

## Status

Mathematically verified by a two-line algebraic proof; novelty none — the
equivalence is stated verbatim in the lead of the Wikipedia "Giuga number"
article, so this note re-derives and checks a known formulation rather than
reporting a new one. No formalisation, no peer review, no submission, no
preprint, no public release. Finite checks in VERIFICATION.md are
corroboration, not the proof.

## Honest limits

- The universal claim rests on the algebra, not on the finite probes.
- The criterion adds no discriminating power over the definition and cannot
  settle the open Giuga questions.
- No priority claim; primary literature not read.
