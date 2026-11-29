#!/bin/sh
# Fresh build and replay of all four finite exclusions; leaves archive unchanged.
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
CXX=${CXX:-g++}
cp -R "$ROOT/finite_classification/src" "$TMP/src"
cd "$TMP"
"$CXX" -std=c++17 -O2 src/peel_enum.cpp -o bin_peel_enum
for pair in '16 7' '18 8' '20 9' '22 10'; do
    set -- $pair
    python3 src/classify_n.py "$1" "$2" "$TMP/H_$1.txt" > "$TMP/n$1.log"
    tail -1 "$TMP/n$1.log"
done
python3 "$ROOT/verification/check_finite_outputs.py" "$TMP"
printf '\nFINITE REPLAY PASSED\n'
