"""Cycle 16 non-vacuity detail for the power-sum congruence probe.

Exact integers only. Prints counts and the in-domain Giuga numbers.
"""

import sys
sys.path.insert(0, "scripts")
from giuga_power_sum_predicate import _prime_divisors, is_composite, is_giuga, totient, power_sum_mod

START, END = 2, 2000

composites = [n for n in range(START, END + 1) if is_composite(n)]
giuga = [n for n in composites if is_giuga(n)]
congruent = [n for n in composites if power_sum_mod(n) == n - 1]
forward_bad = [n for n in giuga if power_sum_mod(n) != n - 1]
converse_bad = [n for n in congruent if not is_giuga(n)]

print("domain", START, END)
print("composites_in_domain", len(composites))
print("giuga_in_domain", len(giuga), giuga)
print("congruence_holders_in_domain", len(congruent), congruent)
print("forward_direction_failures", len(forward_bad), forward_bad)
print("converse_direction_failures", len(converse_bad), converse_bad)
for n in giuga:
    print("giuga_detail", n, "phi", totient(n), "Smod", power_sum_mod(n), "n-1", n - 1,
          "prime_factors", _prime_divisors(n))

# Carried-over literature facts, rechecked exactly (not lab discoveries).
published = [30, 858, 1722, 66198, 2214408306]
for n in published:
    ps = _prime_divisors(n)
    squarefree = all(n % (p * p) != 0 for p in ps)
    cond = all((n // p - 1) % p == 0 for p in ps)
    print("published", n, "factors", ps, "giuga_predicate", is_giuga(n),
          "squarefree", squarefree, "congruence_condition", cond,
          "p2_divides_n_minus_p", all((n - p) % (p * p) == 0 for p in ps))
print("note", "direct S(n) summation for published n >= 66198 is infeasible (O(n) pow calls); not attempted")
