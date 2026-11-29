# Cycle 13 summary

Date: 2026-11-29 (UTC). Candidate: Giuga (secondary). Erdős–Straus not
advanced (feasibility skip recorded in `FEASIBILITY.md`); all Erdős–Straus work
stays in the single repo `rajveersinh-is-dev/erdos-straus-research`.

Result: Claim G7 proved. Every Giuga number n is abundant: sigma(n) > 2n,
equivalently sigma(n) >= 2n + 1. Proof uses squarefreeness (G1), the standard
Giuga characterization sum 1/p - 1/n in Z_+ (Lemma I), and the elementary
inequality prod(1 + a_i) >= 1 + sum a_i. Corollaries: no Giuga number is
perfect or deficient. Novelty: none.

Verification: exact integer/rational predicates in
`scripts/giuga_abundance_predicate.py`, Python 3.14.6, no floating point in
the decision path. Abundance implication on n = 2..200000 (199,999 points, 0
failures); Lemma I re-check on the same range (199,999 points, 0 failures);
first five published Giuga numbers (5/5, 0 failures). No failed run this
cycle. Full output in `exact_probe_*.json`; environment in
`VERIFICATION_ENV.txt`.

Review: blind subagent, no proof reasoning supplied. Six objections — zero
sustained correctness; three presentation/wording gaps resolved by adding the
one-line derivations of G1 and Lemma I and clarifying the source of
strictness; two accepted as limits of finite evidence; one novelty sustained
(already classified none). Referee independently recomputed sigma for all
five published values by direct divisor enumeration, found no counterexample,
verdict correct / novelty none. See `ADVERSARIAL.md`.

Status: `mathematically verified / novelty none`. Conjecture status unchanged;
Giuga's conjecture, infinitude, odd-Giuga existence and Giuga ∩ Carmichael
remain open. No formalisation, peer review, submission, preprint or public
release.

Repo: https://github.com/rajveersinh-is-dev/giuga-abundant-20261129T0756Z
(private). Commit scope: this cycle's findings plus an INDEX.md snapshot.
