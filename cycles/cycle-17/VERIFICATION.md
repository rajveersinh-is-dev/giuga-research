# Verification record — cycle 17, Claim G11

## Claim and domain

Let n be an even Giuga number (composite, p | (n/p − 1) for every prime p | n)
and p an odd prime divisor of n. Then

    n == p + (2 − p) p²   (mod 4p²),   equivalently   n/p == 1 + (2 − p) p  (mod 4p).

Finite-probe domains:
- implication: every integer 2 <= n <= 200000 (non-vacuous only for even Giuga n);
- equivalence: every even composite 4 <= n <= 200000, step 2 (99999 points);
- published values: all 13 listed Giuga numbers k = 0..12, each with its printed
  factorisation verified by exact integer product.

No floating point appears in any decision path. Domain size is the standing lab
budget for bounded trial division; it contains the first four Giuga numbers and
12 antecedent fires, so the implication is not vacuous.

## Proof (short, self-contained)

Let n be an even Giuga number and p an odd prime divisor.

1. At p = 2, the defining congruence reads 2 | (n/2 − 1), so n/2 is odd and
   n ≡ 2 (mod 4). This uses only the definition, not any earlier lemma.
2. At p, write n = p·m with m = n/p. The defining congruence p | (m − 1) gives
   m = 1 + a p with a integer, hence n = p + a p², i.e. n ≡ p (mod p²).
3. Since p is odd, gcd(4, p²) = 1, so steps 1 and 2 determine n modulo 4p².
   Reduce n = p + a p² modulo 4: for odd p, p² ≡ 1 (mod 4), so p + a ≡ 2
   (mod 4), giving a ≡ 2 − p (mod 4). Substitution yields
   n ≡ p + (2 − p) p² (mod 4p²). ∎

Equivalence (checked by the second predicate): for even composite n, the
conjunction "n ≡ 2 (mod 4) and n ≡ p + (2−p)p² (mod 4p²) at every odd prime p | n"
is equivalent to n being Giuga. Forward is the proof above; conversely, reducing
the class mod p² gives n ≡ p (mod p²), hence p | (n/p − 1) for odd p, and the
mod-4 condition gives the same at p = 2. The congruences themselves force
squarefreeness at odd p: if p² | n then n ≡ 0 (mod p²) contradicts n ≡ p
(mod p²) because 0 < p < p². No separate squarefreeness hypothesis is needed.

Scope: p must be odd. At p = 2 the formula would give n ≡ 2 (mod 16), which is
false in general (30 ≡ 14 (mod 16)); the correct p = 2 statement is only
n ≡ 2 (mod 4). Odd n are outside the claim because the mod-4 lift needs step 1;
existence of an odd Giuga number is open, so this is an honest restriction, not
a gap filled by the proof.

## Exact computation

Predicate file: `scripts/giuga_even_prime_crt_predicate.py` (Python int only;
exact trial division for the bounded range, printed exact factorisations for the
large published values).
Harness: `.agents/skills/exact-verification/scripts/exact_probe.py`.

Commands and full outputs (saved as `exact_probe_implication.json`,
`exact_probe_equivalence.json`, `exact_probe_published.json`):

```
python .agents/skills/exact-verification/scripts/exact_probe.py scripts/giuga_even_prime_crt_predicate.py even_prime_crt_implication 2 200000
{"end": 200000, "failed": 0, "first_failures": [], "passed": 199999, "predicate": "even_prime_crt_implication", "start": 2, "step": 1, "tested": 199999}

python .agents/skills/exact-verification/scripts/exact_probe.py scripts/giuga_even_prime_crt_predicate.py even_crt_equivalence 4 200000 --step 2
{"end": 200000, "failed": 0, "first_failures": [], "passed": 99999, "predicate": "even_crt_equivalence", "start": 4, "step": 2, "tested": 99999}

python .agents/skills/exact-verification/scripts/exact_probe.py scripts/giuga_even_prime_crt_predicate.py published_even_prime_crt 0 12
{"end": 12, "failed": 0, "first_failures": [], "passed": 13, "predicate": "published_even_prime_crt", "start": 0, "step": 1, "tested": 13}
```

Environment: Python 3.14.6 (C:/Python314/python.exe), stdlib `int` only;
SymPy 1.14.0 installed but not used in the decision path. Full environment in
`VERIFICATION_ENV.txt`.

Non-vacuity (`probe_details.py`, output `exact_probe_details.txt`):
50,000 even n in range have n ≡ 2 (mod 4); even Giuga numbers in [2,200000] are
30, 858, 1722, 66198; there are 12 (n, odd p) antecedent fires, including
p = 3 at all four and p = 5 at 30. Every fire matched its CRT residue: e.g.
p=3 → 30 mod 36, p=5 → 30 mod 100, p=7 → 154 mod 196, p=41 → 1722 mod 6724.
No even composite in the range satisfied the CRT class while failing to be Giuga.
All 13 published values passed, including the 97-digit 13th term.

Reproduction (2026-11-29, 08:33 UTC, same harness and predicate): all three probes were rerun and returned identical summary lines — implication 199999/199999, equivalence 99999/99999, published 13/13, 0 failures each. No arithmetic result changed.

Failed runs (recorded, not hidden):
1. The first published-value probe used trial division on the largest value and
   did not finish within 120 s; it was killed and the predicate was changed to
   check the printed factorisation directly. No arithmetic result was produced
   by that run.
2. A transcription error in the 13th published value was caught by the exact
   product check (`printed factorization mismatch for k=12`). The value was
   corrected to the exact product of the printed factors and the probe rerun
   from scratch, passing 13/13. No claim was promoted before the correction.

Finite checks are evidence, never a universal proof; the short proof above
establishes the claim for every even Giuga number and every odd prime divisor.

## Literature reassessment

Wikipedia, "Giuga number", oldid 1378676030, accessed 2026-11-29. Its Properties
section states separately that prime factors are distinct, that for each p | n,
p² | (n − p) (Definitions), and, in the list/known values, that all known Giuga
numbers are even; the p = 2 instance gives n ≡ 2 (mod 4), stated in this lab's
cycle 14. The combined class modulo 4p² is not stated there. Novelty: none — it
is an elementary CRT combination of congruences already in the literature.
Primary papers (Borwein et al. 1996; Balzarotti & Lava 2010) were not read.

Independent verification (blind referee, `ADVERSARIAL.md`): separate exact code
reproduced both range predicates with 0 failures and extended the check to even
composites up to 5,000,000 (2,499,999 points), again 0 failures; rechecked all 13
published values, the corollaries and the reverse equivalence direction. Zero
sustained objections against correctness; one sustained novelty objection,
accepted. The reviewer independently derived the same CRT class.

## Status

Correct on the stated domain by a short self-contained proof; supported by exact
finite probes and blind review (`ADVERSARIAL.md`). Novelty none. No formalisation,
no peer review, no submission, no preprint, no public release. Conjecture status
of Giuga numbers unchanged: open.
