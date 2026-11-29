# Erdős problem #757 — round 3 report (Research Assignment 003)

Scope: decide whether a 22-point (4,5)-set with largest Sidon subset of size 12 exists.
Every statement below is marked **[proved]** (complete written argument), **[computed]** (exhaustive
exact computation; code and logs included; a second implementation and validation runs are described in
section 6) or **[observed]** (pattern in data, no claim of generality). There are no heuristic searches
in this round.

Notation. A is a finite (4,5)-set, n = |A|, H(A) its 3-uniform hypergraph of 3-term progressions,
m the number of progressions, τ the transversal number, h(A) = α(H(A)) = n − τ. f(n) = min h(A).
F7 is the hypergraph {012, 034, 056, 135, 246}. "Sparse" means: every k ≥ 1 edges span at least k + 2
vertices. HY is the Henning–Yeo inequality 17τ ≤ 5n + 3m for linear F7-free 3-graphs; its slack is
s = 5n + 3m − 17τ.

## 0. Summary

1. **The 22-point target does not exist.** No linear, F7-free 3-uniform hypergraph with 22 vertices and
   at most 20 edges has transversal number 10. Hence every 22-point (4,5)-set contains a Sidon subset of
   13 points, and **f(22) = 13** (an explicit 22-point set with h = 13 is given). The benchmark 6/11
   cannot be reached with 22 points. The argument does not use the Henning–Yeo theorem; it uses only
   linearity, F7-freeness and m ≤ n − 2, plus an exhaustive computation that takes about 10 seconds.
   [computed; reduction proved]
2. The same program, run for the neighbouring even sizes, gives **f(16) = 10, f(18) = 11, f(20) = 12**.
   In particular **no 20-point (4,5)-set has h = 11**. The 20-point case was assigned to ChatGPT; I did
   not investigate it separately. The result is a by-product of the identical run (2 seconds) and is
   reported so that it can be checked against ChatGPT's work. [computed]
3. Consequence: **a (4,5)-set with h/n < 5/9 must have at least 29 points.** The sizes not yet excluded
   are 29, 31, 33, 35, 37, 38, 39, 40, … (table in section 7). [proved from 1, 2 and HY]
4. Audit of the round-2 package: the determinant bound, the separator strengthening and the local
   Henning–Yeo inequality are all correct. One wording slip, no mathematical error (section 1).
5. Equality in Henning–Yeo. I could not obtain the original proof (the paper is behind the Springer
   paywall and has no preprint). Working from the statement alone: for n ≤ 24 vertices and m ≤ n edges
   **no** linear F7-free 3-graph attains equality, and for n ≤ 22 (again m ≤ n) the only ones with slack 1
   are a single edge and two hypergraphs with 9 vertices and 8 edges (section 4.4). [computed]
6. New structural data produced on the way [computed]:
   - the complete list of 14-point (4,5)-sets with h = 8: **2 910 sets** up to affine equivalence, in 9
     hypergraph types (only two such sets were known to us before);
   - an independent re-derivation of the 6 644 saturated 10-point sets with h = 6; the list is identical
     to the round-1 census, which was obtained by a different method;
   - a census of forbidden configurations: a linear 3-graph with at most 8 edges occurs inside the
     progression hypergraph of some (4,5)-set if and only if it avoids **17 minimal configurations**
     (F7 is the smallest; the 3 × 3 grid is another). I have not searched the literature for these.

Nothing in this round improves the constant 5/9 or 9/17. What changes is the map of where an
improvement of the upper bound can still be found.

## 1. Audit of the round-2 package (Task 1)

The package was treated as data. None of its code was executed. All three statements were re-derived.

**1.1 Determinant bound — correct.** For a (4,5)-set with points x_0 < … < x_{n−1}, each progression has
its own midpoint (weak Sidon), so the m equations 2x_i = x_{a_i} + x_{c_i} (a_i < i < c_i) have one
equation per midpoint i. With the non-midpoints ("roots") fixed, the matrix M has rows
2e_i − e_{a_i} − e_{c_i} = (e_i − e_{a_i}) + (e_i − e_{c_i}), root columns dropped.

- M is non-singular (maximum principle, as stated in the package).
- Expanding det M by rows gives 2^m terms, one for each choice of one endpoint f(i) ∈ {a_i, c_i} per
  midpoint. A term is det(I − P_f). If the map f has a cycle among midpoints, the rows of the cycle sum to
  zero and the term is 0. Otherwise the midpoints can be ordered so that I − P_f is triangular with unit
  diagonal and the term is 1. So D = det M is the number of cycle-free choices and 1 ≤ D ≤ 2^m.
  (The choice f = a is always cycle-free, as is f = c, so in fact D ≥ 2 when m ≥ 1.)
- Saturated case (m = n − 2, roots are the two extremes, set to 0 and 1): the right-hand side is a 0/1
  vector, Cramer's rule gives x_i = D_i/D with integers D_i, and all x_i lie in [0, 1]. So D·A is an
  integer set of diameter D ≤ 2^(n−2). For n = 22 the bound is 1 048 576.
- Non-saturated case with three roots: the projection w ↦ w_2 + (2D+1)w_3 is injective on all the
  difference vectors that matter, because their w_2-component is at most 2D in absolute value. The
  package says "first coordinate difference" here; it is the w_2-coordinate. The conclusion (diameter at
  most D(2D+1)) is right.

Check against data: the primitive integer forms of all 6 644 saturated 10-point sets and all 2 910
saturated 14-point sets found in this round have diameters 66–252 (bound 256) and 314–3 960 (bound
4 096) (`logs/determinant_bound_check.log`).

The bound was not needed in the end: the 22-point target fails before any coordinates are involved.

**1.2 Separator strengthening — correct** (conditional on HY and on Proposition 8 of round 1).
I checked each case: the inequalities f(k) ≥ k/2 + 1 (k even) and f(k) ≥ (k + 3)/2 (k odd, k ≥ 5; k = 5
by the direct argument) follow from HY; the three-point side is excluded in both sub-cases (side is / is
not a progression), using linearity for the single possible progression {p, q, x}; the cut-vertex
argument is complete, including the sides of size 1 and 3. Remark: for even n the hypothesis
h = n/2 + 1 means h = HY(n), which requires n ≤ 22. By section 4 such sets exist only for n ≤ 14, and
for n = 10 and 14 they are now completely listed. The proposition therefore concerns n ≤ 14 only.

**1.3 Local Henning–Yeo inequality — correct.** For a vertex set U, τ(H) ≤ |U| + τ(H − U), and HY
applied to H − U without its isolated vertices gives 3e(U) + 5i(U) − 12|U| ≤ s. The listed consequences
(maximum degree ≤ 4 for s ≤ 2; neighbours of a pendant vertex have degree ≤ 2 for s ≤ 1; no edge with
two pendant vertices in a saturated set; a degree-2 vertex has at most one pendant neighbour for s ≤ 3)
are correct. They remain valid tools for larger sizes with small slack (section 7).

## 2. Structure of a hypothetical 22-point example (Task 2)

**Source situation.** Henning–Yeo, "Affine Planes and Transversals in 3-Uniform Linear Hypergraphs",
Graphs and Combinatorics 37 (2021) 867–890, is not openly available. I could read the statement and the
abstract only. I therefore cannot report what their proof says about equality. Everything below is
derived independently, and Theorem A does not depend on their theorem.

Throughout, H is a linear 3-uniform hypergraph, H − v deletes v and its edges.

**Lemma 2.1 [proved].** τ(H − v) ≥ τ(H) − 1, and deleting an edge lowers τ by at most 1.

**Lemma 2.2 (bottom) [proved].** If every vertex of B has degree ≤ 2, let L be the intersection graph of
B (vertices = edges of B, adjacent when they meet). L is simple with maximum degree ≤ 3 and has one edge
per degree-2 vertex of B. Then τ(B) = m(B) − ν(L).
*Proof.* A maximum matching of L gives ν common vertices covering 2ν edges; one more vertex for each
remaining edge. Conversely, in a transversal X assign every edge to one vertex of X containing it; the
vertices receiving two edges form a matching of L, so |X| ≥ m − ν. ∎

**Lemma 2.3 (peeling) [proved].** Let τ(H) = t. Delete a vertex of maximum degree as long as the maximum
degree is ≥ 3. Let w_1, …, w_a be the deleted vertices and d_1 ≥ … ≥ d_a ≥ 3 their degrees at the time
of deletion. The remainder B has maximum degree ≤ 2, n − a vertices, M = m − Σd_i edges and
τ(B) ≥ t − a. With L as in Lemma 2.2:

  ν(L) ≤ M − t + a   and   |E(L)| ≥ 3M − (n − a).

(The second inequality counts the non-isolated vertices of B, 3M − |E(L)|.)

**Lemma 2.4 (edge bound) [proved].** A graph on M vertices with maximum degree ≤ 3 and matching number
≤ ν_0 has at most ĝ(M, ν_0) edges, where ĝ is the maximum of 3|S| + Σ_C min(C(c,2), ⌊3c/2⌋) over the
Tutte–Berge configurations (a set S and components of sizes c with at least |S| + M − 2ν_0 odd ones).
`src/peeltypes.py` evaluates this bound.

**Lemma 2.5 (rebuilding) [proved].** H is obtained from B by adding w_a, …, w_1 back in this order. When
w_j is added to the current hypergraph G, its d_j edges are {w_j, y_i, z_i} where the pairs {y_i, z_i}
are pairwise disjoint, no pair lies in an edge of G, and y_i, z_i have degree ≤ d_j − 1 in G (because
w_j had maximum degree when it was deleted). I call this a *star*. Adding a star raises τ by 0 or 1, and
by 1 exactly when no minimum transversal of G meets all pairs of the star. If τ(B) = t − a, every star
must raise τ.

**Lemma 2.6 (stars on disjoint triples) [proved].** Let B consist of pairwise disjoint triples. A star
with three pairs, all six endpoints inside the triples, raises τ if and only if its pairs form a perfect
matching between two of the triples — and then the two triples and the star are a copy of F7.
*Proof.* A minimum transversal picks one vertex per triple. It can meet all three pairs iff one endpoint
can be chosen from each pair with the three chosen endpoints in different triples. View each pair as an
edge between the two triples of its endpoints. By Hall's theorem the choice fails only if all three
pairs join the same two triples. ∎

**Counting [proved; arithmetic in `logs/peeltypes_n22.log`].** For n = 22, t = 10 and each m ≤ 20,
Lemmas 2.3 and 2.4 leave only the following degree sequences (d_1, …, d_a):

| m | sequence | bottom: edges M | L: edges | ν(L) ≤ | isolated vertices of B |
|---|---|---|---|---|---|
| 20 | (3,3,3) | 11 | 14 | 4 | 0 |
| 20 | (4,3,3,3) | 7 | 3 | 1 | 0 |
| 20 | (3,3,3,3) | 8 | 6 or 7 | 2 | 0 or 1 |
| 20 | (3,3,3,3,3) | 5 | 0 | 0 | 2 |
| 20 | (5,3,3,3), (4,4,3,3) | 6 | 0 | 0 | 0 |
| 19 | (3,3,3,3) | 7 | 3 | 1 | 0 |
| 19 | (4,3,3,3) | 6 | 0 | 0 | 0 |
| 18 | (3,3,3,3) | 6 | 0 | 0 | 0 |

No sequence survives for m ≤ 17. In every row the number of edges of L forces ν(L) to equal its upper
bound (a graph with maximum degree 3 and ν ≤ 1 has at most 3 edges), so τ(B) = 10 − a exactly and every
star must raise τ. The enumerator does not rely on this; it handles both cases.

- The four sequences whose bottom has L empty and no isolated vertex are excluded by Lemma 2.6: the
  first star added has three pairs on disjoint triples and would create F7.
- Row (3,3,3): L has 11 vertices, 14 edges, ν ≤ 4, maximum degree 3. By Tutte–Berge there is S with at
  least |S| + 3 odd components in L − S, which requires |S| ≤ 4. Running through |S| = 0, …, 4 with the
  component bound of Lemma 2.4 (the maxima are 14, 13, 13, 12, 12), 14 edges are reached only for S = ∅
  and components of sizes 5, 5, 1 with 7 edges in each
  5-component. A graph on 5 vertices with 7 edges and maximum degree 3 is K_5 minus a path on three
  vertices and a disjoint edge. So the bottom is unique. [proved; also found by the generator]
- Rows (4,3,3,3) and (3,3,3,3): L is a triangle or a claw plus isolated vertices (M = 7), or one of 11
  graphs (M = 8; listed in `logs/classify_22_all.log`, cross-checked by a labelled count in section 6).

Consequences of equality that follow without any search [proved, given HY]: a 22-point example would
have exactly 20 progressions, maximum degree ≤ 4, no vertex of degree 0, τ(H − v) = 9 for every vertex
v, and would be edge-critical. These were used only as sanity checks; the classification below does not
assume them.

## 3. The classification method (Task 3)

Following the assignment, the search is done on abstract hypergraphs first; realisability comes after.

For each row of the table and each admissible bottom B, `src/peel_enum.cpp` adds the stars back in all
possible ways (Lemma 2.5). At every step it computes the transversal number and **all** minimum
transversals exactly (branching on an uncovered edge), enumerates every star that raises τ when a raise
is forced (and every star otherwise), discards hypergraphs containing F7, and keeps one representative
per isomorphism class on each level (canonical form in `src/canon.h`; isomorphic hypergraphs on the same
level have isomorphic continuations, so this loses nothing). The output is every linear F7-free
hypergraph with the given n, m, τ, up to isomorphism. All arithmetic is on integers and bit masks.

Bottom graphs L are generated level by level with isomorph rejection (`src/peel_drive.py`).

Realisability of an abstract hypergraph H is decided exactly by `src/realize_lab.cpp` (section 5).

## 4. Results

### 4.1 Theorem A (22 points)

**Theorem A [computed; reduction proved].** Every linear, F7-free, 3-uniform hypergraph with 22 vertices
and at most 20 edges has transversal number at most 9. Consequently h(A) ≥ 13 for every 22-point
(4,5)-set A, and f(22) = 13.

*Proof.* If τ ≥ 10, delete edges one at a time until τ = 10 (Lemma 2.1); the hypergraph stays linear and
F7-free with at most 20 edges. Lemmas 2.3–2.4 leave the nine rows of the table. For each of the 21
bottoms the exhaustive rebuilding of Lemma 2.5 ends with no hypergraph:

| m | sequence | bottoms | non-isomorphic F7-free hypergraphs after 1, 2, … stars (summed over bottoms) |
|---|---|---|---|
| 20 | (3,3,3) | 1 | 3, 3, 0 |
| 20 | (4,3,3,3) | 2 | 6, 0 |
| 20 | (3,3,3,3) | 11 | 265, 55, 2, 0 |
| 20 | (3,3,3,3,3) | 1 | 7, 95, 10, 1, 0 |
| 20 | (5,3,3,3), (4,4,3,3) | 1 each | 0 (all 90 raising stars contain F7, as Lemma 2.6 predicts) |
| 19 | (3,3,3,3) | 2 | 6, 0 |
| 19 | (4,3,3,3) | 1 | 0 |
| 18 | (3,3,3,3) | 1 | 0 |

(`logs/classify_22_all.log`; run time about 10 s.) For a (4,5)-set, H(A) is linear, F7-free (Gyárfás–Lehel;
re-verified exactly in `src/f7_unrealisable.py`) and has at most n − 2 edges (Ma–Tang). The upper bound
f(22) ≤ 13 is the explicit set

{0, 136, 200, 243, 246, 249, 272, 286, 298, 323, 400, 528, 596, 1056, 3169, 3409, 3619, 3649, 3679,
3949, 4069, 4729}

(a 14-point set with h = 8 and an 8-point set with h = 5, placed generically), verified from the
definitions by three programs (`logs/witnesses.log`). ∎

Remarks.
- The theorem is a statement about abstract hypergraphs. It shows that HY is not sharp at (n, m) =
  (22, 20). Sparseness and realisability are not needed.
- Task 4 (verification of a candidate) is void for the 22-point target: there is no candidate, abstract or
  explicit. The "strongest explicit candidates" at 22 points are the sets with h = 13, such as the one
  above.

### 4.2 By-products for 16, 18 and 20 points

The identical run with other parameters (`logs/classify_16.log`, `classify_18.log`, `classify_20.log`):

| n | target h | τ | HY slack | F7-free hypergraphs with ≤ n − 2 edges | sparse | realisable | conclusion |
|---|---|---|---|---|---|---|---|
| 16 | 9 | 7 | 3 | 7 (all with 14 edges) | 0 | 0 | f(16) = 10 |
| 18 | 10 | 8 | 2 | 3 (all with 16 edges) | 0 | 0 | f(18) = 11 |
| 20 | 11 | 9 | 1 | 0 | – | – | f(20) = 12 |
| 22 | 12 | 10 | 0 | 0 | – | – | f(22) = 13 |

**Theorem B [computed].** f(16) = 10, f(18) = 11, f(20) = 12.

For 16 and 18 points abstract hypergraphs with the required transversal number exist, but each contains
k edges on k + 1 vertices (6 on 7 or 12 on 13 for n = 16; 8 on 9 for n = 18; `logs/describe_16_18.log`),
which Ma–Tang's lemma forbids, and the exact realisability test independently finds no admissible
midpoint labelling (`logs/realize_16.log`, `logs/realize_18.log`). All ten hypergraphs are disconnected
unions of dense pieces: the three 18-vertex ones are the disjoint unions of two of the two 9-vertex,
8-edge hypergraphs with τ = 4 of section 4.4; of the seven 16-vertex ones, two are such a 9-vertex piece
plus the Fano plane minus a line, and five are a single edge plus a 13-vertex, 13-edge hypergraph.
Upper bounds: explicit sets in `witnesses/`, verified like the 22-point set.

With the published values, f(n) is now known for every n ≤ 22:

| n | 14 | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
|---|---|---|---|---|---|---|---|---|---|
| f(n) | 8 | 9 | **10** | 10 | **11** | 11 | **12** | 12 | **13** |

(bold: decided in this round; the others equal HY(n) and were known.)

### 4.3 Complete lists of extremal sets with 10 and 14 points [computed]

Running the pipeline (classification, then exact realisation) at sizes where extremal sets exist:

- **n = 14, h = 8.** 61 F7-free hypergraphs (all with 12 edges); 11 are sparse; 9 are realisable; they
  carry **2 910** (4,5)-sets up to affine equivalence, all rigid (`data/sets_14_h8.txt`,
  `logs/realize_14.log`). The Ma–Tang set and the second published 14-point set are among them
  (classes H3 and H1). Every one of the 2 910 sets was verified from the definitions.
- **n = 10, h = 6.** 83 F7-free hypergraphs (77 with 8 edges, 6 with 7 edges), 68 realisable. The
  8-edge ones carry 6 644 sets up to affine equivalence. This list is **identical, set by set**, to the
  round-1 census of saturated 10-point sets with h = 6 (`logs/compare_census10.log`), which was
  obtained by a different method (direct enumeration of sorted midpoint structures). The 7-edge
  hypergraphs give non-rigid families (870 admissible labellings).

The 14-point list is new input for constructions: round 1 used pieces with at most 11–13 points.

### 4.4 Equality and near-equality in Henning–Yeo [computed]

- For every pair (n, m) with n ≤ 24, m ≤ n and 17 | 5n + 3m, there is **no** linear F7-free 3-graph
  with n vertices, m edges and 17τ = 5n + 3m (`logs/hy_equality_sparse_range.log`). The same holds for
  all m up to n(n − 1)/6 when n ≤ 18 (`logs/hy_equality_scan.log`; denser cases with n ≥ 19 were not
  finished).
- For n ≤ 22 and m ≤ n the hypergraphs with slack exactly 1 are: a single edge, and two hypergraphs with
  9 vertices, 8 edges and τ = 4 (`logs/hy_slack1_sparse_range.log`). Neither 9-vertex hypergraph can
  occur in a (4,5)-set.

So for n ≤ 24 the Henning–Yeo bound is never attained in the range m ≤ n, and every (4,5)-set with at
most 22 points other than a single 3-term progression has slack at least 2. [computed] Slack 2 occurs
(two disjoint progressions). Among saturated sets with more than 3 points the smallest slack I have
seen is 4 (the 14-point extremal sets). [observed]

### 4.5 Forbidden configurations [computed]

Question: which small linear 3-graphs can occur as sub-hypergraphs of H(A) for some (4,5)-set A? This
property is inherited by sub-hypergraphs and by disjoint unions, so it is described by its minimal
forbidden connected configurations. All connected linear 3-graphs with at most 8 edges were generated
(1, 1, 3, 10, 37, 209, 1 513, 14 843 classes for 1, …, 8 edges) and tested exactly.

**Proposition C [computed].** A linear 3-graph with at most 8 edges is contained in the progression
hypergraph of some (4,5)-set if and only if it contains none of 17 configurations: 1 with 5 edges (F7),
3 with 6 edges, 2 with 7 edges, 11 with 8 edges. Nine of them are sparse (F7 and eight others), so they
are not explained by the edge-count lemma. The three 6-edge ones are

- the 3 × 3 grid: abc, dfh, egi, ade, bfg, chi (9 vertices);
- abg, ach, bdh, ceg, dfg, efh (8 vertices);
- ade, afg, bdf, beg, cdg, cef (7 vertices; the Fano plane minus a line; not sparse).

The full list is in `logs/forbidden_census.log`. Every configuration declared realisable (16 215 of
them) has an explicit certificate in `data/census_certificates.txt`: an integer (4,5)-set, checked from
the definition, containing the configuration. Every minimal forbidden configuration was re-decided by a
second exact program (`logs/census_verify.log`).

These configurations are local constraints of the same kind as F7 and can be used as pruning rules in
larger searches. Whether a Henning–Yeo type inequality with more forbidden configurations gives a better
constant than 9/17 is open; I have not attempted it.

## 5. Exact realisability test

Given a hypergraph H and a choice of midpoint for every edge, let W be the solution space of the
equations x_a + x_c = 2x_b.

**Lemma 5.1 [proved].** Some (4,5)-set has progression hypergraph exactly H with these midpoints if and
only if the midpoints are pairwise distinct and on W (i) no x_i − x_j vanishes identically, (ii) no
x_i + x_j − x_k − x_l with {i,j} ≠ {k,l} vanishes identically, (iii) no x_i + x_j − 2x_k vanishes
identically unless {i,j,k} is an edge of H.
*Proof.* A (4,5)-set is the same as a weak Sidon set whose progressions pairwise share at most one
point; in a weak Sidon set midpoints are distinct. If a form in (i)–(iii) vanishes on W, every point of
W has the corresponding coincidence. Otherwise a point of W outside finitely many proper subspaces has
none of them. ∎

The three conditions can only get worse when equations are added, so `src/realize_lab.cpp` runs a
depth-first search over the edges and prunes with them. Arithmetic is modulo p = 2^61 − 1; all minors of
the matrices involved are integers of absolute value below 6^((m+1)/2) < p (Hadamard), so ranks, and
with them "vanishes identically", agree with the rational ones. Every admissible labelling is confirmed
again with rational arithmetic (`src/realize.py`), an explicit integer point is produced, and that point
is checked from the definitions: all 4-subsets, the number of progressions, the isomorphism type of its
hypergraph, and h by two independent solvers (`src/realize_all.py`). For the census of section 4.5,
condition (iii) is replaced by "the forced progressions form a linear hypergraph".

## 6. Verification

What the conclusions rest on, and how each part was checked:

1. **Reduction (Lemmas 2.1–2.6 and the counting).** Written proofs above. The arithmetic of the counting
   is in `src/peeltypes.py` (a short script) and can be checked by hand; I did so for the m = 20 rows.
2. **F7-freeness.** `src/f7_unrealisable.py`: for all 54 labellings of F7 with distinct midpoints the
   solution space contains no (4,5)-set (exact rational arithmetic).
3. **The enumerator, against an independent reference.** `src/brute_lin.cpp` generates all linear
   3-graphs on n labelled vertices level by level and computes τ by plain subset enumeration. For 27
   parameter triples (n, m, τ) with n ≤ 13 (up to 395 530 classes for one triple) the set of canonical
   forms produced by the peeling method equals the reference set (`logs/validate_small.log`,
   `logs/validate_large.log`). These runs exercise forced and unforced stars and degrees up to 4.
4. **A second implementation of the whole classification.** `src/peel_check.py` is written separately in
   Python: transversals by enumeration of k-subsets, stars by enumeration of all sets of disjoint pairs,
   F7 by a separate routine, isomorphism by VF2 (networkx), transversal numbers re-derived with the HiGHS
   integer programming solver. It agrees with the reference enumeration on 10 parameter triples
   (`logs/validate_check.log`), and for 22, 20, 18, 16 and 14 points it reproduces the first
   implementation bottom by bottom and level by level (`logs/compare_implementations.log`): 21 bottoms
   for n = 22, the same counts on every level, and no final hypergraph.
5. **Bottom graphs.** The lists used for n = 22 with 7 and 8 vertices, and the 9- and 10-vertex lists
   used for n = 20 and 18, are confirmed by a labelled count: Σ M!/|Aut| over the listed graphs equals
   the number of labelled graphs found by plain depth-first search (`src/count_L.cpp`): 175, 24 430,
   1 680, 279 720 and 113 400 (`logs/check_L_lists.log`, `logs/check_n14_to_20.log`). The second implementation also regenerates the lists with at most 8
   vertices by running through all edge subsets. The 11-vertex bottom is unique by the proof in
   section 2 and is the only graph found by the generator; a labelled count for it was started but did
   not finish, and is not claimed.
6. **End-to-end check of classification + realisation.** The 6 644 ten-point sets agree with the
   round-1 census (section 4.3), and both known 14-point extremal sets are recovered.
7. **Explicit sets.** The witness sets were checked by `src/core.py` (literal definition; two
   independence solvers) and by `src/check_definition.cpp`, which uses only the two definitions.

What is not independently confirmed: the equality scan of section 4.4 and the realisation runs for
n = 14 were done with the first implementation only (the abstract lists for n = 14 were confirmed by the
second). The 22-point theorem depends on computation; I regard it as established to the standard of a
computer-assisted proof with two agreeing implementations, not as a proof checkable by hand.

## 7. Consequences for the programme

Sizes at which h/n < 5/9 is not excluded, using HY and Theorems A and B (m = n − 2 for the slack):

| n | 29 | 31 | 33 | 35 | 37 | 38 | 39 | 40 | 42 | 44 |
|---|---|---|---|---|---|---|---|---|---|---|
| required h | 16 | 17 | 18 | 19 | 20 | 21 | 21 | 22 | 23 | 24 |
| HY slack | 5 | 4 | 3 | 2 | 1 | 9 | 0 | 8 | 7 | 6 |

Every n ≤ 28 is excluded. [proved from the above]

[observed] At n = 16, 18, 20, 22 the slack is 3, 2, 1, 0 and no (4,5)-set exists; at n = 14 the slack is
4 and sets exist. If the same pattern holds at odd sizes, 33–39 fail as well and the first candidates
are n = 29 (slack 5) and n = 31 (slack 4). This is an extrapolation from five data points.

The classification method extends to these sizes in principle. The work needed is concrete: 64-bit
vertex masks for n > 32, a compiled generator for bottom graphs with up to about 17 vertices, and
pruning with sparseness and with the configurations of Proposition C. I have not started this, so I make
no estimate of its outcome.

## 8. Files

- `REPORT.md` — this report. `README.md` — build and reproduction commands. `MANIFEST.txt` — file list.
- `src/` — all source code (C++17 and Python 3; no packages beyond numpy, scipy, networkx).
- `logs/` — unedited output of every run quoted above.
- `data/` — abstract hypergraph lists (`H_<n>_tau<t>.txt`), realised sets (`sets_10_h6.txt`,
  `sets_14_h8.txt`), the census of small configurations and its certificates.
- `witnesses/` — explicit sets for f(16) ≤ 10, f(18) ≤ 11, f(20) ≤ 12, f(22) ≤ 13.

## 9. Limits of this round

- The Henning–Yeo proof was not available; Task 2 was answered by independent derivation and
  computation, not by reading their equality analysis.
- No construction search was run at 22 points, because the abstract classification left nothing to
  realise.
- The results on 16, 18 and 20 points come from the first two implementations only; no third party has
  checked them.
- The pattern in section 7 is not a theorem.

Sources: Ma and Tang, arXiv:2602.23282; Henning and Yeo, Graphs and Combinatorics 37 (2021) 867–890
(statement only); Gyárfás and Lehel as cited by Ma–Tang; round-1 and round-2 project files.
