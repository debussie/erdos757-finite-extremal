# Reproduce the research artifact

## Requirements

Python 3.10+ and a C++17 compiler. The short witness check needs only the Python standard library. The full portable checks do not require commercial solvers, API credentials or network access. Linux is the tested environment; on macOS install the Xcode command-line tools (`xcode-select --install`) if needed and use `CXX=c++`. Run the commands below from the repository root (the folder containing `README.md`). Use an isolated environment when executing research code obtained online.

## 1. Verify the frozen research snapshot

```sh
sh tools/verify_snapshot.sh
```

The script checks the original `research/SHA256SUMS.txt` and the byte identity of the top-level `Proof.pdf` with the original `research/note.pdf`. Editing the top-level README to add a DOI does not invalidate this research snapshot. Do not edit the frozen research files or their manifest.

## 2. Verify the 30-point witness

```sh
sh tools/verify30.sh
```

Expected: 27,405 quadruples, 28 APs, a maximum transfer-table value of 17 after three copies, and `PASS f(30)<=17 by explicit construction and finite transfer calculation.` The matching lower bound of 17 follows from the published Henning–Yeo theorem as applied by Ma–Tang; this script does not re-prove that theorem.

## 3. Reproduce the complete small forbidden catalogue

```sh
CXX=c++ sh tools/run_core_checks.sh
```

This compiles the independent C++ catalogue audit, verifies the explicit 16,215 positive certificates directly, enumerates the connected classes through eight edges, and checks the 17 minimal obstructions and their single-edge deletions using exact rational arithmetic. It also verifies the finite witnesses and runs the direct distance-based 30-point search. Expected: `CORE CHECKS PASSED`.

## 4. Replay all four finite exclusions

```sh
CXX=c++ sh tools/run_finite_replay.sh
```

This recompiles the reverse-star enumeration and reruns the four finite classifications. Expected abstract survivor counts at n=16,18,20,22: 7,3,0,0; the ten abstract survivors are excluded by exact progression-sparsity witnesses. Expected final line: `FINITE REPLAY PASSED`.

The separate bottom-catalogue generation, second implementation and mathematical reduction audit are documented in [the frozen finite-classification directory](research/finite_classification/README.md) and its [independent audit](research/finite_classification/independent_audit/AUDIT.md). These historical scripts are preserved in their original layout and may have additional dependencies or historical paths; run them in a scratch copy as appropriate.

## 5. Review the mathematical reductions

Read [Proof.pdf](Proof.pdf). The replay checks the calculations and evidence specified by the implementation. A successful replay does not by itself prove that the mathematical reduction or the interpretation of a program is correct. The proof note gives the justification for the reduction and exact certificates.

## Validation records

See [validation/README.md](validation/README.md) for the current release checks and links to the original-session logs. The portable entry points delegate to the unmodified verified scripts in `research/verification/` and compile temporary executables outside the archive. The original technical note is unchanged in this repackaging.
