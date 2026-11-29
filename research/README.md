# Finite extremal values and forbidden configurations for Erdős problem 757

**Technical note v1.0 — AI-assisted, unrefereed, prepared for human review.**

For a finite (4,5)-set A, every four points determine at least five distinct positive pairwise distances. Let h(A) be the largest size of a Sidon subset (all positive distances distinct), and f(n) the minimum h(A) for |A|=n.

## Results and limits

- **f(30) = 17.** An explicit 30-point integer set, with a short seven-state transfer-matrix check and a separate literal-distance checker. The lower bound is inherited from the published Henning–Yeo theorem as applied by Ma–Tang. The density 17/30 improves the 4/7 construction in their paper, but **does not improve the October 2026 reported bound 5/9**.
- **17 minimal forbidden configurations:** complete computational characterization of which finite linear 3-uniform hypergraphs with at most eight edges occur as subhypergraphs (not necessarily induced) of an arithmetic-progression hypergraph of a (4,5)-set. Independent canonical enumeration agrees on all 16,617 connected classes; all 16,215 positive certificates and all 17 minimal negatives have been freshly checked. Nine minimal negatives obey AP sparsity.
- **Finite reproductions:** f(16)=10, f(18)=11, f(20)=12, f(22)=13. Overlapping exclusions are reported at https://github.com/fortunto2/erdos-757-sidon45. We claim no priority. These, with Henning–Yeo, exclude strict improvements on 5/9 on fewer than 29 points.
- **Structural reductions:** saturated n-point sets have an affine integer representation of diameter at most 2^(n−2); a local inequality follows from the published transversal bound.

The broader constant is unresolved. The separate 29- and 31-point investigations are unfinished and excluded from all theorem claims. Neither bibliographic priority nor human peer review is established. The full original Henning–Yeo proof was not re-proved in this project. Historical files in `provenance/` are not an assertion that every exploratory claim has been independently certified.

## Read and reproduce

1. `note.pdf` — seven-page technical note, including proofs, explicit coordinates, transfer table, catalogue and references. `note.tex` is its LaTeX source.
2. `python3 verification/verify30.py` — standard library only, short check of the 30-point witness.
3. `sh verification/run_core_checks.sh` — C++17 compiler (`g++` or set CXX), Python 3.10+; regenerates the complete small catalogue independently, verifies all positive witnesses, decides the minimal negative cases over the rationals, runs direct distance checks. No SciPy, network access or solver needed. Compiles to a temporary directory; leaves the archive unchanged.
4. `sh verification/run_finite_replay.sh` — recompiles the original reconstruction code and reruns all four finite classifications; verifies output lists and their exact sparsity obstructions. See `finite_classification/README.md` for the other implementation and separate bottom catalogue generator.
5. `shasum -a 256 -c SHA256SUMS.txt` (macOS), or `sha256sum -c SHA256SUMS.txt` (Linux) from the release root, before modifying files. `logs/` holds fresh validation logs; `catalogue/` includes the complete catalogue, integer witnesses and exact obstruction/deletion evidence.

## Literature and attribution

- Gyárfás–Lehel, JCTB 64 (1995), 108–118, doi:10.1006/jctb.1995.1028.
- Henning–Yeo, Graphs and Combinatorics 37 (2021), 867–890.
- Ma–Tang, [arXiv:2602.23282v2](https://arxiv.org/abs/2602.23282v2), Lemma 2.4 and Theorems 1.5, 5.3.
- [Optimization constants, entry C5b](https://teorth.github.io/optimizationproblems/constants/5b.html).
- [October 2026 reader construction and computational review](https://www.erdosproblemaday.com/day/757-reader-five-ninths-refereed).
- [Overlapping computational project](https://github.com/fortunto2/erdos-757-sidon45).

This is human-directed research coordinated by Kenny Choi, with ChatGPT (OpenAI) and Claude (Anthropic). Claude found the 30-point witness, developed the finite reconstruction and initial forbidden catalogue. ChatGPT independently checked the witness, developed additional reductions, and performed independent catalogue completeness and certificate audits. The note and code are AI-assisted; authorship and all claims require human review before deposition. See `RIGHTS.md` and `SUBMISSION.md`.

**Archival record:** [insert version-specific Zenodo DOI after publication].
