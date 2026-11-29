# Cycle 09 — classification of Giuga numbers with at most four prime factors

Run date: 2026-11-29 (UTC). Status: `mathematically verified / novelty none`.
Complete short proof plus two exact finite checks. Known elementary result;
no priority claim, no peer review, no publication.

## Claim G4 (proved)

The only Giuga numbers with at most four distinct prime factors are
30 = 2*3*5, 858 = 2*3*11*13 and 1722 = 2*3*7*41.

## Lemma I (integrality characterization)

Let n be squarefree with distinct prime divisors p_1,...,p_k and put
N = sum_i (n/p_i) - 1, so S = sum_i (1/p_i) - 1/n = N/n.

For a fixed i and j != i, n/p_j is divisible by p_i, hence
N ≡ n/p_i - 1 (mod p_i). Thus p_i | N exactly when p_i | (n/p_i - 1),
the Giuga condition at p_i. Since the p_i are pairwise coprime, n | N iff
every p_i | N. Therefore S is an integer iff n is Giuga. For k >= 3,
sum 1/p_i >= 1/2+1/3+1/5 > 1/n, so S > 0; for k <= 2 the sum is at most
1/2+1/3 < 1, so no positive integer value is possible and no such n is
Giuga. QED

Referee strengthening: if p^2 | n then N = sum n/p_i is congruent to 0
mod p, so the fraction cannot be integral. Integrality therefore forces
squarefreeness by itself; the squarefree hypothesis in Lemma I is not
needed. This also excludes prime powers from the classification domain.

## Lemma II (integer value for k <= 4)

The largest possible sum of reciprocals of k distinct primes is obtained
from the k smallest primes. For k = 3 it is 1/2+1/3+1/5 = 31/30 < 2;
for k = 4 it is 1/2+1/3+1/5+1/7 = 247/210 < 2. Since 1/n > 0, S < 2, and
S > 0 by Lemma I, so if S is an integer then S = 1. QED

## Solving S = 1

### k = 3, n = p*q*r with p < q < r

If p >= 3 then sum 1/p_i <= 1/3+1/5+1/7 = 71/105 < 1, contradicting S = 1;
so p = 2. If q >= 5 then sum <= 1/2+1/5+1/7 = 59/70 < 1; so q = 3.
Then 1/2+1/3+1/r-1/(6r) = 1 gives 5/6 + 5/(6r) = 1, hence r = 5 and
n = 30.

### k = 4, n = p*q*r*s with p < q < r < s

If p >= 3 then sum <= 1/3+1/5+1/7+1/11 < 1; so p = 2. If q >= 5 then
sum <= 1/2+1/5+1/7+1/11 < 1; so q = 3. Then

    1/2 + 1/3 + 1/r + 1/s - 1/(6rs) = 1
    => 6s + 6r - 1 = r*s
    => (r-6)(s-6) = 35.

Positive factor pairs of 35 with r < s: (1,35) gives r=7, s=41, n=1722;
(5,7) gives r=11, s=13, n=858. Both are squarefree products of four primes
and satisfy the Giuga congruences. QED

## Domain and exact checks

Predicates `scripts/giuga_four_prime_predicate.py`, Python `int` and
`fractions.Fraction` only, no floating point in the decision path.

Check 1 — classification implication, n = 2..200000:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_four_prime_predicate.py at_most_four_giuga_classified 2 200000

Full output `exact_probe_classification.json`:

    {"end":200000,"failed":0,"first_failures":[],"passed":199999,
     "predicate":"at_most_four_giuga_classified","start":2,"step":1,"tested":199999}

Check 2 — Lemma I over squarefree n with 2..4 distinct primes, n = 2..20000:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_four_prime_predicate.py integral_iff_giuga 2 20000

Full output `exact_probe_integrality.json`:

    {"end":20000,"failed":0,"first_failures":[],"passed":19999,
     "predicate":"integral_iff_giuga","start":2,"step":1,"tested":19999}

Bounds are arbitrary finite cutoffs for cheap reproducibility; the proofs
establish the universal statements. Cases outside the stated domains are
returned as passes without being counted as verified instances.

Environment `VERIFICATION_ENV.txt`: Python 3.14.6; no external
factorisation library; `fractions.Fraction` used for exact S.

## Literature reassessment and novelty

Direct page fetch of Wikipedia, "Giuga number" (accessed 2026-11-29;
same article used in cycles 07-08):
https://en.wikipedia.org/wiki/Giuga_number

It states that the known list of Giuga numbers is complete up to the 12th
term and for numbers with 8 or fewer prime factors. Its entries with at
most four prime factors are exactly 30 (3), 858 (4) and 1722 (4). Hence
G4 is a known classification. MathWorld (fetched in cycle 08) lists the
same initial terms. Primary research papers were not read.

Novelty classification: **none.** This is a derived textbook classification,
not a new result; no priority claim.

## Honest limits

- The proofs, not the finite checks, establish the universal claims.
- Blind referee independently brute-forced 4 <= n <= 300000 with sympy:
  Giuga numbers found were 30, 858, 1722 and 66198; only the first three
  have at most four distinct prime factors.
- No formalisation, peer review, submission, preprint or public release.
- The literature check is a secondary encyclopedia page; cited research
  papers (Borwein et al. 1996; Butske et al. 2000) were not read.
- Giuga's conjecture, infinitude, odd Giuga numbers and Giuga ∩ Carmichael
  remain open and untouched.
