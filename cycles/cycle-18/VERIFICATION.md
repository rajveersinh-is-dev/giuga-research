# Cycle 18 verification record

## 1. Proof of Claim G12

Notation: P(n) is the set of distinct primes dividing n,
S(n) = sum_{p in P(n)} n/p.

**Forward direction (Giuga implies S == 1 mod n).**
Let n be Giuga. By G1 (cycle 07) n is squarefree. Fix p in P(n). For any
q in P(n) with q != p, squarefreeness gives p | n/q, hence n/q == 0 (mod p).
For q = p the defining congruence gives p | (n/p - 1), i.e. n/p == 1 (mod p).
Therefore
    S(n) = sum_q n/q == n/p == 1 (mod p).
This holds for every p in P(n). Since n is squarefree, rad(n) = n, so the
moduli p are pairwise coprime with product n, and CRT gives S(n) == 1 (mod n).

**Reverse direction (S == 1 mod n implies Giuga).**
Let n be composite, n >= 4, with S(n) == 1 (mod n). Then S(n) == 1 (mod p)
for every p in P(n). Suppose p^2 | n for some p. For every q in P(n), p | n/q:
if q = p then n/p still contains a factor p; if q != p then p^2 | n/q since p
does not divide q. Hence S(n) == 0 (mod p), contradicting S(n) == 1 (mod p).
So n is squarefree. Now reduce S modulo p: all terms n/q with q != p vanish,
leaving S(n) == n/p (mod p). With S(n) == 1 (mod p) this gives n/p == 1 (mod p),
i.e. p | (n/p - 1) for every p in P(n). Thus n is Giuga. QED

**Domain note.** The composite hypothesis is essential in the reverse
direction: for a prime p, S(p) = 1, so the congruence holds but p is not Giuga.

## 2. Proof of Claim G13

Let n be Giuga (hence squarefree) and k >= 1. Fix p in P(n). For q != p,
p | n/q, so (n/q)^k == 0 (mod p); for q = p, n/p == 1 (mod p), so
(n/p)^k == 1 (mod p). Hence Q_k(n) == 1 (mod p) for every p in P(n), and CRT
gives Q_k(n) == 1 (mod n). If f is an integer polynomial with f(0) = 0, the
same reduction gives f(n/q) == f(0) = 0 (mod p) for q != p and f(n/p) == f(1)
(mod p) for q = p, so sum_q f(n/q) == f(1) (mod n). QED

No converse for k >= 2 is claimed: (n/p)^k == 1 (mod p) does not imply
n/p == 1 (mod p) when gcd(k, p-1) > 1.

## 3. Exact finite checks

Driver: exact_probe.py from the installed exact-verification skill.
Predicate file: scripts/giuga_reciprocal_congruence_predicate.py.
All arithmetic is Python int; exact integer division only. See
VERIFICATION_ENV.txt for versions, factorisation method and domain bounds.

Domain justification for [2, 200000]: identical to cycles 07-17, chosen for
cheap reproducibility (one trial division per n). It contains the Giuga
numbers 30, 858, 1722 and 66198, so the equivalence probe is non-vacuous on
both sides. This is finite evidence only, not a proof of the universal claim;
the proofs in sections 1-2 are the proof.

| Predicate | Domain | tested | passed | failed |
|---|---|---|---|---|
| giuga_reciprocal_equivalence | n = 2..200000 | 199999 | 199999 | 0 |
| giuga_power_sum_implication (k=2) | n = 2..200000 | 199999 | 199999 | 0 |
| giuga_polynomial_implication (f=t^2+t, f(1)=2) | n = 2..200000 | 199999 | 199999 | 0 |
| prime_power_congruence_fails (control) | n = 2..200000 | 199999 | 199999 | 0 |
| known_reciprocal_congruence | first 5 published | 5 | 5 | 0 |
| published_reciprocal_congruence | all 13 published | 13 | 13 | 0 |

First exceptions: none on any final run. Full JSON outputs are preserved as
exact_probe_equivalence.json, exact_probe_power_sum.json,
exact_probe_polynomial.json, exact_probe_prime_power.json and
exact_probe_published.json; per-value details are in
exact_probe_published_details.txt.

Non-vacuity samples: n=30 -> S=31 == 1 (mod 30), Q_2=361 == 1 (mod 30),
sum of t^2+t = 392 == 2 (mod 30); n=858 -> S=859 == 1 (mod 858). Prime-power
control: n=4 -> S=2, not congruent to 1 (mod 4), and 4 is not Giuga.
Published-value checks verify each printed factorisation by exact product
before computing S and Q_2, and check both congruences for all 13 numbers.

## 4. Failed run, recorded before promotion

The first equivalence run used a predicate that did not exclude primes.
Primes satisfy S(p)=1 trivially while is_giuga_condition returns False, so the
run reported 17984 failures - exactly pi(200000) - all primes, beginning
2, 3, 5, 7, 11, ... No composite failure occurred. The predicate was fixed to
restrict to composite n >= 4, then rerun from scratch with 0 failures. Full
stdout of the failed run is in exact_probe_equivalence_FIRST_RUN_FAILED.txt.
A separate process failure occurred before any predicate ran: the first tee
attempt targeted cycles/cycle-18/ before that folder existed, so four probe
invocations failed at redirection; the folder was created and all four probes
were rerun. No arithmetic result came from either failed process.

## 5. Independent adversarial review

A fresh subagent was given only the claim statements, the definition, the
domain and the recorded output - no proof reasoning and no access to lab
files. It independently re-derived both directions of G12 and all k >= 1 of
G13 from the definition, then returned five rebutted objections, one accepted
limit of finite evidence, and two sustained objections on novelty (correctly:
G12 is the classical criterion). Zero sustained objections against
correctness. Verdict: correct, novelty none. Full record in ADVERSARIAL.md.

## 6. Literature reassessment

Wikipedia "Giuga number", oldid 1378676030, fetched 2026-11-29 (page last
edited 5 October 2026), states the equivalent criterion
sum 1/p - prod 1/p in N, and the Grau-Oller-Marcen formulation
n' = a n + 1 for a > 0 with n' = sum n/p for squarefree n. Multiplying by n
gives exactly G12, so G12 is a known reformulation, not new. G13 is a direct
CRT strengthening of the same argument. Novelty classification: none.
Primary papers (Borwein et al. 1996; Balzarotti & Lava 2010; the
Grau-Oller-Marcen paper) were not read; no citation to them as proved by this
lab is made.

## 7. Status

Both claims are proved and corroborated by exact computation and a blind
review. Status: **verified, novelty none**; the underlying Giuga conjecture
remains open. No formalisation, peer review, submission, preprint or public
release.
