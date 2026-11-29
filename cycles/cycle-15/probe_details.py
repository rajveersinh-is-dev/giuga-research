"""Non-vacuity and witness details for cycle 15 (int only)."""
import json
import sys

sys.path.insert(0, "scripts")
from giuga_odd_cofactor_predicate import _prime_divisors, is_giuga

engine_fired = 0
tight = 0
first_fired = []
first_tight = []
odd_giuga_seen = []
for n in range(3, 200001, 2):
    ps = _prime_divisors(n)
    if len(ps) < 2:
        continue
    fired = False
    for p in ps:
        q = n // p
        if (q - 1) % p == 0:
            fired = True
            assert (q - 1) % (2 * p) == 0 and q >= 2 * p + 1
            if q == 2 * p + 1:
                tight += 1
                if len(first_tight) < 10:
                    first_tight.append({"n": n, "p": p, "cofactor": q})
    if fired:
        engine_fired += 1
        if len(first_fired) < 10:
            first_fired.append(n)
    if is_giuga(n):
        odd_giuga_seen.append(n)

known = [30, 858, 1722, 66198, 2214408306]
known_check = []
for n in known:
    ps = _prime_divisors(n)
    known_check.append({
        "n": n,
        "even": n % 2 == 0,
        "giuga": is_giuga(n),
        "p2_divides_n_minus_p": all((n - p) % (p * p) == 0 for p in ps),
        "primes": ps,
    })

print(json.dumps({
    "domain": "odd composite n in [3,200000]",
    "engine_antecedent_fired_n": engine_fired,
    "first_n_where_antecedent_fires": first_fired,
    "tight_cofactor_cases_n": tight,
    "first_tight_cases": first_tight,
    "odd_giuga_numbers_seen": odd_giuga_seen,
    "known_giuga_checks": known_check,
}, sort_keys=True))
