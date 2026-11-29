#!/bin/sh
# builds all C++ programs of round 3 (g++ >= 9, C++17).  Run from the top directory of the archive.
set -e
for p in peel_enum brute_lin canon_tool count_L gen_connected realize_lab check_definition; do
  g++ -O2 -std=c++17 -o bin_$p src/$p.cpp
done
echo "built: $(ls bin_* | tr '\n' ' ')"
