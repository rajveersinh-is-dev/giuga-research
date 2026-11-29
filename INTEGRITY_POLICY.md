# Research Integrity Policy

Status: active. Applies to every cycle, subagent, and artifact in this lab.

## Hard prohibitions

- Never fabricate a proof, a lemma, a citation, a literature result, a computation, an experiment, or a verification.
- Never treat finite testing as proof. A computation supports a conjecture; it does not establish a theorem.
- Never hide a failed check. Every failed check is logged with its input and result.
- Never call unverified work peer-reviewed, accepted, published, or novel-with-confidence.
- Never silently weaken a statement to escape a counterexample. Record the counterexample, then revise explicitly.
- Never submit to a journal, post a public preprint, or publish externally without explicit user authorization.
- Never present an unverified claim as verified because a subagent or tool asserted it.

## Evidence rules

- Every literature claim carries a source (URL + access date) or is marked "unverified recollection".
- Every computational claim carries the exact code version, input range, and a reproducible command.
- Every proof attempt is versioned; failed versions are kept, not overwritten.
- Claims are tagged with a status from the fixed vocabulary below.

## Status vocabulary (use exactly)

- `exploratory`
- `conjecture under investigation`
- `proof incomplete`
- `mathematically verified / novelty unresolved`
- `mathematically verified / potentially novel`
- `ready for external expert review`

Only a completed independent proof check plus a completed computation check (and formalization where applicable) permits `mathematically verified / ...`. Nothing in this lab is `ready for external expert review` until all three verification channels are complete or explicitly waived with reason.

## Publication gate

External release requires, in order: (1) proof complete, (2) adversarial check passed or counterexample incorporated, (3) three verification channels resolved, (4) literature reassessment, (5) manuscript, (6) explicit user authorization. Until then: internal artifacts only.

## Failure reporting

A failed search, unavailable source, or inconclusive computation is reported in the cycle log in the same turn it occurs, with impact and the alternate route attempted.
