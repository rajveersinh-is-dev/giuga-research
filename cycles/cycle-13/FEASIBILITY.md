# Cycle 13 — feasibility decisions

Run date: 2026-11-29 (UTC). Policy: short self-contained proofs, small exact
computations, standard methods; no heavy compute, formalisation campaign or
large infrastructure. This is a lab judgment, not a literature result.

Advanced: **Giuga (secondary)** — Claim G7, abundance of Giuga numbers. The
proof is one paragraph from Lemma I, squarefreeness and the product inequality
prod(1 + a_i) >= 1 + sum a_i; exact checks are cheap.

Dropped this cycle (feasibility skips, not refutations):

- **Erdős–Straus new identity family.** Cycles 03, 05 and 06 exhausted the
  small residue families reachable by a two-line identity; no further small
  non-classical family was found. A broader parameter sweep is compute-heavy
  and excluded. All Erdős–Straus work stays in the single consolidated repo
  `rajveersinh-is-dev/erdos-straus-research`; no new repo.
- **Giuga five-prime classification.** Cycle 10 recorded that k = 5 gives a
  three-variable Diophantine equation needing non-short case analysis. Still
  excluded; 66198 remains a literature fact, not a lab result.
- **Odd-Giuga bound beyond 8 primes.** Cycle 11's reciprocal-sum argument has
  exact cutoff 9; the literature's >= 14 needs deeper congruence constraints,
  not a short proof. Excluded.
- **Giuga ∩ Carmichael, infinitude, odd-Giuga existence.** Open problems with
  no short self-contained route; excluded.
- **Stronger abundance constants (e.g. sigma(n) >= (2 + eps)n uniformly).**
  Not pursued: the known identity sum 1/p - 1/n = 1 makes the margin exactly
  1/n in the squarefree product expansion, so no uniform epsilon follows.

No heavy compute, no formalisation, no infrastructure build was attempted.
