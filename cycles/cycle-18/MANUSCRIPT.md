# A reciprocal-sum congruence characterization of Giuga numbers

## Result

Let n be a composite integer and let P(n) denote its set of distinct prime
divisors. Put S(n) = sum_{p in P(n)} n/p. Then n is a Giuga number if and only
if S(n) == 1 (mod n).

Moreover, if n is Giuga then for every integer k >= 1,
sum_{p in P(n)} (n/p)^k == 1 (mod n), and for every integer polynomial f with
f(0) = 0, sum_{p in P(n)} f(n/p) == f(1) (mod n).

## Proof

Recall a Giuga number is a composite n such that p | (n/p - 1) for every
p in P(n). Such an n is squarefree: if p^2 | n, then n/p is divisible by p,
so n/p - 1 == -1 (mod p), a contradiction.

Suppose first that n is Giuga. Fix p in P(n). For q != p in P(n),
squarefreeness gives p | n/q, while n/p == 1 (mod p) by the defining
congruence. Hence S(n) == 1 (mod p) for every p in P(n), and since n is
squarefree the Chinese remainder theorem gives S(n) == 1 (mod n).

Conversely suppose n is composite with S(n) == 1 (mod n). If p^2 | n, then
p | n/q for every q in P(n), so S(n) == 0 (mod p), impossible. Thus n is
squarefree. Reducing S modulo p, only the term n/p survives, so n/p == 1
(mod p) for every p in P(n): n is Giuga.

For the extension, the same reduction gives (n/q)^k == 0 (mod p) for q != p
and (n/p)^k == 1 (mod p), hence the sum is 1 modulo every p in P(n) and
therefore modulo n. The polynomial statement is identical with f(0) = 0 and
f(n/p) == f(1) (mod p). No converse is asserted for k >= 2.

## Relation to known results and status

After multiplying by n, the characterization is exactly the classical
integrality criterion sum 1/p - 1/n in N, also expressed through the
arithmetic derivative as n' = an + 1. The extension is a one-line CRT
consequence of the same congruences. Novelty: none.

The proofs are elementary and complete. Exact integer probes over
n = 2..200000 and all 13 published Giuga numbers corroborate the result;
a blind adversarial reviewer independently re-derived both directions and
found no correctness objection. The Giuga conjecture itself remains open.
Not submitted, not peer reviewed, not published.
