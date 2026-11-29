#!/usr/bin/env python3
"""Independent exact-Q audit of Claude's 17 proposed forbidden 3-graphs.

No code or solver is imported from Claude's package. Enumerate midpoint
assignments, compute quotient-coordinate vectors by Fraction Gaussian
elimination, and test whether a generic rational solution has (4,5).
Extra arithmetic progressions ARE allowed: this is subhypergraph realizability.
For each one-edge deletion, also emit an explicit integer realization and
verify (4,5) directly on all four-subsets.
"""
from fractions import Fraction as F
from itertools import combinations, product
from collections import Counter
from math import gcd, lcm
from pathlib import Path
import json
import sys
import re
import time

HERE = Path(__file__).resolve().parent
LOG = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else HERE.parent / "catalogue/minimal_candidates.txt"
OUTPUT = Path(sys.argv[2]).resolve() if len(sys.argv)>2 else HERE.parent / "catalogue/forbidden_exact.json"


def quotient_coordinates(n, edges, mids):
    a = []
    for edge, mid in zip(edges, mids):
        row = [F(0) for _ in range(n)]
        for v in edge:
            row[v] = F(-2 if v == mid else 1)
        a.append(row)
    rank, pivots = 0, []
    for col in range(n):
        pivot = next((i for i in range(rank, len(a)) if a[i][col]), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        scale = a[rank][col]
        a[rank] = [x / scale for x in a[rank]]
        for i in range(len(a)):
            if i != rank and a[i][col]:
                scale = a[i][col]
                a[i] = [x - scale * y for x, y in zip(a[i], a[rank])]
        pivots.append(col)
        rank += 1
    free = [i for i in range(n) if i not in pivots]
    forms = [[F(0) for _ in free] for _ in range(n)]
    for j, v in enumerate(free):
        forms[v][j] = F(1)
    for row, v in zip(a, pivots):
        forms[v] = [-row[j] for j in free]
    return [tuple(row) for row in forms]


def sum_form(a, b):
    return tuple(x+y for x, y in zip(a, b))


def check_space(forms):
    n = len(forms)
    if len(set(forms)) != n:
        return "point coincidence", None
    sums = {}
    for i, j in combinations(range(n), 2):
        form = sum_form(forms[i], forms[j])
        if form in sums:
            return "distinct pair-sum coincidence", None
        sums[form] = (i, j)
    forced = set()
    for mid, form in enumerate(forms):
        endpoints = sums.get(tuple(2*x for x in form))
        if endpoints is not None:
            forced.add(tuple(sorted((*endpoints, mid))))
    used_pairs = set()
    for edge in forced:
        for pair in combinations(edge, 2):
            if pair in used_pairs:
                return "forced APs overlap in two points", None
            used_pairs.add(pair)
    return "realizable", sorted(forced)


def literal_witness(forms, edges, forced):
    # Each forbidden equality is a nonzero rational polynomial in T. A finite
    # choice avoiding all their roots exists; every proposed choice is checked.
    n, dim = len(forms), len(forms[0])
    for base in range(2, 10001):
        free = [base**i for i in range(dim)]
        values = [sum(x*y for x, y in zip(form, free)) for form in forms]
        den = lcm(*(x.denominator for x in values))
        vals = [int(x * den) for x in values]
        lo = min(vals)
        vals = [v-lo for v in vals]
        common = gcd(*vals)
        vals = [v//common for v in vals]
        if len(set(vals)) != n:
            continue
        if any(len({abs(vals[a]-vals[b]) for a,b in combinations(q,2)}) < 5
               for q in combinations(range(n),4)):
            continue
        actual = [e for e in combinations(range(n),3)
                  if any(vals[a]+vals[c] == 2*vals[b]
                         for b in e for a,c in [tuple(v for v in e if v != b)])]
        if actual != forced:
            continue
        assert set(edges) <= set(actual)
        return vals
    raise RuntimeError("deterministic projection attempts exhausted")


def realizability(n, edges, want_witness=True):
    rejected = Counter()
    assignments = 0
    for mids in product(*edges):
        # Distinct 3-APs cannot have the same midpoint in a weak Sidon set.
        if len(set(mids)) != len(mids):
            rejected["repeated midpoint"] += 1
            continue
        assignments += 1
        forms = quotient_coordinates(n, edges, mids)
        status, forced = check_space(forms)
        if status != "realizable":
            rejected[status] += 1
            continue
        ans = {"realizable": True, "assignments_tested": assignments,
               "rejections": dict(rejected), "midpoints": mids,
               "forced_APs": forced}
        if want_witness:
            ans["integer_coordinates_by_original_label"] = literal_witness(forms, edges, forced)
        return ans
    return {"realizable": False, "assignments_tested": assignments,
            "rejections": dict(rejected)}


def main():
    started = time.monotonic()
    configs = []
    for line in LOG.read_text().splitlines():
        n, *v = map(int, line.split())
        edges = [tuple(v[i:i+3]) for i in range(0, len(v), 3)]
        tokens = " ".join("".join(chr(97+x) for x in e) for e in edges)
        configs.append((n, edges, tokens))
    assert len(configs) == 17
    results = []
    for idx, (n, edges, tokens) in enumerate(configs, 1):
        t0 = time.monotonic()
        forbidden = realizability(n, edges)
        assert not forbidden["realizable"], (idx, forbidden)
        deletions = []
        for k in range(len(edges)):
            smaller = edges[:k] + edges[k+1:]
            result = realizability(n, smaller)
            assert result["realizable"], (idx, k)
            deletions.append({"removed_edge": edges[k], **result})
        results.append({"index": idx, "n": n, "m": len(edges), "edge_tokens": tokens,
                        "nonrealizability": forbidden, "one_edge_deletions": deletions,
                        "elapsed_seconds": time.monotonic()-t0})
        print(f"{idx:02d}/17 n={n} m={len(edges)}: forbidden; all {len(edges)} one-edge deletions literal-verified; {time.monotonic()-t0:.3f}s", flush=True)
        OUTPUT.write_text(json.dumps({
            "scope": "17 minimal candidates produced by independent census_audit.cpp; this stage verifies nonrealizability and all one-edge deletions",
            "arithmetic": "fractions.Fraction over Q",
            "elapsed_seconds": time.monotonic()-started,
            "configurations_completed": len(results), "results": results}, indent=2)+"\n")
    print(f"ALL 17 PASSED; total {time.monotonic()-started:.3f}s", flush=True)


if __name__ == "__main__":
    main()
