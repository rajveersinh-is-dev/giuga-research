# Cycle 14 — Giuga prime-congruence criterion

Run date: 2026-11-29 (UTC). Claim G8. Short proof plus six exact finite checks.
This re-derives a known equivalent formulation of the definition; no priority
claim, no peer review, no publication.

## Claim G8 (proved)

For composite n, n is a Giuga number iff n ≡ p (mod p²) for every prime p | n;
equivalently p² | (n − p) for every p | n.

## Proof

Fix a prime p | n and write m = n/p, an integer.

- Forward: the Giuga condition at p says p | (m − 1), so m = 1 + tp for some
  integer t. Then n = pm = p(1 + tp) = p + tp², hence n ≡ p (mod p²).
- Reverse: if n = p + tp² then m = n/p = 1 + tp, so m − 1 = tp and p | (m − 1).
  Since this holds for every p | n and n is composite by hypothesis, n is Giuga.

Both directions use only integer algebra; no squarefreeness is assumed in the
proof. (Squarefreeness is a consequence, G1, but is not needed here.)

### Corollaries

- C1: if 2 | n then n = 2 + 4t, so n ≡ 2 (mod 4) and v2(n) = 1.
- C2: if 3 | n then n = 3 + 9t, so n ≡ 3 (mod 9).
- C3: if 6 | n, C1 gives n ≡ 2 (mod 4) and C2 gives n ≡ 3 (mod 9); since
  gcd(4, 9) = 1 the Chinese remainder theorem gives the unique class
  n ≡ 30 (mod 36).
- Size remark: n composite and p | n imply m = n/p ≥ 2, and m = 1 + tp forces
  t ≥ 1, so n = p + tp² ≥ p² + p > p². This holds for every prime factor p,
  whereas G6 (cycle 12) stated it only for the largest P.

## Exact checks

Predicates in `scripts/giuga_prime_congruence_predicate.py`; Python int only,
no floating point in the decision path, no external factorisation library
(exact trial division reused from `scripts/giuga_predicates.py`).

Check 1 — congruence implication on n = 2..200000, step 1:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_prime_congruence_predicate.py congruence_implication 2 200000

Full output `exact_probe_congruence.json`:

    {"end":200000,"failed":0,"first_failures":[],"passed":199999,
     "predicate":"congruence_implication","start":2,"step":1,"tested":199999}

For non-Giuga n the predicate returns a vacuous pass. Within the range the
Giuga numbers 30, 858, 1722 and 66198 are tested non-vacuously.

Check 2 — criterion equivalence on squarefree composite n = 4..200000:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_prime_congruence_predicate.py criterion_equivalence 4 200000

Full output `exact_probe_criterion.json`:

    {"end":200000,"failed":0,"first_failures":[],"passed":199997,
     "predicate":"criterion_equivalence","start":4,"step":1,"tested":199997}

This checks both directions, not just the implication; n outside the
squarefree-composite domain return a vacuous pass.

Check 3 — even two-adic corollary on n = 2..200000:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_prime_congruence_predicate.py even_two_adic_implication 2 200000

Full output `exact_probe_two_adic.json`:

    {"end":200000,"failed":0,"first_failures":[],"passed":199999,
     "predicate":"even_two_adic_implication","start":2,"step":1,"tested":199999}

Check 4 — three-adic corollary on n = 2..200000:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_prime_congruence_predicate.py three_adic_implication 2 200000

Full output `exact_probe_three_adic.json`:

    {"end":200000,"failed":0,"first_failures":[],"passed":199999,
     "predicate":"three_adic_implication","start":2,"step":1,"tested":199999}

Check 5 — size remark on n = 2..200000:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_prime_congruence_predicate.py size_all_primes_implication 2 200000

Full output `exact_probe_size.json`:

    {"end":200000,"failed":0,"first_failures":[],"passed":199999,
     "predicate":"size_all_primes_implication","start":2,"step":1,"tested":199999}

Check 6 — five published Giuga numbers, k = 0..4:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_prime_congruence_predicate.py known_giuga_congruence 0 4

Full output `exact_probe_known.json`:

    {"end":4,"failed":0,"first_failures":[],"passed":5,
     "predicate":"known_giuga_congruence","start":0,"step":1,"tested":5}

Exact details (printed by `python scripts/giuga_prime_congruence_predicate.py`):

    n=30          p^2|n-p for all p; n%4=2 n%9=3 n%36=30
    n=858         p^2|n-p for all p; n%4=2 n%9=3 n%36=30
    n=1722        p^2|n-p for all p; n%4=2 n%9=3 n%36=30
    n=66198       p^2|n-p for all p; n%4=2 n%9=3 n%36=30
    n=2214408306  p^2|n-p for all p; n%4=2 n%9=3 n%36=30

Domain justification: 200000 is a cheap finite cutoff containing four of the
published Giuga numbers, so checks 1, 3, 4 and 5 are non-vacuous; check 2
tests the equivalence on every squarefree composite in range; check 6 reaches
the fifth published value (2.2e9) with exact integers. No bound is a universal
proof — the two lines above are. Environment and library versions in
`VERIFICATION_ENV.txt`. No failed run occurred this cycle and no domain was
narrowed after seeing a failure.

## Literature reassessment and novelty

Direct page fetch of Wikipedia, "Giuga number" (accessed 2026-11-29;
oldid 1378676030, page last edited 2026-10-05):
https://en.wikipedia.org/wiki/Giuga_number

The lead sentence states the definition as: "a composite number n such that
for each of its distinct prime factors p_i we have p_i | (n/p_i − 1), or
equivalently such that for each of its distinct prime factors p_i we have
p_i² | (n − p_i)." Thus G8 is not a new characterization: it is the
equivalent form printed in the reference page itself, with a one-line
derivation. The Properties section repeats squarefreeness and semiprime
exclusion; the Definitions section records the equivalent reciprocal-sum and
arithmetic-derivative forms (Grau and Oller-Marcén: n' = an + 1 for some
a > 0). Primary papers (Borwein et al. 1996; Balzarotti & Lava 2010) were not
read.

Novelty classification: **none.** This cycle re-derives and exactly checks a
known equivalent formulation of the definition. No priority claim.

## Adversarial review

A blind subagent was given only the claim, definition, domain and recorded
output, with no proof reasoning. Its objections and outcomes are recorded in
`ADVERSARIAL.md`. Finite checks establish no universal claim; the algebra does.

## Honest limits

- The two-line algebra, not the finite checks, establishes the universal claim.
- Finite probes cover only n ≤ 200000 and the first five published Giuga
  numbers; they are corroboration, not proof.
- The equivalence adds no discriminating power: it is the definition rewritten,
  so it cannot by itself advance the open Giuga questions.
- No formalisation, peer review, submission, preprint or public release.
- Literature check is a secondary encyclopedia page; cited research papers
  were not read.
- Giuga's conjecture, infinitude, odd-Giuga existence and Giuga ∩ Carmichael
  remain open and untouched.

## Feasibility notes

Candidates dropped this cycle are recorded in `FEASIBILITY.md`.
