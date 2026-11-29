# Cycle 13 — blind adversarial review

Run date: 2026-11-29 (UTC). A fresh general-purpose subagent was given only
the claim (G7), the definition of a Giuga number, the finite-test domain, and
the three recorded exact-probe outputs. It was NOT given the primary proof
reasoning, and was asked to attack the claim, compute sigma independently by
direct divisor enumeration, check domain/boundary handling, find evidence
gaps, and assess novelty. Its verdict: **correct**, **novelty none**.

## Independent recomputation by the referee

- Giuga numbers in [2, 200000] found by direct enumeration: 30, 858, 1722,
  66198. Sigma by direct divisor enumeration: 72, 2016, 4032, 155520 — all
  match the lab's recorded values and all exceed 2n.
- n = 2,214,408,306: sigma = 5,204,238,336, matching the lab's value and
  exceeding 2n by 775,421,724.
- Boundaries 1, 2, 3, 4 correctly non-Giuga; primes, prime powers (4, 8, 9,
  16) and non-squarefree composites (12, 36) correctly excluded.
- sum 1/p - 1/n = 1 exactly for all four in-range Giuga numbers; the squarefree
  product for sigma matches the direct divisor sum.

No counterexample found and no arithmetic disagreement.

## Objections and outcomes

1. **Finite enumeration cannot prove a universal statement.** *(evidence
   scope)* Of 199,999 passes only 4 are non-vacuous; 199,995 are non-Giuga.
   **Outcome: accepted as a limit.** The universal claim rests on the proof in
   VERIFICATION.md, not on the range scan. This is the standard finite-versus-
   universal caveat and was already stated in the lab's honest limits.

2. **G1 (squarefree) and Lemma I (integrality) were supplied as candidate
   facts, not established by the recorded output.** *(correctness of the
   inference)* **Outcome: sustained on presentation; resolved.** The referee
   supplied the one-line derivations from the definition (if p^2 | n then
   n/p - 1 ≡ -1 mod p; A = sum(n/p) - 1 is 0 mod each p_i, hence n | A and
   A/n = sum 1/p - 1/n is a positive integer). These derivations were added
   to VERIFICATION.md. They match the lab's cycles 07/09/11 proofs.

3. **The sigma(n) = n prod(1 + 1/p) step is invalid before squarefreeness is
   proved.** *(correctness of proof ordering)* **Outcome: sustained on
   presentation; resolved.** The proof proves G1 in step 1 and only then uses
   multiplicativity; the added derivation makes the ordering explicit.

4. **Strictness of the abundance inequality needs explicit justification.**
   *(correctness of proof wording)* **Outcome: sustained on wording;
   resolved.** Clarified in VERIFICATION.md: prod(1 + a_i) >= 1 + sum a_i is
   used non-strictly; the strict inequality comes from 1/n > 0, giving
   sigma(n)/n >= 2 + 1/n > 2. No dependency on the referee's extra claim that
   the product inequality itself must be strict.

5. **The range test says nothing about the fifth listed number**, which is
   above 200000. *(evidence scope)* **Outcome: accepted as a limit; resolved
   by a separate exact check.** `known_giuga_abundance` covers k = 0..4, and
   the referee independently enumerated the divisors of 2,214,408,306 and
   reproduced sigma = 5,204,238,336.

6. **The result is not novel.** *(novelty)* **Outcome: sustained, correctly.**
   It is an immediate corollary of the standard Giuga criterion
   sum 1/p - 1/n in Z_+ plus multiplicativity of sigma and the elementary
   product inequality. The lab already classified G7 as novelty none; no
   claim of a specific paper stating this exact corollary is made.

## Summary

Six objections: **zero sustained against correctness**; three presentation /
wording gaps resolved by adding the definitional derivations and clarifying
where strictness comes from; two accepted as limits of finite evidence; one
sustained on novelty, already reflected in the status. Verdict: G7 is correct
and elementary; no counterexample found.
