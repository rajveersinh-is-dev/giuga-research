# Verification record — cycle 15, Claim G9

## Claim and domain

For odd composite n and prime p | n with p | (n/p − 1): n/p ≡ 1 (mod 2p), n ≡ p (mod 2p²), n ≥ 2p² + p.
Domain of the finite probe: all integers n with 2 ≤ n ≤ 200000; the engine predicate is non-vacuous on the odd composite subset where the antecedent fires. No floating point appears in any decision path.

## Proof (short, self-contained)

Let q = n/p. Because n is odd and p is odd, q is odd, so q ≡ 1 (mod 2). The Giuga congruence at p says p | (q − 1), i.e. q ≡ 1 (mod p). Since gcd(2, p) = 1, the two congruences combine (Chinese remainder theorem, or directly: q − 1 is divisible by the odd number p and by 2, hence by 2p) to give

    q ≡ 1 (mod 2p).

Thus n = p·q ≡ p (mod 2p²). A positive integer congruent to 1 mod 2p is either 1 or at least 2p + 1; q = 1 would force n = p prime, contradicting that n is composite. Hence q ≥ 2p + 1 and n ≥ p(2p + 1) = 2p² + p. ∎

No squarefreeness assumption enters; the proof uses only oddness, compositeness and the congruence at p. Applying it at every prime divisor gives the corollary for odd Giuga numbers, strengthening G6 (n ≥ p² + p) since p > 0.

## Exact computation

Predicate file: `scripts/giuga_odd_cofactor_predicate.py` (Python int only, exact trial division).
Harness: `.agents/skills/exact-verification/scripts/exact_probe.py`.

Commands and full outputs:

```
python .agents/skills/exact-verification/scripts/exact_probe.py scripts/giuga_odd_cofactor_predicate.py odd_cofactor_engine 2 200000
{"end": 200000, "failed": 0, "first_failures": [], "passed": 199999, "predicate": "odd_cofactor_engine", "start": 2, "step": 1, "tested": 199999}

python .agents/skills/exact-verification/scripts/exact_probe.py scripts/giuga_odd_cofactor_predicate.py odd_giuga_cofactor 2 200000
{"end": 200000, "failed": 0, "first_failures": [], "passed": 199999, "predicate": "odd_giuga_cofactor", "start": 2, "step": 1, "tested": 199999}
```

Outputs saved: `exact_probe_engine.json`, `exact_probe_giuga_odd.json`.
Environment: Python 3.14.6; SymPy 1.14.0 installed but not used in the decision path; `int` and exact trial division only; no float.

Non-vacuity detail (`probe_details.py`, output `exact_probe_details.json`): among odd composite n in [3, 200000] the antecedent fires for 18864 values; 64 are tight with n/p = 2p + 1, first cases n = 21 (p = 3), 55 (p = 5), 105 (p = 7), 253 (p = 11), 351 (p = 13). No odd Giuga number exists in the range, so the Giuga-specific implication probe is formally vacuous: the engine probe is the non-vacuous check of the parity/congruence step. The five published Giuga numbers 30, 858, 1722, 66198, 2214408306 were rechecked even, Giuga, and satisfying p² | (n − p) for all p | n.

Failed run recorded: the first attempt to tee probe output into `cycles/cycle-15/` failed because that directory did not yet exist (PowerShell `Out-File` path error); no predicate ran. The directory was created and both probes rerun from scratch, passing. No arithmetic failure occurred.

Finite checks are evidence, never a universal proof; the short proof above establishes the claim for all odd composite n.
