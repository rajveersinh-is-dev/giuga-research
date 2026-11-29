"""Cycle 17 non-vacuity and spot-residue details (exact ints only)."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from giuga_predicates import distinct_primes, is_giuga_condition, prime_factors
from giuga_even_prime_crt_predicate import crt_residue, crt_holds_at_all_odd_primes

N = 200000
even_giuga = []
fires = []
crt_but_not_giuga = []
two_mod_four = 0
for n in range(2, N + 1):
    if n % 2:
        continue
    if n % 4 == 2:
        two_mod_four += 1
    if is_giuga_condition(n):
        even_giuga.append(n)
        for p in distinct_primes(prime_factors(n)):
            if p != 2:
                fires.append((n, p, n % (4 * p * p), crt_residue(p)))
    ok, _ = crt_holds_at_all_odd_primes(n)
    if n >= 4 and n % 4 == 2 and ok and not is_giuga_condition(n):
        crt_but_not_giuga.append(n)

print("range: 2..%d even n" % N)
print("even n with n%%4==2:", two_mod_four)
print("even Giuga numbers:", even_giuga)
print("number of (n, odd p) antecedent fires:", len(fires))
print("fires:", fires)
print("even composite n with CRT class holding but NOT Giuga:", crt_but_not_giuga)
for p in (3, 5, 7, 41):
    print("p=%d: residue %d modulo %d" % (p, crt_residue(p), 4 * p * p))
