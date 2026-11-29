# Cycle 12 manuscript note — a largest-prime bound for Giuga numbers

Status: internal manuscript note, `mathematically verified / novelty none`
pending the blind adversarial record in `ADVERSARIAL.md`. Not submitted,
not a preprint, not public.

## Result

Let n be a composite integer such that p | (n/p - 1) for every prime p | n
(a Giuga number), and let P be the largest prime divisor of n. Then P^2 < n.

## Proof

Write M = n/P. The defining congruence at P gives P | (M - 1). Since n is
composite, M >= 2, so M - 1 is a positive multiple of P and therefore
M >= P + 1. Multiplying by P gives n >= P^2 + P > P^2. The squarefree
property (standard for Giuga numbers) is not even needed: if P | M then
M - 1 ≡ -1 mod P, contradicting P | (M - 1).

## Remarks

- Under the Giuga hypothesis, M ≡ 1 mod P (definition) and M > P (bound),
  giving n = tP^2 + P for an integer t >= 1; the two are not equivalent in
  general.
- Equality n = P^2 + P occurs when t = 1; among the first five published
  Giuga numbers this happens for 30, 1722 and 2214408306.
- The semiprime exclusion is the Ω = 2 case of this bound: for n = pq with
  p < q one would need p > q, impossible. Both statements are true over ℕ;
  the novelty claim is none, and G6 is not formally stronger as an
  implication — it simply gives quantitative information for Ω >= 3.

## Evidence and scope

Exact integer probes on n = 2..200000 (199999 values, 0 failures) and on the
first five published Giuga numbers (5 values, 0 failures). The proof is the
universal argument; the probes are corroboration. Full record in
`VERIFICATION.md`. The result is an immediate consequence of the definition
and is not claimed as novel.
