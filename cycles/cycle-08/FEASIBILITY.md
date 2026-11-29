# Cycle 08 — candidate ranking and feasibility decisions

Date: 2026-11-29. Status: lab feasibility judgment, not a literature result.

1. **Giuga numbers — KEEP (secondary), ADVANCED.** Claim G3 (30 is the only
   three-prime Giuga number) has a four-step elementary divisibility proof
   and two cheap exact probes. Fits the standing policy: short self-contained
   proof, small finite computation, standard methods. It extends cycle 07's
   squarefree and semiprime lemmas without heavy compute.
2. **Erdős–Straus — KEEP (primary), NOT ADVANCED.** No further small
   non-classical identity identified; cycles 03/05/06 already proved three
   correct but classical modular families. Recorded as a skip, not a failure.

Dropped at cycle 02 on feasibility grounds, re-confirmed dropped here without
re-evaluation (full reasons in `cycles/cycle-02/FEASIBILITY_LEDGER.md`):
Collatz, odd perfect numbers, twin primes, Birch and Swinnerton-Dyer, P vs
NP, Hodge, Riemann hypothesis, Navier-Stokes. Each needs heavy compute, a
long formalization campaign or large infrastructure, all excluded by the
standing policy. None was re-opened.

Scope decision: elementary divisibility and small exact enumeration only; no
large search for new Giuga numbers, no formalisation, no new
Erdős–Straus repo (all of that work stays in the single consolidated repo).
