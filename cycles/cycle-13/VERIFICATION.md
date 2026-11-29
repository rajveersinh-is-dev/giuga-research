# Cycle 13 — abundance of Giuga numbers

Run date: 2026-11-29 (UTC). Claim G7. Short proof plus three exact finite
checks. Elementary consequence of the standard characterization; no priority
claim, no peer review, no publication.

## Claim G7 (proved)

If n is a Giuga number then sigma(n) > 2n, where sigma is the sum-of-divisors
function. Since sigma(n) and n are integers this is equivalent to
sigma(n) >= 2n + 1. Corollaries: no Giuga number is perfect or deficient.

## Proof

Let n be Giuga with distinct prime divisors p_1, ..., p_k.

1. By Claim G1 (cycle 07), n is squarefree, so n = prod_i p_i and
   sigma(n)/n = prod_i (1 + 1/p_i) by multiplicativity of sigma.
2. By Lemma I (cycles 09 and 11), S(n) = sum_i 1/p_i - 1/n is a positive
   integer, hence S(n) >= 1 and sum_i 1/p_i >= 1 + 1/n > 1. (For squarefree
   n, 1/n = prod_i 1/p_i, so this is exactly the characterization
   sum 1/p - prod 1/p in N given on the Wikipedia "Giuga number" page.)
3. For nonnegative reals a_i, prod_i (1 + a_i) >= 1 + sum_i a_i, by induction
   on k: (1 + a_{k+1})(1 + sum_{i<=k} a_i) = 1 + sum_{i<=k+1} a_i
   + a_{k+1} sum_{i<=k} a_i >= 1 + sum_{i<=k+1} a_i.
4. Taking a_i = 1/p_i and combining 1-3:

       sigma(n)/n >= 1 + sum_i 1/p_i >= 2 + 1/n > 2.

   Hence sigma(n) > 2n, and by integrality sigma(n) >= 2n + 1. QED.

### Derivation of the two ingredients from the definition

Added after the blind referee objected that G1 and Lemma I were supplied to it
as candidate facts rather than proved. Both follow in one line each.

- **G1 (squarefree).** If p^2 | n and m = n/p, then p | m, so
  m - 1 ≡ -1 (mod p), contradicting p | (m - 1). Hence n is squarefree.
- **Lemma I (integrality).** Let A = sum_{p|n} (n/p) - 1. Fix a distinct prime
  p_i | n. For j ≠ i, p_i | (n/p_j); by the Giuga condition
  n/p_i ≡ 1 (mod p_i). Hence A ≡ 1 - 1 ≡ 0 (mod p_i). Since n is squarefree,
  n | A, so A/n = sum 1/p - 1/n is an integer. It is positive because
  sum 1/p >= 1/2 + 1/3 + 1/5 = 31/30 > 1 >= 1/n, so A/n >= 1.

The strict final inequality does not require strictness of the product
inequality: prod(1 + a_i) >= 1 + sum a_i is used non-strictly, and the strict
step is simply 1/n > 0, giving sigma(n)/n >= 2 + 1/n > 2.

The proof uses no parity assumption, so it also covers a hypothetical odd
Giuga number. It gives no lower bound on k beyond those already recorded.

## Exact checks

Predicates in `scripts/giuga_abundance_predicate.py`; Python int and
fractions.Fraction only, no floating point in the decision path, no external
factorisation library (exact trial division reused from
`scripts/giuga_predicates.py`).

Check 1 — abundance implication on n = 2..200000, step 1:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_abundance_predicate.py abundance_implication 2 200000

Full output `exact_probe_abundance.json`:

    {"end":200000,"failed":0,"first_failures":[],"passed":199999,
     "predicate":"abundance_implication","start":2,"step":1,"tested":199999}

For non-Giuga n the predicate returns a vacuous pass. Within the range the
Giuga numbers 30, 858, 1722 and 66198 are tested non-vacuously.

Check 2 — Lemma I re-check on n = 2..200000, step 1:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_abundance_predicate.py reciprocal_integer_implication 2 200000

Full output `exact_probe_reciprocal.json`:

    {"end":200000,"failed":0,"first_failures":[],"passed":199999,
     "predicate":"reciprocal_integer_implication","start":2,"step":1,
     "tested":199999}

This verifies exactly that for every Giuga n in range,
sum 1/p - 1/n is an integer >= 1, and that prod(1 + 1/p) equals sigma(n)/n.

Check 3 — first five published Giuga numbers, k = 0..4:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_abundance_predicate.py known_giuga_abundance 0 4

Full output `exact_probe_known.json`:

    {"end":4,"failed":0,"first_failures":[],"passed":5,
     "predicate":"known_giuga_abundance","start":0,"step":1,"tested":5}

Exact details (printed by `python scripts/giuga_abundance_predicate.py`):

    n=30          sigma=72         sigma/n=12/5
    n=858         sigma=2016       sigma/n=336/143
    n=1722        sigma=4032       sigma/n=96/41
    n=66198       sigma=155520     sigma/n=25920/11033
    n=2214408306  sigma=5204238336 sigma/n=110592/47057

In each case sigma/n > 2, Lemma I holds with S = 1, and
prod(1 + 1/p) >= 1 + sum(1/p) > 2.

Domain justification: 200000 is a cheap finite cutoff containing four of the
published Giuga numbers, so checks 1 and 2 are non-vacuous; check 3 reaches
the fifth published value (2.2e9) with exact integers. Neither bound is a
universal proof — steps 1-4 above are. Environment and library versions in
`VERIFICATION_ENV.txt`. No failed run occurred this cycle.

## Literature reassessment and novelty

Direct page fetch of Wikipedia, "Giuga number" (accessed 2026-11-29; same
article used in cycles 07-12): https://en.wikipedia.org/wiki/Giuga_number

The Definitions section states the characterization
sum_{p|n} 1/p - prod_{p|n} 1/p in N (equal to sum 1/p - 1/n for squarefree n)
and notes that all known Giuga numbers satisfy the stronger equality to 1.
The Properties section states squarefreeness and semiprime exclusion. It does
not separately state abundance, but abundance is an elementary one-line
consequence of those facts and the product inequality prod(1 + a_i) >=
1 + sum a_i. Primary papers (Borwein et al. 1996; Balzarotti & Lava 2010)
were not read.

Novelty classification: **none.** G7 is an elementary corollary of the
standard characterization; no priority claim.

## Adversarial review

A blind subagent was given only the claim, definition, domain and recorded
output, with no proof reasoning. Its objections and outcomes are recorded in
`ADVERSARIAL.md`. Finite checks establish no universal claim; the proof does.

## Honest limits

- The proof, not the finite checks, establishes the universal claim.
- Finite probes cover only n <= 200000 and the first five published Giuga
  numbers; they are corroboration, not proof.
- Abundance is a necessary condition, not a characterization of Giuga numbers.
- No formalisation, peer review, submission, preprint or public release.
- Literature check is a secondary encyclopedia page; cited research papers
  were not read.
- Giuga's conjecture, infinitude, odd-Giuga existence and Giuga intersect
  Carmichael remain open and untouched.

## Feasibility notes

Candidates dropped this cycle are recorded in `FEASIBILITY.md`.
