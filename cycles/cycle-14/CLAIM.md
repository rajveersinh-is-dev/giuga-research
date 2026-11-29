# Cycle 14 — claim

Run date: 2026-11-29 (UTC).

## Claim G8

For a composite integer n, the following are equivalent:

1. n is a Giuga number: for every distinct prime p | n, p divides (n/p − 1);
2. for every prime p | n, n ≡ p (mod p²), equivalently p² | (n − p).

Corollaries:

- C1: if n is even and Giuga then n ≡ 2 (mod 4), i.e. v2(n) = 1.
- C2: if 3 | n and n is Giuga then n ≡ 3 (mod 9).
- C3: if 6 | n and n is Giuga then n ≡ 30 (mod 36) (Chinese remainder theorem
  applied to C1 and C2).
- Size remark: n = p + tp² with t ≥ 1 gives n > p² for every prime p | n,
  strengthening G6 (cycle 12), which covered only the largest prime factor.

## Status before review

Both implications are one-line algebraic rearrangements of the definition.
Exactly probed on n = 2..200000 and on the five published Giuga numbers.
Novelty: none. In fact the equivalence is stated verbatim in the lead of the
Wikipedia "Giuga number" article (accessed 2026-11-29): "p_i | (n/p_i − 1),
or equivalently ... p_i² | (n − p_i)". This cycle re-derives and checks a known
equivalent formulation of the definition; it makes no priority claim.
Awaiting blind adversarial review before promotion.
