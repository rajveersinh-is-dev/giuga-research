# Cycle 09 — blind adversarial review of Claim G4

Run date: 2026-11-29 (UTC). Status: complete. No correctness objection was
sustained. Two points stand: the epistemic limit of finite probes and the
lack of novelty.

## Protocol

A fresh `general` subagent was launched with only the claim, the auxiliary
characterization, the domain and the two recorded probe outputs. It was told
not to read any local proof or verification file. It re-derived everything
from scratch, ran its own brute-force check and consulted public sources.

## Objections and outcomes

**1. The congruence step of the auxiliary characterization may be wrong. — REBUTTED.**
For squarefree n with prime divisors p_i, S = sum n/p_i satisfies
S ≡ n/p_i (mod p_i) because p_i divides n/p_j for j != i. Hence n is Giuga
iff S ≡ 1 (mod p_i) for all i, iff S ≡ 1 (mod n) by CRT, iff
sum 1/p_i - 1/n is an integer. Positivity: for composite n, k >= 2 gives
S >= 2+3 = 5 > 1, so the integer is >= 1. Referee added a strengthening: if
p^2 | n then S ≡ 0 (mod p), so integrality itself forces squarefreeness and
the hypothesis is unnecessary. Lab adopted this note in `VERIFICATION.md`.

**2. The k=3,4 equation solving and bounds may contain arithmetic errors. — REBUTTED.**
Referee independently obtained the same bounds and solutions: k=3 forces
p=2, q=3, (q-2)(r-2)=3, so r=5 and n=30; k=4 forces p=2, q=3,
(r-6)(s-6)=35, giving (r,s)=(7,41) -> 1722 and (11,13) -> 858. All four
Giuga congruences were checked directly for 30, 858 and 1722.

**3. A counterexample may exist beyond the probe bound. — REBUTTED.**
Objection 2 exhausts k=3 and k=4 algebraically. Independent referee check:
sympy brute force over 4 <= n <= 300000 found 30, 858, 1722, 66198; of
these only the first three have at most four distinct primes. 66198 has
five primes and is outside the domain.

**4. The integrality constant could be 2 or larger, or zero. — REBUTTED.**
For k <= 4, sum 1/p_i <= 1/2+1/3+1/5+1/7 = 247/210 < 2, so the integer is
< 2; for composite n it is >= 1. For k=2, integrality would require
(p-1)(q-1) <= 0, impossible. Hence the value is exactly 1 for every k=3,4
Giuga number, which is the equation solved in objection 2.

**5. The finite probes cannot establish a universal claim and may silently exclude cases. — ACCEPTED as a limit.**
Probe 1 certifies only 2 <= n <= 200000 and probe 2 only 2 <= n <= 20000;
alone they cannot rule out a large counterexample or a buggy predicate.
This does not affect truth: the algebraic proof is universal over the
domain, and prime powers are excluded by objection 1's strengthening. The
probes are corroboration only.

**6. The classification may be novel. — SUSTAINED as to novelty; REBUTTED as to truth.**
OEIS A007850 lists 30, 858, 1722, 66198, ... and its comments record the
reciprocal-sum characterization (Sondow, 2014) and that no other Giuga
numbers have 8 or fewer prime factors. Wikipedia gives the same terms and
characterization, citing Borwein et al., Amer. Math. Monthly 103 (1996),
40-50. G4 is true but not new. No specific theorem citation from the
primary literature is claimed by this lab; those papers were not read.

## Verdict

No sustained correctness objection. Accepted: finite evidence is not proof;
novelty is absent. Claim G4 stands as `mathematically verified / novelty
none`. No peer review, formalisation or publication.
