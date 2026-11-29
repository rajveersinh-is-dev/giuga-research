# Verification record — cycle 16, Claim G10

## Claim and domain

For a composite integer n with Euler totient φ(n),

    S(n) = Σ_{i=1}^{n−1} i^φ(n)  ≡  −1  (mod n)

iff n is a Giuga number (n composite and p | (n/p − 1) for every prime p | n).

Finite-probe domain: all integers n with 2 ≤ n ≤ 2000; non-composite n (n < 4 or prime) are out of domain and pass trivially. Inside the domain the check is the full iff, so a failure in either direction is recorded. 1696 composites lie in the range. No floating point appears in any decision path.

## Proof (short, self-contained)

Let n be composite, φ = φ(n), S = Σ_{i=1}^{n−1} i^φ, and p any prime divisor of n.

1. Because φ(n) = Π_{q|n} q^{e_q−1}(q−1), the factor p−1 divides φ.
2. If p ∤ i, Fermat gives i^{p−1} ≡ 1 (mod p), hence i^φ ≡ 1 (mod p). If p | i, then i^φ ≡ 0 (mod p).
3. Among i = 1,…,n−1 the multiples of p number n/p − 1 (the multiples in 1,…,n are p, 2p, …, n, and n itself is excluded). Hence #{i : p ∤ i} = (n−1) − (n/p−1) = n − n/p.
4. Therefore S ≡ n − n/p ≡ −n/p (mod p), using p | n.

(⇒) If n is Giuga then p | (n/p − 1), i.e. n/p ≡ 1 (mod p), so S ≡ −1 (mod p) for every p | n. A Giuga composite is squarefree: if p² | n then n/p ≡ 0 (mod p), contradicting n/p ≡ 1 (mod p). With n = rad(n), the Chinese remainder theorem lifts S ≡ −1 (mod p) for all p | n to S ≡ −1 (mod n).

(⇐) If S ≡ −1 (mod n), then S ≡ −1 (mod p) for every p | n, and step 4 gives −n/p ≡ −1 (mod p), so n/p ≡ 1 (mod p) for every p | n. Thus n is composite and satisfies the Giuga congruences, i.e. n is a Giuga number.

The composite hypothesis is essential: for prime n = p, Fermat gives S ≡ p−1 ≡ −1 (mod p), while p is not Giuga. n = 1 is out of domain. ∎

## Exact computation

Predicate file: `scripts/giuga_power_sum_predicate.py` (Python int only; exact trial division and `pow(i, phi, n)` modular exponentiation).
Harness: `.agents/skills/exact-verification/scripts/exact_probe.py`.

Commands and full outputs (also saved as `exact_probe_power_sum.json` and `exact_probe_forward.json`):

```
python .agents/skills/exact-verification/scripts/exact_probe.py scripts/giuga_power_sum_predicate.py power_sum_congruence 2 2000
{"end": 2000, "failed": 0, "first_failures": [], "passed": 1999, "predicate": "power_sum_congruence", "start": 2, "step": 1, "tested": 1999}

python .agents/skills/exact-verification/scripts/exact_probe.py scripts/giuga_power_sum_predicate.py power_sum_forward 2 2000
{"end": 2000, "failed": 0, "first_failures": [], "passed": 1999, "predicate": "power_sum_forward", "start": 2, "step": 1, "tested": 1999}
```

Supplementary extended run (same predicate, output `exact_probe_power_sum_5000.json`):

```
python .agents/skills/exact-verification/scripts/exact_probe.py scripts/giuga_power_sum_predicate.py power_sum_congruence 2 5000
{"end": 5000, "failed": 0, "first_failures": [], "passed": 4999, "predicate": "power_sum_congruence", "start": 2, "step": 1, "tested": 4999}
```

Environment: Python 3.14.6 (C:/Python314/python.exe); SymPy 1.14.0 installed but not used in the decision path; `int` only; no float. Library version and command recorded in `VERIFICATION_ENV.txt`.

Non-vacuity (`probe_details.py`, output `exact_probe_details.json`): 1696 composites in [2,2000]; Giuga numbers 30, 858, 1722; congruence holders exactly the same three; forward-direction failures 0; converse-direction failures 0. Spot residues: 30 → S=29 = n−1; 858 → 857; 1722 → 1721; non-Giuga 4 → 2, 60 → 58. The five published Giuga numbers 30, 858, 1722, 66198, 2214408306 were rechecked exactly for squarefreeness, the Giuga congruences and p² | (n−p) (all pass), but direct S(n) summation for n ≥ 66198 is O(n) `pow` calls and was not attempted. No failed arithmetic run this cycle.

Independent verification (blind referee, `ADVERSARIAL.md`): separate exact implementations reproduced the range results and extended the check to n = 50000 with 0 failures, including the fourth Giuga number 66198 (S ≡ 66197). The referee also supplied a sharper proof via Euler's theorem modulo p^a, removing the separate squarefreeness step. Zero sustained objections against correctness.

Finite checks are evidence, never a universal proof; the short proof above establishes the claim for all composite n.

## Literature reassessment

Wikipedia, "Giuga number", oldid 1378676030, accessed 2026-11-29: under Definitions it states verbatim that a composite n is Giuga iff Σ_{i=1}^{n−1} i^{φ(n)} ≡ −1 (mod n). Novelty: none. It attributes the characterization to Giuga; the related Agoh and Grau–Oller-Marcén characterizations involve Bernoulli numbers or the arithmetic derivative and are not used here. Primary papers (Borwein et al. 1996; Balzarotti & Lava 2010) were not read.

## Status

correct, verified by exact computation and blind review (see `ADVERSARIAL.md`); novelty none; no publication, submission or public release.
