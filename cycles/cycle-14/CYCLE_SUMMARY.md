# Cycle 14 summary

Candidate advanced: Giuga (secondary). Erdős–Straus not advanced; see
`FEASIBILITY.md`. No heavy compute, formalisation or infrastructure.

Claim G8 proved: for composite n, n is Giuga iff p² | (n − p) for every prime
p | n. Two-line algebraic restatement of the defining congruence, with
corollaries n ≡ 2 (mod 4) if even, n ≡ 3 (mod 9) if 3 | n, n ≡ 30 (mod 36) if
6 | n, and n > p² for every prime p | n (generalising G6).

Six exact probes, all zero failures: congruence implication, criterion
equivalence on squarefree composites, the two mod corollaries, the size
remark (each n = 2..200000), and the five published Giuga numbers. Python
3.14.6, int only. Blind referee independently searched n ≤ 10^6 with no
squarefree filter: 0 disagreements; verdict correct, novelty nil.

Literature: Wikipedia lead states the equivalence verbatim. Novelty: none.

Status: verified correct as a restatement of the definition; not novel; no
formalisation, peer review, submission, preprint or public release.

Repo: giuga-prime-congruence-20261129T0803Z (private).
