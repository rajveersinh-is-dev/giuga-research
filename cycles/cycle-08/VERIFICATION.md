# Cycle 08 — uniqueness of the three-prime Giuga number

Run date: 2026-11-29 (UTC). Status: `mathematically verified / novelty none`.
The claim has a complete short proof and two exact finite checks. It is a
known elementary result, not novel, and not peer reviewed. No publication,
submission, preprint or public release.

## Claim G3 (proved)

Let n = p*q*r with distinct primes p < q < r. If n is a Giuga number, then
p = 2, q = 3, r = 5, so n = 30. Equivalently, 30 is the only Giuga number
with exactly three distinct prime factors.

### Short proof

The Giuga conditions are p | qr-1, q | pr-1, r | pq-1.

1. Put k = (pq-1)/r, an integer by the r-condition. Since r > q,
   1 <= k < (pq-1)/q < p, hence 1 <= k <= p-1 < q and gcd(k,q) = 1.
2. From q | pr-1, multiply by k: k(pr-1) = p(kr) - k = p(pq-1) - k
   = p^2 q - p - k. As gcd(k,q) = 1, this is equivalent to q | (p+k).
   Because 0 < p+k < 2p < 2q, the only positive multiple of q in range is
   q itself, so p + k = q, i.e. k = q - p. In particular q < 2p.
3. Then r = (pq-1)/(q-p). Multiply the p-condition by (q-p):
   (q-p)(qr-1) = q*r(q-p) - (q-p) = q(pq-1) - q + p = p q^2 - 2q + p.
   Since gcd(q-p, p) = gcd(q,p) = 1, the p-condition is equivalent to
   p | (p q^2 - 2q + p), hence p | 2q, hence p | 2, so p = 2.
4. Since k = q-p <= p-1, p = 2 gives q-2 <= 1, hence q = 3 and k = 1;
   then r = pq-1 = 5 and n = 30. QED
   The blind referee supplied this sharper last step. The lab's original
   version allowed q = 5 as well, which merely returns the same n with
   r < q, contrary to the chosen ordering.

No claim about four or more prime factors is made. Claims G1 and G2 from
cycle 07 (squarefree; no semiprime) are used only to justify that a
three-factor Giuga number has three *distinct* primes.

## Domain and exact checks

Predicates in `scripts/giuga_three_prime_predicate.py`, Python `int` only,
no floating point in the decision path. `giuga_three_prime_predicate.py`
imports its companion `scripts/giuga_predicates.py` by inserting its own
directory into `sys.path`.

Check 1 — implication over n = 2..200000:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_three_prime_predicate.py three_prime_giuga_only_30 2 200000

Full output `exact_probe_three_prime.json`:

    {"end":200000,"failed":0,"first_failures":[],"passed":199999,
     "predicate":"three_prime_giuga_only_30","start":2,"step":1,"tested":199999}

This tests only n that are products of three distinct primes; among them,
the only Giuga number in range is 30.

Check 2 — the derived pair constraint over decoded (p,q), k = 0..9999:

    python .agents/skills/exact-verification/scripts/exact_probe.py \
        scripts/giuga_three_prime_predicate.py derived_pair_check 0 9999

Pairs are decoded as i = k mod 40, j = k//40 + i + 1 into the first 303
primes up to 2000. The predicate retains only q < 2p, computes
r = (pq-1)/(q-p) when integral with r a prime greater than q, and fails if
p*q*r is Giuga for any triple other than (2,3,5). Full output
`exact_probe_derived.json`:

    {"end":9999,"failed":0,"first_failures":[],"passed":10000,
     "predicate":"derived_pair_check","start":0,"step":1,"tested":10000}

Domain justification: 200000 and 10000 are arbitrary finite cutoffs for
cheap reproducibility. The proof, not these checks, establishes the claim
for every p < q < r. n < 2 and pairs outside the generated prime range are
not probed as successes.

### Failed check, recorded honestly

The first run of both probes raised `ModuleNotFoundError: No module named
'giuga_predicates'` because `exact_probe.py` loads the predicate by file
path without adding `scripts/` to `sys.path`. No results were produced and
nothing was promoted. Fixed by inserting the predicate file's own directory
into `sys.path`; both probes then passed as recorded above. The outputs
written by the failed run were overwritten by the successful rerun.

Environment `VERIFICATION_ENV.txt`: Python 3.14.6; no external
factorisation library.

## Literature reassessment and novelty

Direct page fetches on 2026-11-29:

- Wikipedia, "Giuga number" (also fetched in cycle 07):
  https://en.wikipedia.org/wiki/Giuga_number
  Lists 30 (2*3*5), 858 and 1722 (four factors each), 66198 (five), and
  larger numbers. It states the squarefree and semiprime properties but
  does not state that 30 is the only three-factor Giuga number.
- MathWorld, "Giuga Number": https://mathworld.wolfram.com/GiugaNumber.html
  Says "The smallest known Giuga numbers are 30 (3 factors), 858, 1722
  (4 factors), 66198 (5 factors), ..." and cites Borwein et al. 1996,
  Butske et al. 2000, and OEIS A007850. It does not explicitly state the
  uniqueness of 30 among three-factor Giuga numbers. Full research papers
  were not read.

Novelty classification: **none**. The Wikipedia article states that the known
list of Giuga numbers is complete for numbers with 8 or fewer prime factors;
its only entry with three prime factors is 30 = 2*3*5 (OEIS A007850). The
blind referee fetched that article (oldid 1378676030) and drew the same
conclusion, downgrading this cycle's initial `novelty unresolved` status.
The primary literature (Borwein et al. 1996; Butske et al. 2000) was not
read, so no specific theorem citation is claimed.

## Honest limits

- The proof establishes the claim; the finite checks only search for
  counterexamples and sanity-check the implementation.
- The blind referee independently brute-forced all squarefree p*q*r <=
  2,000,000 (only (2,3,5) -> 30) and swept primes p,q <= 20000 with
  q < 2p and r = (pq-1)/(q-p) integral and prime > q (only (2,3,5) -> 30).
- No formalisation, peer review, submission, preprint or public release.
- The literature check is two secondary web sources, not a survey; the
  cited research papers were not read.
- Giuga's conjecture, infinitude, odd Giuga numbers and Giuga ∩ Carmichael
  remain open and untouched.
