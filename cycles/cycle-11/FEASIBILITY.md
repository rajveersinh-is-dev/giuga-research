# Cycle 11 — feasibility ledger

Candidates considered and their disposition. Drops are feasibility skips,
not refutations.

## Advanced

- Giuga parity bound (G5): every Giuga number with at most 8 distinct prime
  factors is even. Advanced: short proof from Lemma I plus one exact rational
  inequality; two small exact probes. Novelty none (weaker than the known
  >= 14 bound).

## Dropped on feasibility grounds

- Strengthening the odd-Giuga bound from >= 9 to the literature's >= 14.
  Dropped: the reciprocal-sum inequality used here has its exact cutoff at 9
  (sum of reciprocals of the first 9 odd primes already exceeds 1), so a
  stronger bound needs additional congruence constraints and a longer case
  analysis. Not a short self-contained proof under the standing policy.
- Five-prime Giuga classification (carried over from cycle 10). Dropped again:
  the integrality equation for k = 5 leads to a three-variable Diophantine
  equation requiring non-short case analysis. Legitimate problem, skipped.
- Extending the Erdos-Straus divisor-based exact check beyond n <= 20000
  (carried over from cycle 10). Dropped: roughly 25x the cycle-04 cost,
  excluded as heavy compute. No new Erdos-Straus result claimed.
- Further Erdos-Straus identities (carried over from cycle 10). Dropped: no
  new small non-classical family identified; skipped, not refuted.

## Erdos-Straus repo rule

No Erdos-Straus finding was produced this cycle, so no commit was made to
`rajveersinh-is-dev/erdos-straus-research` and no new Erdos-Straus repo was
created. The single-repo rule remains in force.
