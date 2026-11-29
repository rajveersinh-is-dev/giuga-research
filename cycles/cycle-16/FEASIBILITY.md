# Cycle 16 — feasibility decisions

Date: 2026-11-29. Policy: short self-contained proofs, small finite computations,
standard methods; skip heavy compute, long formalisation campaigns and large
infrastructure. Every candidate considered this cycle is recorded.

| Candidate | Decision | Feasibility reason |
|---|---|---|
| Giuga power-sum congruence (`sum i^phi(n) == -1 mod n`) | KEEP (advanced) | Two-line proof from Fermat's little theorem plus CRT; exact check is bounded modular exponentiation over n <= 2000 (about 2M `pow` calls, seconds). Stated as a known characterization on Wikipedia, so novelty none, but not previously proved/verified in this lab. |
| Erdos–Straus: extend exact check beyond 20000 | DROP | Roughly 25x the cycle-04 cost; heavy compute by the standing cycle-10 decision. No new result claimed. |
| Erdos–Straus: new non-classical identity family | DROP | Cycles 03, 05 and 06 exhausted the small families; none found since. Not refuted, just no doable small case identified. |
| Giuga: five-prime classification | DROP | The k=5 integrality equation needs three-variable Diophantine case analysis, not a short proof (standing cycle-10 decision). |
| Odd Giuga existence / `3 | n` for all Giuga | DROP | Open problems; no short self-contained method known. Would need literature-scale argument. |
| Giuga ∩ Carmichael | DROP | Explicitly unsolved on Wikipedia; not a short result. |
| Agoh–Giuga Bernoulli congruence `n B_phi(n) == -1 mod n` | DROP for this cycle | Needs Bernoulli-number machinery/finite enumeration of irregular cases; not short self-contained. Literature characterization only. |

Status of the kept candidate before verification: exploratory. Novelty expectation:
none (known characterization), to be reassessed after the literature check.
