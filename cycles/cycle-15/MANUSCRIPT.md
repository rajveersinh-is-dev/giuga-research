# Manuscript note — cycle 15 (research in progress, novelty none)

## Result

For every odd composite n and prime p | n satisfying p | (n/p − 1), the cofactor n/p is congruent to 1 modulo 2p. Equivalently n ≡ p (mod 2p²); consequently n/p ≥ 2p + 1 and n ≥ 2p² + p. In particular every odd Giuga number obeys these bounds at each prime divisor.

## Proof sketch

The cofactor of an odd n at an odd prime is odd; the Giuga congruence makes it 1 mod p; being 1 mod both 2 and p, it is 1 mod 2p. Compositeness excludes the cofactor 1, giving the bound. No squarefreeness is used (indeed the hypothesis forces p² ∤ n). Both hypotheses are sharp: n = p prime satisfies the congruence but not the bound, and even n fails (n = 12, p = 3 gives cofactor 4 ≢ 1 mod 6).

## Evidence status

Exact predicate checks on n ≤ 200000: 199999/199999 pass for both the engine and the Giuga implication predicates, zero failures; the engine antecedent fires for 18864 odd composites (64 tight cases), so the finite test is non-vacuous for the underlying step. No odd Giuga number is known in the range; no odd Giuga number is known at all.

## Literature and novelty

Wikipedia (oldid 1378676030) and MathWorld (accessed 2026-11-29) give the defining congruence, squarefreeness, semiprime exclusion, the known list, and the odd-Giuga prime-count bounds, but neither states the mod-2p cofactor refinement. It is an elementary parity consequence of the definition, so novelty is classified **none**. Primary papers (Borwein et al. 1996; Balzarotti–Lava 2010) were not read; no claim of priority is made.

## Status

Proof complete; exact finite evidence recorded; blind adversarial review recorded in `ADVERSARIAL.md`. Not submitted, not peer-reviewed, no preprint. Giuga conjecture remains open.
