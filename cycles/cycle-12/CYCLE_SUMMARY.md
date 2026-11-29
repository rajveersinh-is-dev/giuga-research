# Cycle 12 summary

Date: 2026-11-29 (UTC). Candidate: Giuga (secondary). Erdős–Straus not
advanced (feasibility skip recorded in `FEASIBILITY.md`); all Erdős–Straus work
stays in the single repo `rajveersinh-is-dev/erdos-straus-research`.

Result: Claim G6 proved. If n is a Giuga number and P its largest prime
factor, then P^2 < n; writing M = n/P, M ≡ 1 (mod P) and M > P, so
n = tP^2 + P with t >= 1. One-paragraph proof from the defining congruence.
Contains the no-semiprime lemma as its Ω = 2 case. Novelty: none.

Verification: exact integer predicate `scripts/giuga_largest_prime_predicate.py`,
Python 3.14.6, no floating point; implication on n = 2..200000 (199,999
points, 0 failures) and the first five listed Giuga numbers (5/5, 0 failures).
No failed run this cycle. Full output in `exact_probe_*.json`; environment in
`VERIFICATION_ENV.txt`.

Review: blind subagent, no proof reasoning supplied. Eight objections, zero
sustained correctness; two wording corrections and one evidence-scope caveat
resolved; known-result status confirmed as textbook-level. See
`ADVERSARIAL.md`.

Status: `mathematically verified / novelty none`. Conjecture status unchanged;
Giuga's conjecture, infinitude, odd-Giuga existence and Giuga ∩ Carmichael
remain open. No formalisation, peer review, submission, preprint or public
release.

Repo: https://github.com/rajveersinh-is-dev/giuga-largest-prime-bound-20261129T0750Z
(private). Commit scope: this cycle's findings plus an INDEX.md snapshot.
