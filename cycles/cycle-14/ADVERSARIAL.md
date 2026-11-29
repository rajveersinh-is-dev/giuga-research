# Cycle 14 — blind adversarial review

Run date: 2026-11-29 (UTC). A fresh general-purpose subagent was given only
the claim (G8), the definition of a Giuga number, the finite-test domain and
the six recorded exact-probe outputs. It was NOT given the primary proof
reasoning. It was asked to attack the equivalence, recompute the five published
cases independently, search for counterexamples, check the corollaries and
classify novelty. Its verdict: **correct as stated**, **novelty nil**.

## Independent recomputation by the referee

- Algebraic identity verified for every n and prime p | n:
  p | (q − 1) ⟺ q = 1 + kp ⟺ n = p + kp² ⟺ n ≡ p (mod p²) ⟺ p² | (n − p).
  The biconditional needs neither squarefreeness nor compositeness; the
  composite hypothesis is needed only for the corollary about size and to
  exclude the vacuous truth at n = 1 and at primes.
- The five published factorisations were recomputed by independent trial
  division; all 20 prime factors passed both p | (n/p − 1) and
  p² | (n − p), including the large factor 47057 of 2214408306. Zero
  arithmetic disagreements.
- Independent exhaustive search n = 1..1,000,000 by smallest-prime-factor
  factorisation, with no squarefree filter: 921,501 composites; 4 composite
  Giuga numbers (30, 858, 1722, 66198); 4 composites satisfying the congruence
  criterion; **0 disagreements in either direction**; 0 non-squarefree
  composites satisfying either condition; 0 corollary or size failures. The
  78,499 remaining numbers satisfying both literal conditions were n = 1 and
  all primes up to 10^6 — confirming compositeness is the essential hypothesis.
- Explicit boundary cases: 1, 2, 3, 5 vacuous/trivial (non-composite); 4, 8, 9,
  12, 16, 25, 27, 49, 100, 180, 210 fail both; 30 passes both. CRT enumeration
  over r in [0, 36) with r ≡ 2 (mod 4) and r ≡ 3 (mod 9) gives exactly r = 30.

## Objections and outcomes

1. **Squarefreeness is required for the equivalence.** *(correctness)*
   **Rebutted.** The equivalence is an algebraic identity for every p | n;
   moreover the criterion itself forces p² ∤ n. The referee found 0
   non-squarefree composites satisfying either condition.
2. **n = 1 and primes satisfy both literal conditions, breaking the iff.**
   *(domain)* **Accepted as a limit, resolved.** Correct, but the claim is
   explicitly restricted to composite n; the lab's `criterion_equivalence`
   probe also excludes non-composites. Prime powers fail both conditions.
3. **Published factorisations or congruences may be wrong, especially at
   p = 47057.** *(arithmetic)* **Rebutted.** Independent trial division
   reproduced all five factorisations and all 20 local checks passed.
4. **C1/C2 need extra hypotheses such as oddness or squarefreeness.**
   *(corollaries)* **Rebutted.** Immediate from 4 | (n − 2) and 9 | (n − 3);
   no failures in 10^6 values.
5. **The C3 CRT step may be invalid or non-unique.** *(corollaries)*
   **Rebutted.** gcd(4, 9) = 1 and explicit enumeration yields the unique
   class 30 mod 36.
6. **The size remark needs squarefreeness.** *(size remark)* **Rebutted.**
   For composite n, n/p − 1 is a positive multiple of p, so n ≥ p² + p > p²;
   only compositeness is needed, and it is in the hypothesis. Accepted as a
   limit for any phrasing that drops compositeness (primes violate it).
7. **The lab's equivalence probe restricted to squarefree composites and so
   may have hidden a counterexample.** *(evidence scope)* **Rebutted.** The
   referee's search covered all n up to 10^6 with no squarefree filter; the
   restriction is redundant, not concealing.
8. **The claim presents a new criterion.** *(novelty)* **Rebutted as a
   novelty claim.** It is the definition rewritten as n ≡ p (mod p²); C1–C3
   and the size bound are one-to-three-line consequences. Classification:
   known elementary reformulation of the definition, with no content beyond
   it. The referee verified no specific citation and made none.

## Summary

Eight objections: **zero sustained against correctness**; five rebutted; two
accepted as limits and resolved by stating the composite hypothesis explicitly;
one sustained on novelty, correctly (already classified none). The referee
found no counterexample and confirmed the algebraic identity. It also noted
that two of the lab's probes imposed an unnecessary squarefree restriction,
which its own unrestricted search to 10^6 showed to be redundant. Verdict: G8
is correct, elementary and not novel; the finite checks are weaker than the
two-line algebra.
