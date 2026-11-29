# Cycle 12 — largest prime factor of a Giuga number

Run date: 2026-11-29 (UTC). Claim G6. Short proof plus two exact finite
checks. Known elementary consequence of the defining congruence; no priority
claim, no peer review, no publication.

## Claim G6 (proved)

Let n be a Giuga number and P its largest prime factor. Then P^2 < n.
Under that hypothesis, writing M = n/P, the defining congruence gives
M ≡ 1 (mod P) and the proof below gives M > P; together these yield
M = tP + 1 for an integer t >= 1 and n = tP^2 + P >= P^2 + P. The congruence
and the inequality are separate consequences of the definition, not
equivalent statements in general.

## Proof

Let n be Giuga, P its largest prime divisor, M = n/P (an integer).

1. The defining congruence at p = P gives P | (M - 1).
2. By Claim G1 (cycle 07), n is squarefree, so P does not divide M. This is
   also immediate from step 1: if P | M then M - 1 ≡ -1 mod P, contradiction.
3. Since n is composite it has at least two distinct prime factors, each at
   least 2, so M = n/P >= 2 and M - 1 >= 1.
4. M - 1 is a positive multiple of P, hence M - 1 >= P, so M >= P + 1 > P.
5. Therefore n = P·M >= P(P + 1) = P^2 + P > P^2. QED.

No parity assumption was used, so the bound also holds for a hypothetical odd
Giuga number. Equality n = P^2 + P holds exactly when t = 1, i.e. M = P + 1.

The argument contains Claim G2 (no semiprime Giuga) as its Ω = 2 case: for
n = pq with p < q, P = q and M = p, so M < P contradicts step 4. Both G2 and
G6 are true statements over ℕ, so as material implications neither formally
fails to imply the other; the meaningful distinction is informational
strength — G2 forbids only Ω = 2, while G6 gives a quantitative bound for
every Ω >= 3.

## Exact checks

Predicates in `scripts/giuga_largest_prime_predicate.py`; Python `int` only,
no floating point in the decision path, no external factorisation library
(exact trial division reused from `scripts/giuga_predicates.py`).

Check 1 — implication on n = 2..200000, step 1:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_largest_prime_predicate.py largest_prime_sq_lt_n 2 200000

Full output `exact_probe_implication.json`:

    {"end":200000,"failed":0,"first_failures":[],"passed":199999,
     "predicate":"largest_prime_sq_lt_n","start":2,"step":1,"tested":199999}

For non-Giuga n the predicate returns a vacuous pass; within this range the
Giuga numbers 30, 858, 1722 and 66198 lie in the domain and were tested
non-vacuously. The antecedent `is_giuga_condition(n)` requires n composite
with at least two prime factors (it returns False for n < 4 and for a single
prime factor), so every prime is excluded by design: under a bare congruence
over distinct prime divisors each prime p would satisfy p | (p/p - 1) = 0
while p^2 < p is false. The blind referee raised this as a caveat without
seeing the code; the supplied predicate resolves it. The referee's independent
count of 17984 primes <= 200000 are all out of domain.

Check 2 — first five listed Giuga numbers, k = 0..4:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_largest_prime_predicate.py known_giuga_largest_prime 0 4

Full output `exact_probe_known.json`:

    {"end":4,"failed":0,"first_failures":[],"passed":5,
     "predicate":"known_giuga_largest_prime","start":0,"step":1,"tested":5}

Exact details (printed by `python scripts/giuga_largest_prime_predicate.py`):

    n=30          P=5     M=6      P^2=25         < n   t=1 tight(M=P+1)=True
    n=858         P=13    M=66     P^2=169        < n   t=5 tight=False
    n=1722        P=41    M=42     P^2=1681       < n   t=1 tight=True
    n=66198       P=59    M=1122   P^2=3481       < n   t=19 tight=False
    n=2214408306  P=47057 M=47058  P^2=2214361249 < n   t=1 tight=True

Domain justification: 200000 is a cheap finite cutoff that contains four of
the published Giuga numbers, so check 1 is non-vacuous and any failure would
be reported; check 2 reaches the fifth published value (2.2e9) with exact
integers. Neither bound is claimed as a universal proof — step 1–5 above is.
Out-of-domain inputs are returned as passes and are not counted as verified
instances. No failed run occurred this cycle.

Environment `VERIFICATION_ENV.txt`: Python 3.14.6; sympy 1.14.0 installed but
not used in the decision path; only `int` and exact trial division; no
`fractions.Fraction` needed (all comparisons are integer comparisons).

## Literature reassessment and novelty

Direct page fetch of Wikipedia, "Giuga number" (accessed 2026-11-29;
same article used in cycles 07–09 and 11):
https://en.wikipedia.org/wiki/Giuga_number

The Properties section states that prime factors must be distinct
(squarefree), that semiprimes cannot be Giuga, and the defining congruence
p | (n/p - 1) with its equivalent p^2 | (n - p). It does not separately state
the largest-prime bound P^2 < n, but that bound is an immediate one-line
consequence of the same congruence applied to the largest prime. The page
also lists the first Giuga numbers used in check 2 and credits Grau and
Oller-Marcén for the arithmetic-derivative characterisation n' = a n + 1.
Primary papers (Borwein et al. 1996; Balzarotti & Lava 2010) were not read.

Novelty classification: **none.** G6 is a direct elementary corollary of the
definition; no priority claim.

## Honest limits

- The proof, not the finite checks, establishes the universal claim.
- Finite probes cover only n <= 200000 and the first five published Giuga
  numbers; they are corroboration, not proof.
- The bound is not an account of which n are Giuga; it is one necessary
  condition. It gives no new information on odd Giuga existence (G5 is the
  parity result for k <= 8).
- No formalisation, peer review, submission, preprint or public release.
- Literature check is a secondary encyclopedia page; cited research papers
  were not read.
- Giuga's conjecture, infinitude, odd-Giuga existence and Giuga intersect
  Carmichael remain open and untouched.

## Feasibility notes

Candidates dropped this cycle are recorded in `FEASIBILITY.md`.
