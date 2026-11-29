# Cycle 17 summary — 2026-11-29

- Candidate: Giuga numbers, even-prime CRT lift (Claim G11). Kept on feasibility
  grounds; all other candidates dropped with reasons in `FEASIBILITY.md`.
- Result: proved, for an even Giuga n and odd prime p | n,
  n ≡ p + (2−p)p² (mod 4p²); elementary two-step CRT proof from the definition.
- Exact probes: implication 199999/199999, equivalence 99999/99999, published
  13/13, 12 non-vacuous fires, Python 3.14.6 int only, 0 failures. Two process
  failures recorded (trial-division hang; transcription error caught by exact
  product check, corrected before promotion).
- Literature: Wikipedia oldid 1378676030; component congruences known, combined
  class not separately stated. Novelty none.
- Two independent blind reviews: first 6 rebutted / 2 evidence limits / 1 generality limit / 0 sustained correctness / 1 novelty sustained (already none); second 5 rebutted / 1 evidence limit / 0 sustained correctness / novelty none. Both reviewers independently reproduced the counts; no counterexample up to 10^7. See `ADVERSARIAL.md`.
- Status: correct on stated domain, verified, novelty none. No submission,
  preprint or public release.
