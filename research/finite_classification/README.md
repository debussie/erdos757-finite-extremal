# Finite classifications (16, 18, 20, 22)

The publication claims only the four completed finite classifications. The original Round 3 source is retained here, and the original complete received archive is in `../provenance/` (including exploratory computations not certified by this release). The `data/H_*.txt` files are the original abstract survivor lists. The fresh replay outputs and comparison are in `../logs/finite_replay/`.

Run `sh ../verification/run_finite_replay.sh` from this directory or use the path from the repository root. The reconstruction uses the original `src/peel_enum.cpp`, whose 26-vertex limit is sufficient for all four targets but **must not be used for the 29- or 31-vertex searches**. `src/peel_check.py` is the earlier separate implementation (requires NetworkX and SciPy). `logs/compare_implementations.log` and other original logs preserve the historical comparison. The independent input-catalogue proof, source and data are in `independent_audit/`.

For a second check of the bottom catalogues, from the repository root: `python3 finite_classification/independent_audit/compare_independent.py finite_classification`. To regenerate the catalogue itself use `python3 finite_classification/independent_audit/independent_bottoms.py` in a disposable copy, as it writes its JSON output in place.
