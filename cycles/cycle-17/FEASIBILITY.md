# Cycle 17 — feasibility decisions

Date: 2026-11-29. Policy: short self-contained proofs, small finite computations,
standard methods; skip heavy compute, long formalisation campaigns and large
infrastructure. Every candidate considered this cycle is recorded.

| Candidate | Decision | Feasibility reason |
|---|---|---|
| Even-Giuga parity-lifted prime congruence `n == p + (2-p)p^2 (mod 4p^2)` | KEEP (advanced) | Two-line CRT combination of the already-proved `n == 2 (mod 4)` and `n == p (mod p^2)`; exact check is bounded trial division over n <= 200000 plus exact product checks on the 13 published values. Lab-new statement, but elementary; novelty expected none. |
| Giuga ∩ Carmichael existence | DROP | Explicitly listed as an unsolved problem on Wikipedia "Giuga number" (oldid 1378676030); no short self-contained method. |
| Odd Giuga existence / `3 | n` for every Giuga | DROP | Open; standing cycle-16 decision. |
| Giuga: five-prime classification | DROP | k=5 integrality equation needs three-variable Diophantine case analysis, not a short proof (standing cycle-10 decision). |
| Giuga: `A = sum 1/p - 1/n == 1` for all Giuga | DROP | Open; equivalent to the stronger conjectured form of the Giuga characterization; Wikipedia says only all *known* Giuga numbers satisfy it. |
| Erdos–Straus: extend exact check beyond 20000 | DROP | Roughly 25x the cycle-04 cost; heavy compute by the standing cycle-10 decision. No new result claimed. |
| Erdos–Straus: new non-classical identity family | DROP | Cycles 03, 05 and 06 exhausted the small families; none found since. Not refuted, just no doable small case identified. |
| Agoh–Giuga Bernoulli congruence | DROP for this cycle | Needs Bernoulli-number machinery/finite enumeration of irregular cases; not short self-contained. Literature characterization only. |

Status of the kept candidate before verification: exploratory. Novelty expectation:
none (elementary CRT corollary of two known congruences), to be reassessed after
the literature check.
