# Manuscript note — cycle 16 (Claim G10)

*A power-sum characterization of Giuga numbers*

Let φ be Euler's totient. For an integer n ≥ 2 set S(n) = Σ_{i=1}^{n−1} i^{φ(n)}.

**Proposition.** For composite n, S(n) ≡ −1 (mod n) if and only if n is a Giuga number.

*Proof.* Fix a prime p | n. Since p−1 | φ(n), Fermat's theorem gives i^{φ(n)} ≡ 1 (mod p) when p ∤ i and i^{φ(n)} ≡ 0 (mod p) when p | i. The number of i in [1,n−1] not divisible by p is n − n/p, so S(n) ≡ −n/p (mod p). Hence S(n) ≡ −1 (mod p) exactly when n/p ≡ 1 (mod p), i.e. when p | (n/p − 1). If n is Giuga these congruences hold at every p | n and n is squarefree (p² | n would give n/p ≡ 0 mod p), so CRT lifts them to S(n) ≡ −1 (mod n). Conversely S(n) ≡ −1 (mod n) forces n/p ≡ 1 (mod p) at every p | n, so n is Giuga. ∎

The prime case is excluded: S(p) ≡ −1 (mod p) for every prime p by Fermat. The result is a known characterization (Wikipedia, "Giuga number"); novelty: none. Exact finite corroboration for all n ≤ 2000 is in `VERIFICATION.md`.
