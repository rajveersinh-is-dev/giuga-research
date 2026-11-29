"""Probe the published-value predicates and emit exact_probe-style JSON."""

import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))

from giuga_reciprocal_congruence_predicate import (  # noqa: E402
    known_reciprocal_congruence,
    published_reciprocal_congruence,
)

for label, fn, count in [
    ("known_reciprocal_congruence", known_reciprocal_congruence, 5),
    ("published_reciprocal_congruence", published_reciprocal_congruence, 13),
]:
    passed = 0
    failures = []
    for k in range(count):
        ok, detail = fn(k)
        if ok:
            passed += 1
        else:
            failures.append({"k": k, "detail": detail})
    print(json.dumps({
        "predicate": label,
        "tested": count,
        "passed": passed,
        "failed": len(failures),
        "first_failures": failures[:20],
    }, sort_keys=True))
