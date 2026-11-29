# Blind adversarial review — cycle 17, Claim G11

Reviewer: fresh general subagent given only the claim, the Giuga definition, the
domain and the recorded output; no access to the primary proof's reasoning. Every
objection and outcome is listed. The reviewer wrote its own exact-integer code
(trial division in the range, an independent smallest-prime-factor sieve for the
extension) and modified no files.

Independent computation by the reviewer (Python 3.14.6, int only):
- implication on all 2 <= n <= 200000: even Giuga numbers exactly 30, 858, 1722,
  66198; 0 implication failures.
- equivalence on even composite 4 <= n <= 200000: 99999 tested, 0 mismatches;
  exactly 4 numbers satisfy the congruence class and all are Giuga; 0 congruent-
  but-not-Giuga cases.
- extension to even composite 4 <= n <= 5000000: 2499999 tested, same 4 Giuga
  numbers, 0 implication failures, 0 equivalence mismatches, 0 congruent-but-not-
  Giuga cases.
- p^2 | n at odd p with the congruence: 0 hits in either range.
- all 13 published Giuga numbers: factor product equals the value, Giuga holds
  at every printed factor, congruence holds at every odd p; all pass.
- corollaries confirmed: 30 mod 36 = 30, 30 mod 100 = 30, 1722 mod 196 = 154;
  also n/p form, e.g. 1722/7 = 246 ≡ 22 (mod 28).
- boundary spot checks n = 1, 2, 3, 4, 6, 9, 21, 25, 36, 45, 60: none Giuga, no
  spurious congruence satisfaction.

| # | Objection | Outcome |
|---|---|---|
| 1 | Exception in the range for either predicate. | Rebutted: reviewer independently reproduced 0 failures on both predicates. |
| 2 | Exception beyond 200000. | Rebutted: independent extension to 5,000,000 (2,499,999 even composites), 0 failures. |
| 3 | Even n satisfying the congruence class but not Giuga (equivalence reverse direction). | Rebutted: 0 found; algebraically impossible since the class gives n ≡ p (mod p^2) at odd p and n ≡ 2 (mod 4). |
| 4 | Odd n / hypothetical odd Giuga. | Accepted limit: claim is explicitly even-only. For odd n the analogous lift is mod 2p^2, not mod 4p^2 (e.g. 21 ≡ 3 mod 9 but 21 mod 36 = 21 ≠ 30). No odd Giuga is known (≥14 primes per Wikipedia, ≥9 per MathWorld), so this case is untestable; the lab makes no odd-Giuga claim. |
| 5 | n = 1 or primes. | Rebutted as out of domain: not composite. A prime n = p also fails the congruence (3 mod 36 = 3 ≠ 30), so the composite restriction is essential, not cosmetic. |
| 6 | p = 2 case. | Accepted limit: the formula fails at p = 2 (30 mod 16 = 14 ≠ 2); the claim correctly restricts to odd p, with the separate n ≡ 2 (mod 4) statement. |
| 7 | p^2 | n (non-squarefree). | Rebutted: impossible for a Giuga number and forbidden by the congruence itself (right side ≡ p ≢ 0 mod p^2). Reviewer found 0 hits in either range. |
| 8 | Transcription risk in the 13th published value. | Rebutted: exact factor product check passes for all 13. Reviewer flagged only a metadata label in the referee's own brief ("113-digit-class"); the value is 97 digits, and `VERIFICATION.md` correctly says 97 digits. No artifact error. |
| 9 | Novelty. | Sustained: the congruence is a one-line CRT consequence of the definition's own p^2 | (n−p) together with its p = 2 case. It is not verbatim in Wikipedia oldid 1378676030 or MathWorld, but it is not new mathematics. Already classified none by the lab. |
| 10 | Recorded trial-division hang on the 13th value. | Accepted limit: an implementation issue, not an arithmetic failure. Using the printed factorisation plus exact product check is sound; the reviewer's independent sieve corroborates the range results. |

Reviewer's own derivation (matches the lab's, kept as corroboration): Giuga at odd p gives n ≡ p (mod p^2); at p = 2 gives n ≡ 2 (mod 4); gcd(4, p^2) = 1; write n = p + k p^2; since p^2 ≡ 1 (mod 4), k ≡ 2 − p (mod 4). The reverse direction reduces the class mod p^2 and mod 4.

Final verdict: **correct** on the stated even-composite, odd-prime domain; no
counterexample up to 5,000,000 or among all 13 published Giuga values; the p = 2
and odd-n restrictions are genuinely necessary. **Novelty none** — an elementary
CRT restatement of the definition. Zero sustained objections against correctness;
one sustained novelty objection, accepted.
