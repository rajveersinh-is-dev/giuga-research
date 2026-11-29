# Cycle 12 — Claim G6

Definition (Wikipedia, "Giuga number", accessed 2026-11-29): n composite is
Giuga iff for every distinct prime p | n, p | (n/p - 1); equivalently
p^2 | (n - p).

**Claim G6.** Let n be a Giuga number and P its largest prime factor. Then
P^2 < n. Under that hypothesis, writing M = n/P, the defining congruence
gives M ≡ 1 (mod P) and the proof gives M > P, so M = tP + 1 with t >= 1 and
n = tP^2 + P >= P^2 + P. The congruence and the inequality are separate
consequences of the definition, not equivalent statements in general.

Status before verification: `conjecture under investigation`. It contains
Claim G2 (no semiprime Giuga) as its Ω = 2 case: for n = pq with p < q,
P = q and M = p < q = P, contradicting M > P. Both statements are true over
ℕ, so neither formally fails to imply the other as a material implication;
the distinction is informational strength (G2 forbids only Ω = 2, G6 bounds
every Ω >= 3).
