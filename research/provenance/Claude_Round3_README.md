# Erdős #757 — round 3 research files (Assignment 003: the 22-point target)

Start with `REPORT.md`. Everything quoted there can be regenerated with the commands below.
Requirements: g++ (C++17), Python 3 with numpy, scipy (HiGHS) and networkx. No other packages.
All run times are for one core of an ordinary machine.

## Build

    ./build.sh

## Main result: no 22-point (4,5)-set with h = 12

    python3 src/peeltypes.py 22 20 10              # the degree sequences left by the counting (also m = 19, 18, ...)
    python3 src/classify_n.py 22 10 data/H_22_tau10.txt        # first implementation, about 10 s -> 0 classes
    for m in 18 19 20; do python3 src/peel_check.py 22 $m 10; done   # second implementation, about 1 min -> 0
    python3 src/compare_impl_logs.py logs/classify_22_all.log -- logs/check_22.log
    python3 src/f7_unrealisable.py                 # F7 cannot occur in a (4,5)-set (exact)
    python3 src/make_witnesses.py                  # explicit sets with h = 10, 11, 12, 13 at n = 16, 18, 20, 22
    ./bin_check_definition < witnesses/witness_n22_h13.txt     # stand-alone check from the definitions

## Validation of the enumerator

    python3 src/validate_peel.py 12 10 4 5         # peeling method = reference enumeration (105 854 and 329 classes)
    python3 src/validate_peel.py 13 11 5 6         # 395 530 classes; about 15 min, 2 GB of memory
    python3 src/validate_check.py 12 10 5          # second implementation = reference (228 F7-free classes)
    python3 src/check_L_lists.py "7 3 1" "8 6 2" "8 7 2" "9 10 3"    # bottom graphs: orbit count = labelled count

## Other sizes, realisation, census

    python3 src/classify_n.py 20 9 data/H_20_tau9.txt          # 0 classes            (f(20) = 12)
    python3 src/classify_n.py 18 8 data/H_18_tau8.txt          # 3 classes, none sparse (f(18) = 11)
    python3 src/classify_n.py 16 7 data/H_16_tau7.txt          # 7 classes, none sparse (f(16) = 10)
    python3 src/classify_n.py 14 6 data/H_14_tau6.txt          # 61 classes
    python3 src/realize_all.py 14 6 data/H_14_tau6.txt data/sets_14_h8.txt    # 2 910 sets, about 10 min
    python3 src/classify_n.py 10 4 data/H_10_tau4.txt          # 83 classes
    python3 src/realize_all.py 10 4 data/H_10_tau4.txt data/sets_10_h6.txt    # 6 644 rigid sets, about 2 min
    python3 src/compare_census10.py <round-1 file sat_r8_alpha6.txt> data/sets_10_h6.txt
    ./bin_gen_connected 8 > data/connected_le8.txt             # all connected linear 3-graphs with <= 8 edges
    ./bin_realize_lab 1 1 < data/connected_le8.txt > data/connected_le8_sub.txt
    python3 src/forbidden_census.py data/connected_le8.txt data/connected_le8_sub.txt
    python3 src/census_verify.py data/connected_le8.txt data/census_certificates.txt
    python3 src/hy_equality_scan.py 18             # Henning-Yeo equality, all edge numbers, n <= 18

`compare_census10.py` needs `data/sat_r8_alpha6.txt` from the round-1 archive (not repeated here; the
comparison log is in `logs/compare_census10.log`).

## File formats

- `data/H_<n>_tau<t>.txt`: one hypergraph per line, `H a b c a b c ...  # m=<edges> type <degree sequence>`
  (canonical vertex labelling).
- `data/sets_<n>_h<h>.txt`: `SET H<i> m=<m> h=<h> : x_1 ... x_n` — a rigid (4,5)-set in canonical integer
  form up to affine maps, with the index of its hypergraph in the corresponding H-file;
  `FAMILY ... dim=<d> sample : ...` — one sample point of a non-rigid labelling.
- `data/census_certificates.txt`: `<edges> | <integers>` — a configuration and a (4,5)-set containing it
  (vertex v is the v-th integer).
- `witnesses/witness_n<n>_h<h>.txt`: one set per file.

## Source files

| file | purpose |
|---|---|
| `src/peeltypes.py` | counting bound: which degree sequences and bottoms are possible (Lemmas 2.3, 2.4) |
| `src/peel_enum.cpp` | exhaustive "bottom + stars" enumeration with exact minimum transversals (first implementation) |
| `src/peel_drive.py`, `src/classify_n.py` | bottom graphs, driver, classification for given n and τ |
| `src/canon.h`, `src/canon_tool.cpp` | canonical form of a 3-graph; sparseness test |
| `src/peel_check.py` | second, independent implementation of the classification |
| `src/brute_lin.cpp`, `src/validate_peel.py`, `src/validate_check.py` | reference enumeration and validation runs |
| `src/count_L.cpp`, `src/check_L_lists.py` | labelled count of bottom graphs; orbit-count check |
| `src/compare_impl_logs.py` | level-by-level comparison of the two implementations |
| `src/realize_lab.cpp`, `src/realize_all.py`, `src/realize.py` | exact realisability, explicit sets, verification |
| `src/gen_connected.cpp`, `src/forbidden_census.py`, `src/census_verify.py` | census of forbidden configurations |
| `src/hy_equality_scan.py` | equality in Henning–Yeo |
| `src/f7_unrealisable.py` | F7 is not realisable in a (4,5)-set |
| `src/make_witnesses.py`, `src/check_definition.cpp` | witness sets and the definition-only checker |
| `src/describe_classes.py`, `src/compare_census10.py`, `src/hyp_tools.py` | small utilities |
| `src/core.py`, `src/structs.py` | round-1 modules reused unchanged (definitions, independence solvers, exact solving) |
