# Cycle 18 feasibility ledger (2026-11-29)

Ranking rule (standing): prefer short self-contained proofs, small finite
computations, standard methods. Skip heavy compute, long formalisation
campaigns and large infrastructure. Log every drop with its reason.

## Advanced

1. **Reciprocal-sum congruence (G12) and its power/polynomial extension (G13).**
   - Two-line CRT proof from the defining congruence plus squarefreeness
     (already proved as G1 in cycle 07).
   - Exact predicates over [2, 200000] and all 13 published Giuga numbers;
     trial division is the only factorisation work, same cost as cycles 07-17.
   - Literature check shows G12 is the known arithmetic-derivative
     reformulation; classified novelty none. Kept for correctness record,
     not for novelty.

## Dropped on feasibility grounds

2. **Classification of five-prime Giuga numbers.** Already dropped in cycle
   10; the integrality equation for k=5 is a three-variable Diophantine
   problem needing non-short case analysis. Not attempted as a claim.
3. **Existence/nonexistence of an odd Giuga number.** Open; available attacks
   need analytic/sieve bounds far beyond a short proof. The lab only has the
   conditional bound G5 (odd needs at least 9 primes; literature says 14).
4. **Whether the integer a in S(n) = an + 1 is always 1.** Wikipedia records
   that all *known* Giuga numbers satisfy sum 1/p - prod 1/p = 1, but does
   not state this is proved for every Giuga number. Treated as open; not a
   short exercise. No claim made.
5. **Giuga intersection Carmichael.** Listed as unsolved on the standard
   source; no short characterisation identified. Skipped, not refuted.
6. **Infinitude of Giuga numbers.** Open; skipped.
7. **Extend the divisor-based Erdos-Straus exact check past 20000.** Roughly
   25x cycle-04 cost at 100000 (heavy compute), and no new short identity
   identified. Skipped again, as in cycle 10.
8. **Lean/formal proof of any G-claim.** A long formalisation campaign;
   excluded by policy.

No heavy computation, formalisation campaign or large infrastructure was
used. The single committed failure this cycle was a domain bug in a probe,
recorded in `exact_probe_equivalence_FIRST_RUN_FAILED.txt` and fixed before
promotion.
