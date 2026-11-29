# Finite extremal values and forbidden configurations for Erdős problem 757

**Research artifact v1.0.0 — AI-assisted, not human peer reviewed.**

We investigate finite $(4,5)$-sets and the size of their largest Sidon subsets. Every four points in a $(4,5)$-set determine at least five distinct positive pairwise distances. Let $h(A)$ be the largest size of a subset of $A$ whose positive pairwise distances are all distinct, and let $f(n)$ be the minimum of $h(A)$ over such sets with $n$ points.

An explicit integer construction and a published transversal bound give

$$f(30)=17.$$

We also give a complete computer-assisted classification, through eight edges, of the minimal forbidden linear three-uniform hypergraphs for arithmetic progressions in $(4,5)$-sets. This is a finite and structural study related to [Erdős problem #757](https://www.erdosproblems.com/757), not a solution of the general problem.

## Read the result

- [Proof note (7 pages)](Proof.pdf): mathematical arguments, the explicit 30-point construction, the finite classifications, forbidden configurations and references.
- [Reproduction guide](REPRODUCE.md): short witness check, complete small-catalogue verification and finite-classification replay.
- [Certificate and evidence index](CERTIFICATES.md): explicit witnesses, minimal forbidden configurations, exact rational checks and computational records. All evidence is included in this repository and source ZIP.
- [Cross-model review and limitations](review/REVIEW.md): Claude's original contributions and ChatGPT's independent audits.
- [Validation records](validation/README.md): frozen computational checks and release-layout validation.

https://doi.org/10.5281/zenodo.24651310

## Proof strategy

The 30-point witness is formed by three affinely related copies of a 12-point construction. A seven-state transfer table and direct distance-based search establish that its largest Sidon subset has exactly 17 points. The published Henning–Yeo inequality, as applied by Ma and Tang, gives the matching lower bound for all 30-point $(4,5)$-sets.

The finite classifications use a reduction to linear, F7-free arithmetic-progression hypergraphs. Maximum-degree peeling leads to subcubic intersection graphs, which are enumerated using matching bounds. Exhaustive reverse-star reconstruction excludes the proposed smaller Sidon numbers, either directly or by exact progression-sparsity obstructions. The upper-bound witnesses are verified separately from their classification code.

For the small forbidden-configuration catalogue, connected linear three-uniform hypergraphs are enumerated through eight edges. Positive instances have explicit integer witnesses. Exact rational midpoint equations and forced-equality checks establish nonrealizability of each minimal forbidden configuration; every one-edge deletion has a verified realization.

| Finite value | Status |
|---|---|
| $f(16)=10$ | Independent computational reproduction of an overlapping public result |
| $f(18)=11$ | Independent computational reproduction of an overlapping public result |
| $f(20)=12$ | Independent computational reproduction of an overlapping public result |
| $f(22)=13$ | Independent computational reproduction of an overlapping public result |
| $f(30)=17$ | Explicit witness and published lower bound; no claim of priority |

| Forbidden-configuration catalogue | Count |
|---|---:|
| Connected linear hypergraph classes, 1–8 edges | 16,617 |
| Classes with verified positive realizations | 16,215 |
| Classes with no realization | 402 |
| Minimal forbidden configurations | 17 |
| Minimal forbidden configurations satisfying AP sparsity | 9 |

The classification concerns containment as a subhypergraph, not necessarily induced containment. For saturated sets of size $n$, a separate determinant argument gives an affine integer realization of diameter at most $2^{n-2}$. The four finite reproductions, together with Henning–Yeo, exclude a construction of density strictly below $5/9$ on fewer than 29 points.

## Independent AI review

This was human-directed research conducted with ChatGPT (OpenAI) and Claude (Anthropic). Claude produced the 30-point witness, finite reconstruction method and initial small-hypergraph catalogue. ChatGPT independently verified the 30-point witness, derived additional structural reductions, regenerated the bottom-graph catalogues, replayed the finite exclusions, independently enumerated the complete small-hypergraph catalogue, checked every positive certificate directly and verified the 17 minimal obstructions over the rationals.

The preserved publication checks are available in `research/logs/`. The original technical note and its evidence files are kept unchanged in `research/`; the present repository layout adds public-facing documentation and portable entry points only. See the [validation records](validation/README.md) for the distinction between original-session and new packaging checks.

## Scope and review boundary

- The broader Erdős constant remains unresolved. The density $17/30$ is below the $4/7$ upper bound in Ma and Tang's paper, but does not improve the separately reported October 2026 upper bound $5/9$.
- The universal lower bound used for $f(30)$ is imported from published work. The full original Henning–Yeo proof was not independently re-proved here.
- The finite exclusions at 16, 18, 20 and 22 points overlap publicly reported results. No claim of mathematical priority is made for any result in this repository.
- The forbidden-configuration result is exhaustive through eight edges, not a characterization at arbitrary sizes. The computations and their mathematical reductions remain open to human expert review.
- The 29- and 31-point searches are unfinished and are not theorem claims in this release. Historical collaborator files may discuss other exploratory findings that are not part of the independently audited results.
- AI collaboration and cross-model reproduction are not human peer review, formal proof-assistant verification or an endorsement by the model providers.

Readers are invited to report errors, reproduction failures or missing literature through repository issues, with exact filenames, commands or counterexamples where possible.

## References and provenance

1. [Erdős problem #757](https://www.erdosproblems.com/757).
2. A. Gyárfás and J. Lehel, Journal of Combinatorial Theory, Series B 64 (1995), 108–118. <https://doi.org/10.1006/jctb.1995.1028>
3. M. A. Henning and A. Yeo, *Affine Planes and Transversals in 3-Uniform Linear Hypergraphs*, Graphs and Combinatorics 37 (2021), 867–890.
4. Ma–Tang, [arXiv:2602.23282v2](https://arxiv.org/abs/2602.23282v2), Lemma 2.4 and Theorems 1.5 and 5.3.
5. [Optimization constants, entry C5b](https://teorth.github.io/optimizationproblems/constants/5b.html).
6. [October 2026 reader construction and computational review](https://www.erdosproblemaday.com/day/757-reader-five-ninths-refereed).
7. [Overlapping computational project](https://github.com/fortunto2/erdos-757-sidon45).

See [rights and provenance](RIGHTS.md) for redistribution and licensing considerations, and [publication instructions](SUBMISSION.md) for deposition and submission. The top-level documentation governs the current release layout and review status.
