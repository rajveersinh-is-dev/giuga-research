# Cycle 11 — parity bound for Giuga numbers with few prime factors

Run date: 2026-11-29 (UTC). Status: `mathematically verified / novelty none`.
Complete short proof plus two exact finite checks. Known consequence of the
reciprocal-sum characterization; no priority claim, no peer review,
no publication.

## Claim G5 (proved)

Every Giuga number with at most 8 distinct prime factors is even.
Equivalently, every odd Giuga number has at least 9 distinct prime factors.

## Proof

Let n be a Giuga number with distinct prime divisors p_1 < ... < p_k.

1. By Claim G1 (cycle 07) n is squarefree, so n = p_1 ... p_k.
2. By Lemma I (cycle 09), S = sum_i (1/p_i) - 1/n is an integer.
3. Because n is composite and squarefree, k >= 2 and n > p_1, so
   sum_i (1/p_i) >= 1/p_1 > 1/n. Hence S > 0, so S >= 1 and in particular

       sum_i (1/p_i) > 1.

4. Suppose n were odd. Then each p_i is an odd prime. Let q_1 < q_2 < ... be
   the odd primes (q_1 = 3, q_2 = 5, ...). The i-th smallest of k distinct
   odd primes satisfies p_i >= q_i, and x -> 1/x is decreasing, so

       sum_{i=1}^k 1/p_i <= sum_{i=1}^k 1/q_i <= sum_{i=1}^8 1/q_i

   when k <= 8. The last sum is over q_1,...,q_8 = 3,5,7,11,13,17,19,23 and
   equals exactly 111429982/111546435 < 1.

5. Steps 3 and 4 contradict each other. Therefore n is even. Equivalently,
   if n is odd then k >= 9. QED.

The threshold 9 is the exact cutoff for this argument: the sum over the first
9 odd primes (adding 29) is 3343015913/3234846615 > 1, so the reciprocal-sum
bound alone cannot rule out an odd Giuga number with 9 or more primes.

## Exact checks

Predicates in `scripts/giuga_odd_predicate.py`; Python `int` and
`fractions.Fraction` only, no floating point in the decision path, no external
factorisation library (trial division on exact integers, reused from
`scripts/giuga_predicates.py`).

Check 1 — extremal rational inequality, k = 1..10:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_odd_predicate.py extremal_odd_reciprocal 1 10

Full output `exact_probe_extremal.json`:

    {"end":10,"failed":0,"first_failures":[],"passed":10,
     "predicate":"extremal_odd_reciprocal","start":1,"step":1,"tested":10}

It asserts sum of reciprocals of the first k odd primes is < 1 for k <= 8 and
> 1 for k >= 9. Key exact fractions:

    k=8: 111429982/111546435 < 1
    k=9: 3343015913/3234846615 > 1

Check 2 — implication on odd n, n = 3..200000 step 2:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_odd_predicate.py odd_small_k_not_giuga 3 200000 --step 2

Full output `exact_probe_odd_small_k.json`:

    {"end":200000,"failed":0,"first_failures":[],"passed":99999,
     "predicate":"odd_small_k_not_giuga","start":3,"step":2,"tested":99999}

It asserts an odd n with fewer than 9 distinct prime factors fails the Giuga
congruences. It is non-vacuous: e.g. n = 3*5, 3*5*7, 3*5*7*11 lie in range.

Check 3 — extremal claim over every subset of the first 12 odd primes,
mask = 0..4095:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_odd_predicate.py odd_subset_reciprocal_lt_one 0 4095

Full output `exact_probe_subset.json`:

    {"end":4095,"failed":0,"first_failures":[],"passed":4096,
     "predicate":"odd_subset_reciprocal_lt_one","start":0,"step":1,"tested":4096}

The mask selects a subset of odd primes; subsets of size <= 8 must have
reciprocal sum < 1. Of the 4096 masks, 3797 have size <= 8 (sum of binomial
coefficients C(12,0)..C(12,8)); the other 299 are returned as out-of-domain
passes. The maximum in-domain sum is the first 8 odd primes,
111429982/111546435 < 1.

Probe failure and fix: the first run of check 3 raised `IndexError: list index
out of range` because `FIRST_ODD_PRIMES` then held only 10 entries while the
mask needed 12. The list was extended to [3,5,7,11,13,17,19,23,29,31,37,41]
and both check 1 and check 3 were rerun from scratch, passing as recorded.
The failed run is reported here rather than discarded; it was a harness input
error, not a counterexample.

Bounds are arbitrary finite cutoffs for cheap reproducibility; the proof
establishes the universal statement over the stated domain. Cases outside a
predicate's domain are returned as passes without being counted as verified
instances.

Environment `VERIFICATION_ENV.txt`: Python 3.14.6; sympy 1.14.0 installed but
not used in the decision path; `fractions.Fraction` used for exact sums.

## Literature reassessment and novelty

Direct page fetch of Wikipedia, "Giuga number" (accessed 2026-11-29;
same article used in cycles 07-09):
https://en.wikipedia.org/wiki/Giuga_number

It states: "All known Giuga numbers are even. If an odd Giuga number exists,
it must be the product of at least 14 primes." Hence the parity fact is known,
and the literature bound (>= 14) is stronger than our (>= 9). Our method only
uses the reciprocal-sum inequality, whose exact cutoff is 9; the stronger
bound must use further Giuga-congruence constraints that this lab did not
reproduce. Primary research papers (Borwein et al. 1996; Balzarotti & Lava
2010) were not read.

Novelty classification: **none.** G5 is a weaker, derived form of a known
fact; no priority claim.

## Honest limits

- The proof, not the finite checks, establishes the universal claim.
- This argument gives >= 9 primes for an odd Giuga number; the literature
  gives >= 14. We do not claim the stronger bound.
- Finite probes cover only n <= 200000 and k <= 10; they are corroboration.
- No formalisation, peer review, submission, preprint or public release.
- Literature check is a secondary encyclopedia page; cited research papers
  were not read.
- Giuga's conjecture, infinitude, odd Giuga existence and Giuga intersect
  Carmichael remain open and untouched.

## Feasibility notes

Candidates dropped this cycle are recorded in `FEASIBILITY.md`.
