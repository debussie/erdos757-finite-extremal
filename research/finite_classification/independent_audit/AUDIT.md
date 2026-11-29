# Independent audit of the maximum-degree peeling reduction

Date: 28 November 2026. Scope: the structural reduction and the complete bottom-graph catalogues used in Claude's Round 3 classification. The primary targets are `(n,t)=(20,9)` and `(22,10)`, with edge count at most `n-2`; the analogous `(16,7)` and `(18,8)` reductions were also checked.

## Verdict and evidence

I found no error in the mathematical reduction or in the completeness conditions of its implementation. My independently written partition calculation reproduces every possible peeling row for all four targets. A second, independently written graph generator reproduces **all 16 bottom-graph catalogues** used across those targets, with the same class counts. Every resulting graph was compared with the supplied catalogue by an explicit adjacency-preserving bijection search. Every catalogue matches.

The independent bottom generator uses Tutte-barrier component templates. Claude's original generator grows graphs by edges; the methods do not share generation or isomorphism code. My generator exhausts labelled connected graphs on at most seven vertices and then all possible edges incident to the barrier. It uses only the Python standard library.

The final exclusion of complete hypergraphs remains a computer-assisted classification. This audit independently establishes its arithmetic and bottom-enumeration premises and audits its reverse-star completeness conditions. The separate `independent_enumeration` audit reruns the complete star classification using Claude's second implementation and checks its inputs against my bottom lists. This document does not misdescribe my bottom enumeration as a third complete star-reconstruction implementation.

## 1. Reduction to an exact transversal number

Let `H` be a linear 3-uniform hypergraph on a fixed vertex set of size `n`. Isolated vertices are retained throughout. Suppose its transversal number is at least a target `t` and its edge count is at most `n-2`.

Deleting one edge changes the transversal number by either zero or one: an old transversal is still a transversal, and a transversal after deletion can be extended by one point of the deleted edge. Starting with `H` and deleting edges until there are none therefore passes through a hypergraph with transversal number exactly `t`.

This operation preserves linearity, absence of `F7`, and the upper bound on the number of edges. Consequently, excluding exact transversal number `t` for every `m <= n-2` excludes every transversal number at least `t`. No monotonicity of an exact-transversal-number predicate is being assumed.

## 2. Maximum-degree peeling

Repeatedly remove a vertex of maximum degree while that degree is at least three, deleting its incident edges. Let the removal degrees be

`d_1 >= d_2 >= ... >= d_a >= 3`.

The sequence is nonincreasing because deleting a vertex and edges cannot increase any remaining degree. The bottom hypergraph `B` has

* `n-a` vertices, including all remaining isolates;
* `M = m - sum(d_i)` edges;
* maximum degree at most two;
* transversal number at least `t-a`.

The last assertion follows by adding all removed vertices to any transversal of `B`. It is an inequality, not an assertion that the transversal number necessarily drops at every peeling step.

The degree sequences are enumerated by integer partitions of the number of deleted edges, with every part at least three. No upper degree cap, Henning–Yeo inequality, sparsity condition, or progression realization premise is used in my `n=16,18,20,22` arithmetic audit. Thus the claimed abstract linear, `F7`-free scope is compatible with this reduction.

## 3. The bottom graph and its matching number

Construct a simple graph `L` with one vertex for each edge of `B`; two vertices of `L` are adjacent precisely when their corresponding edges of `B` intersect. Linearity makes `L` simple, and maximum degree two in `B` makes `L` subcubic.

Each edge of `L` corresponds to exactly one degree-two vertex of `B`. Counting incidences therefore gives

`number of nonisolated vertices of B = 3M - |E(L)|`.

Since `B` has `n-a` vertices,

`|E(L)| >= 3M - n + a`.

The exact identity is

`tau(B) = M - nu(L)`.

For the upper bound, a matching of size `nu(L)` covers pairs of bottom edges by their shared points; one point from each remaining edge completes a transversal of size `M-nu(L)`. For the lower bound, assign each bottom edge to one point of a transversal that meets it. No point is assigned more than two edges, and the pairs assigned to two-edge points form a matching in `L`. Hence `M <= tau(B)+nu(L)`.

It follows that

`nu(L) <= M - t + a`.

Conversely, `L` uniquely determines the nonisolated bottom hypergraph up to isomorphism: create one common point for each edge of `L`, and complete each corresponding hyperedge with private points until it has size three. Add exactly

`n-a-3M+|E(L)|`

isolates. Thus no freedom in bottom hypergraphs is lost by enumerating these graphs.

## 4. The Tutte barrier bound and independent enumeration

For a graph on `M` vertices with matching number at most `k`, the Tutte–Berge formula gives a vertex set `S`, of size `s`, such that the number of odd components of `L-S` is at least `M-2k+s`.

For a component of size `c`, subcubicity bounds its edge count by

`cap(c) = min(c(c-1)/2, floor(3c/2))`.

At most `3s` edges are incident to `S`. Therefore, if the component-size partition of `L-S` is `c_1,...,c_r`, then

`|E(L)| <= min(cap(M), 3s + sum(cap(c_i)))`.

My `independent_counting.py` enumerates all integer partitions directly and maximizes this expression over the admissible barriers. An overestimate would only retain extra cases. The complete list of possible degree sequences agrees with Claude's dynamic-programming calculation for every edge count from zero through `n-2` at all four targets.

My `independent_bottoms.py` then constructs every graph allowed by every admissible barrier template. It enumerates all possible connected component graphs by labelled edge-subset exhaustion, all permitted component edge counts, and every possible set of additional edges incident to `S`. It rejects degree violations and independently checks the matching number by bitmask dynamic programming. An exact bijection backtracker removes isomorphic duplicates. Every actual bottom graph has a Tutte barrier and hence occurs in this construction; choosing an arbitrary representative for a component loses nothing because all edges incident to the barrier are subsequently considered.

### Catalogue results

Here `M` is the number of vertices of `L`, `k` is an upper bound on its matching number, and `E` is its exact edge count.

| M | k | E | Isomorphism classes |
|---:|---:|---:|---:|
| 4 | 0 | 0 | 1 |
| 5 | 0 | 0 | 1 |
| 5 | 1 | 2 | 1 |
| 5 | 1 | 3 | 2 |
| 6 | 0 | 0 | 1 |
| 6 | 1 | 2 | 1 |
| 6 | 1 | 3 | 2 |
| 7 | 1 | 3 | 2 |
| 7 | 2 | 6 | 9 |
| 7 | 2 | 7 | 1 |
| 8 | 2 | 6 | 10 |
| 8 | 2 | 7 | 1 |
| 8 | 3 | 10 | 6 |
| 9 | 3 | 10 | 7 |
| 10 | 4 | 14 | 1 |
| 11 | 4 | 14 | 1 |

### The special 11-vertex bottom can be classified by hand

For `M=11`, `k=4`, a Tutte barrier has at least `s+3` odd components, so `s<=4`. Direct component-size counting gives the following upper bounds on the number of edges, for `s=0,1,2,3,4` respectively:

`14, 13, 13, 12, 12`.

Attaining 14 therefore forces `S` empty and component sizes `(1,5,5)`. Each five-vertex component has seven edges and maximum degree three. Its complement has three edges and minimum degree one, forcing the complement to be `P3` disjoint union `K2`. Thus the unique bottom is two copies of `Q5 = K5 minus (P3 disjoint union K2)`, together with one isolated vertex. No special unverified large-graph generator is needed for this case.

## 5. Complete primary target tables

For each row, the edge count of `L` may take each integer in the indicated interval. The number of isolated bottom vertices follows from the formula in Section 3; no assumption of absence of isolates is made.

### n=20, target tau=9

| m | Removal degrees | M | Matching bound k | Edges of L |
|---:|---|---:|---:|---:|
| 17 | 3,3,3 | 8 | 2 | 7 |
| 17 | 3,3,3,3 | 5 | 0 | 0 |
| 18 | 3,3,3 | 9 | 3 | 10 |
| 18 | 4,3,3 | 8 | 2 | 7 |
| 18 | 3,3,3,3 | 6 | 1 | 2–3 |
| 18 | 4,3,3,3 | 5 | 0 | 0 |

There are no rows for `m<=16`.

### n=22, target tau=10

| m | Removal degrees | M | Matching bound k | Edges of L |
|---:|---|---:|---:|---:|
| 18 | 3,3,3,3 | 6 | 0 | 0 |
| 19 | 3,3,3,3 | 7 | 1 | 3 |
| 19 | 4,3,3,3 | 6 | 0 | 0 |
| 20 | 3,3,3 | 11 | 4 | 14 |
| 20 | 3,3,3,3 | 8 | 2 | 6–7 |
| 20 | 4,3,3,3 | 7 | 1 | 3 |
| 20 | 4,4,3,3 | 6 | 0 | 0 |
| 20 | 5,3,3,3 | 6 | 0 | 0 |
| 20 | 3,3,3,3,3 | 5 | 0 | 0 |

There are no rows for `m<=17`.

## 6. Reverse-star reconstruction: correctness conditions

To reverse a removal of degree `d`, add a new vertex and `d` edges consisting of that vertex and pairs of old vertices. The following conditions are necessary and sufficient to enumerate every permitted linear extension with the required maximum degree:

1. The chosen pairs are pairwise vertex-disjoint. Otherwise two new edges share the new vertex and another point.
2. No chosen pair already lies together in an old edge. Otherwise a new edge and an old edge share two points.
3. Every chosen endpoint has old degree at most `d-1`. The new vertex had maximum degree `d` immediately before its removal. Other old vertices already have degree at most `d`, because the reconstruction degrees are nondecreasing.

Adding this star raises the transversal number by zero or one. It raises the number precisely when no minimum old transversal meets every chosen pair. Indeed, a same-size transversal cannot contain the new vertex, since deleting it would give an impossibly smaller transversal of the old hypergraph. A same-size transversal excluding it exists precisely when an old minimum transversal meets all the pairs.

The supplied implementation allows the appropriate zero- or one-increment transitions; it does not assume that every star raises the transversal number. Its branching over all old minimum transversals implements the preceding exact criterion.

The source audit also checked these details:

* Minimum-cover enumeration branches on an uncovered edge, with accumulated exclusions to avoid duplicate covers. Its greedy disjoint-edge bound is a valid lower bound even when exclusions are present.
* In a branch requiring a transversal increment, choosing an old minimum cover still meeting every selected pair and branching over every next pair missed by that cover is complete. Every successful final star must contain such a pair.
* Deduplication at a fixed reconstruction level is legitimate: future extensions depend only on the current hypergraph, its transversal number, and the remaining degree sequence. They do not depend on the labels or history of already reconstructed vertices.
* The canonical output is an explicit relabeling. Equal canonical encodings at fixed vertex count cannot identify nonisomorphic hypergraphs. Isolates do not create a cross-size issue because every deduplication set has fixed vertex count.
* In a linear hypergraph, the `F7` detector's search through a center, three incident edges, and endpoint orientations exactly checks the five-edge configuration. Absence of `F7` is inherited under the deletions used by the reduction.

The disjoint-triples shortcut was also checked. For three disjoint added pairs, finding one endpoint in each of three distinct old triples is a small matching problem. Hall can fail only when all three pairs run between the same two old triples; those five triples form `F7`. The shortcut is valid only in the stated no-isolate case, and the general enumeration retains isolates elsewhere.

## 7. Reproduction and practical limitations

From this directory:

```sh
python independent_counting.py > independent_counting.log
python independent_bottoms.py > independent_bottoms.log
python compare_independent.py ../../claude_round3_received/erdos757_round3 > compare_independent.log
```

The independent source files import no code from Claude's bundle. Only `compare_independent.py` imports it, after independent answers have been recorded, to compare the two results.

Recorded outputs:

* `independent_counting.json`: complete rows for all four targets and the 11-vertex barrier calculation.
* `independent_bottoms.json`: explicit representatives of all 16 bottom catalogues.
* `compare_independent.log`: all four row comparisons and all 16 catalogue comparisons pass.

The supplied C++ reconstruction implementation has vertex arrays of length 26 and uses 32-bit masks. Its reported computations through 24 vertices fit those limits. **It must not be run at 29 or 31 vertices without a deliberate array-size audit and modification.** Python counting and bottom-graph generation here do not have that limitation.

The classification is still computational at the reverse-star step. The arithmetic reduction, the identity involving the matching number, and the unique 11-vertex bottom have ordinary proofs above. The small remaining bottom catalogues have independent exhaustive computational verification.
