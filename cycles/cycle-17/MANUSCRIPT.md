# A parity-lifted prime congruence for even Giuga numbers

## Result

Let n be an even Giuga number and let p be an odd prime divisor of n. Then

    n ≡ p + (2 − p)p²  (mod 4p²),        n/p ≡ 1 + (2 − p)p  (mod 4p).

Special cases: p = 3 gives n ≡ 30 (mod 36), p = 5 gives n ≡ 30 (mod 100),
p = 7 gives n ≡ 154 (mod 196).

## Proof

Write n = p·m. The Giuga condition at p = 2 says 2 | (m₂ − 1) where m₂ = n/2,
so n/2 is odd and n ≡ 2 (mod 4). At the odd prime p it says p | (m − 1), so
m = 1 + a p and n = p + a p² for some integer a, i.e. n ≡ p (mod p²).

Because p is odd, gcd(4, p²) = 1, so these two congruences combine modulo 4p².
Reducing n = p + a p² modulo 4 and using p² ≡ 1 (mod 4) gives p + a ≡ 2
(mod 4), hence a ≡ 2 − p (mod 4). Substituting back yields
n ≡ p + (2 − p)p² (mod 4p²). ∎

Conversely, for even composite n the same conjunction of congruences forces the
Giuga condition: reducing modulo p² recovers n ≡ p (mod p²) for odd p | n and
the mod-4 condition supplies p = 2. If p² | n for an odd p, the required
residue is impossible, so squarefreeness at odd primes is automatic.

## Remarks

The odd p hypothesis is essential: the p = 2 formula would demand n ≡ 2
(mod 16), which fails at n = 30. Odd n are excluded because step 1 uses evenness;
whether odd Giuga numbers exist is open. The statement is an elementary
combination of congruences already present in the literature (the defining
p² | (n − p) and the two-adic n ≡ 2 (mod 4)), so it carries no novelty claim.

## Evidence

Exact integer probes: implication over 2 ≤ n ≤ 200000 (199999/199999,
0 failures), equivalence over even composite 4 ≤ n ≤ 200000 (99999/99999),
and all 13 published Giuga numbers with exact factor-product checks (13/13).
Twelve (n, odd p) fires in the range, all matching. Finite checks corroborate
but do not prove the universal statement; the proof above does.

Status: correct, verified, novelty none; research note, not peer reviewed.
