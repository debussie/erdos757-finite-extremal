#!/bin/sh
# From any directory; leaves the frozen release unchanged. Requires Python 3.10+ and C++17.
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
CXX=${CXX:-g++}
cd "$ROOT"
python3 verification/verify30.py
"$CXX" -std=c++17 -O2 verification/literal30.cpp -o "$TMP/literal30"
"$TMP/literal30"
"$CXX" -std=c++17 -O2 verification/check_definition.cpp -o "$TMP/check_definition"
for f in witnesses/witness*.txt; do printf '%s: ' "$f"; "$TMP/check_definition" < "$f"; done
"$CXX" -std=c++17 -O2 verification/census_audit.cpp -o "$TMP/census_audit"
"$TMP/census_audit" catalogue/connected_le8.txt catalogue/census_certificates.txt "$TMP/minimal.txt"
cmp catalogue/minimal_candidates.txt "$TMP/minimal.txt"
python3 verification/forbidden_exact.py "$TMP/minimal.txt" "$TMP/exact.json"
printf '\nCORE CHECKS PASSED\n'
