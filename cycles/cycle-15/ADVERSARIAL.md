# Blind adversarial review — cycle 15, Claim G9

Reviewer: fresh general subagent given only the claim, the Giuga definition, the domain and the recorded output; no access to the primary proof reasoning. Every objection and outcome is listed.

Independent computation by the reviewer (exact integers, no floats): reproduced 18884 -> **18864** antecedent fires and **64** tight cases in [3,200000], 0 odd Giuga numbers, 0 violations. Extended the sieve to 2,000,000: **202045** antecedent fires, **167** tight cases, 0 violations. Counts match the lab record exactly.

| # | Objection | Outcome |
|---|---|---|
| 1 | Parity step unjustified: is n/p really odd? | Rebutted. n odd implies p and n/p odd; n/p − 1 even, divisible by odd p, so (n/p − 1)/p even and 2p divides n/p − 1. |
| 2 | Hidden squarefreeness assumption. | Rebutted. None used; the hypothesis itself forces p² ∤ n since p | n/p would contradict p | (n/p − 1). Reviewer found 0 cases with p² | n among 202045 fires. |
| 3 | Off-by-one in n ≥ 2p² + p. | Rebutted. n/p = 1 + 2pk with k ≥ 1 because n is composite and n/p > 0; equality is attained (21/3, 55/5, 105/7, 253/11). |
| 4 | n ≡ p (mod 2p²) does not follow. | Rebutted. n = p(1 + 2pk) = p + 2p²k. |
| 5 | Missing case p = 2. | Rebutted. n odd excludes p = 2. |
| 6 | Prime n = p satisfies the congruence but violates the bound. | Rebutted as an objection; compositeness is a necessary hypothesis, correctly stated. |
| 7 | Oddness hides a failure for even n. | Rebutted; oddness is essential and correctly placed. Reviewer gives n = 12, p = 3: cofactor 4, 4 mod 6 = 4 ≠ 1. |
| 8 | Vacuity / quantifier problem: the Giuga-odd probe is vacuous. | Rebutted. The claim is an implication; the antecedent fires 18864 times in range, and the proof is universal. |
| 9 | Computational evidence unreliable. | Rebutted. Exact integer arithmetic, independent reproduction and a 10× range extension agree. |
| 10 | Novelty: already known. | **Sustained, correctly.** Elementary CRT plus oddness is folklore in Giuga-number theory; novelty none was already the lab classification. |
| 11 | Over-reading caution: the bound does not prove no odd Giuga number exists. | Not a defect as stated. Lab does not claim this; absence of odd Giuga numbers in range is a separate computational fact. |

Final verdict: **correct** on the stated domain, hypotheses sharp, no counterexample up to 2·10^6; **novelty none**. Zero sustained objections against correctness; one sustained novelty objection, accepted.
