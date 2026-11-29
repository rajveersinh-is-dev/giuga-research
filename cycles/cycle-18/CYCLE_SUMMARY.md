# Cycle 18 summary (2026-11-29)

- Candidate: Giuga numbers (secondary standing candidate). Erdos-Straus not
  advanced; see FEASIBILITY.md. No heavy compute, formalisation or large
  infrastructure.
- Advanced claim G12: for composite n >= 4, n is Giuga iff
  S(n) = sum_{p|n} n/p == 1 (mod n). Proof: Giuga implies squarefree (G1);
  reducing S modulo each p gives S == n/p == 1 (mod p), CRT lifts to mod n.
  Converse: S == 1 mod p rules out p^2 | n, then gives n/p == 1 (mod p).
- Advanced claim G13: for Giuga n, sum (n/p)^k == 1 (mod n) for all k >= 1,
  and sum f(n/p) == f(1) (mod n) for integer polynomials f with f(0)=0.
  Same CRT reduction. No converse for k >= 2 is asserted.
- Exact checks (Python 3.14.6, int only, trial division / exact products):
  equivalence 199999/199999, k=2 implication 199999/199999, polynomial
  implication 199999/199999, prime-power control 199999/199999 on n=2..200000;
  first five published 5/5, all 13 published 13/13 (both S and Q_2).
  Non-vacuous at 30, 858, 1722, 66198. sympy 1.14.0 installed, unused.
- Failed checks recorded: first equivalence probe did not exclude primes and
  reported 17984 failures (exactly pi(200000), all primes); predicate fixed
  to composite domain and rerun with 0 failures. Four probe invocations also
  failed at redirection because the cycle-18 folder did not yet exist; no
  arithmetic ran in those processes; folder created and probes rerun.
- Blind review: 5 rebutted, 1 finite-evidence limit, 2 novelty sustained
  (correct), 0 sustained correctness. Referee independently derived both
  directions and the k >= 1 extension. Verdict correct, novelty none.
- Literature: Wikipedia "Giuga number" oldid 1378676030, fetched 2026-11-29,
  states sum 1/p - prod 1/p in N and the Grau-Oller-Marcen n' = an+1 form;
  G12 is that classical criterion multiplied by n. Novelty none. Primary
  papers not read.
- Repo: no new repo. Per standing rule all Giuga work is committed into the
  single private repo rajveersinh-is-dev/giuga-research. INDEX.md gets no new
  Giuga row; a snapshot is committed into that repo.
- Status: verified, novelty none; Giuga conjecture open. No submission,
  preprint or public release.
