# Independent review: round-6 near-universal-vertex reduction

## Verdict and findings

**APPROVED within the exact mathematical scope listed below. No P0, P1, or new P2 defect was found in the frozen draft.**

The permanent cycle-cut decomposition, near-universal Hamilton pair-swap bijection and its full inverse, universal-vertex recurrence, induced-minimal-counterexample restriction, hereditary complement 2-core equivalence, conditional deficit bounds, general signed correction identity, and the five-vertex negative-correction example are valid under the draft's definitions.

This approval does **not** establish the original inequality for every simple undirected graph. It does **not** settle the separate shared-output-capacity problem, the triangle/long-even-cycle budget, or the nonempty residual-path competition. It is not Lean or other formal verification.

| Severity | Finding | Disposition |
| --- | --- | --- |
| P0 | None found: no reviewed mathematical assertion was falsified. | No blocking redraft requested. |
| P1 | None found: no uncovered domain, inverse, or endpoint-condition failure was found. | No blocking revision requested. |
| P2 | No new defect. The draft already acknowledges the unresolved core case, signed-correction obstruction, and unrelated capacity obligations. | These remain scope limitations, not claimed solutions. |

## Frozen input and independence

Reviewed artifact:

`/workspace/scratch/narayanan-round6-20261202/vertex/NARAYANAN_01_NEAR_UNIVERSAL_REDUCTION.md`

Expected and observed SHA256, verified **before reading the artifact**:

```text
16aa80c2818df0916d2a636b4450d72670547bbe314d1b8eb7aedf542dbeefc5
```

Review date: 2026-12-02. This reviewer did not draft or edit the manuscript, did not rerun an earlier proof, and did not use the author's self-checks as evidence. The independent script uses only Python's standard library, named fixed graphs, direct permutation counts, and explicit maps. The optional `--draft` argument verifies the frozen input hash; no mathematical calculation depends on parsing the draft.

The definitions were kept fixed throughout: `C(G)=per(I+Adj(G))`, `H(G)` counts directed Hamilton vertex orderings with reversals separate, and internally `C(empty)=H(empty)=1`, hence `D(empty)=0`. The reviewed graph domain is finite simple undirected graphs with symmetric 0/1 adjacency matrices. No weighted or general directed-matrix extension is approved.

## Mathematical audit

### 1. Cutting the permutation cycle through v

The permutation counted by the permanent is determined by its image at each vertex. Its cycle through `v` has exactly one representation starting with `v`, so cutting that cycle determines one ordered path, with no rotation ambiguity. Closing the path through `v`, together with the untouched permutation on the remaining vertices, recovers exactly the original image map.

For a vertex whose only nonneighbor is `x`, legality requires **both** cut-path endpoints to differ from `x`. The path may contain `x` internally. The manuscript keeps this distinction correctly.

All boundary cases are accounted for:

- An empty cut path is the fixed point at `v`, with coefficient one.
- A one-vertex cut path gives a 2-cycle with `v`, with no extra orientation factor.
- A longer cut path determines a directed permutation cycle. Its reversal is a distinct permutation cycle, already represented by the reversed path.
- A cut path using all remaining vertices leaves the unique permutation on the empty set.

Thus the permanent decomposition is an actual bijection. It does not require any prior inequality for the base graph or its induced subgraphs.

### 2. Near-universal Hamilton pair swap and full inverse

Splitting a Hamilton order at `v` uniquely determines `(P,Q)`. The conditions are precisely that the last vertex of nonempty `P` and the first vertex of nonempty `Q` differ from `x`.

If `P` starts at `x`, its length is at least two and the disjoint path `Q` contains no `x`. Swapping the two paths therefore produces a first path with both endpoints allowed. Its second path starts at `x` and has length at least two. If `P` does not start at `x`, leaving the pair unchanged gives an allowed first path and a second path that does not start at `x`. These images are disjoint by their second-path starting condition.

For a target pair `(U,V)`, excluding `V=[x]`, a second path starting at `x` necessarily has length at least two and ends elsewhere. Swapping then restores the required adjacency conditions next to `v`. If the second path does not start at `x`, or is empty, keeping the pair restores them. The stated branches are mutually inverse in both directions; they neither reverse a path nor require an extra tag.

The omitted targets are exactly `(U,[x])`. Their first path covers `B-x`, where the endpoint restriction is automatic, so their number is `H(B-x)`. This remains true when `B-x` is empty. In particular, at order two the unique omitted target is `(empty,[x])`; it contributes one, and the disconnected graph has `C=1`, `H=0`, `D=1`.

The empty-first-path, empty-second-path, and `x`-internal-first-path cases do not require a different map. They are all included in the stated definition and inverse. Consequently the two counting identities subtract to give the claimed exact deficit recurrence, with no inductive assumption hidden in the identity itself.

### 3. Universal vertex and structural consequences

For a universal vertex, the cycle-cut endpoint condition disappears. Every ordered pair of disjoint paths covering the base vertex set can also be joined through `v`. The Hamilton split is already a bijection without swapping or a missing family. The universal deficit convolution follows, including the one-vertex graph, where the only deficit factor is `D(empty)=0`.

In an induced-minimal counterexample, every deficit on the right of either recurrence is the deficit of a proper induced subgraph: even the `S=empty` term omits `v`. All coefficients are nonnegative integers, and the near-universal correction is nonnegative. Either a complement-isolated vertex or a complement-leaf therefore contradicts minimality. The conclusion `delta(complement(G)) >= 2` for an induced-minimal counterexample is justified.

The hereditary property in the manuscript is the right hypothesis for reconstruction. For every induced subgraph containing a newly added vertex, that vertex still has at most one complement neighbor; if its sole original nonneighbor was omitted, it becomes universal. Its smaller induced deficit factors are controlled by the hereditary hypothesis. This proves the closure step used in reverse deletion order.

Accordingly `P(G) <=> P(G[K])` is justified for a terminal complement leaf/isolated-vertex deletion sequence, including an empty terminal graph. Taking `K` to be the complement 2-core is legitimate. The manuscript correctly does not replace the hereditary property `P` by the single inequality `D(G)>=0`.

The conditional lower bounds also follow: retain the `S=empty` term and use nonnegativity of the other deficit terms under `P(B)`. The strictness assertion when `H(B-x)>0`, including `B-x=empty`, is correct; no equality assertion is made when that Hamilton count is zero.

### 4. General nonneighbor set and the signed obstruction

For arbitrary nonneighbor set `X`, the cycle-cut formula remains valid with both endpoints outside `X`. The general pair swap has exactly the two exceptional families stated in the manuscript:

- In `A_X`, the first path starts in `X` and the second path ends in `X`, although their endpoints next to `v` are outside `X`.
- In `E_X`, the second target path is nonempty and has both endpoints in `X`.

On `A\A_X`, the swap produces an allowed first target path. Its image avoids `E_X`. Conversely, for `T\E_X`, a second path starting in `X` must end outside `X`, so swapping restores a valid pair outside `A_X`. If that second path does not start in `X`, retaining the pair works. The two branch conditions give the stated inverse and therefore the sign `|E_X|-|A_X|` in the deficit identity.

The empty `X` case has no exceptions. For `X={x}`, disjointness makes `A_X` empty, and a simple path with both endpoints equal to `x` can only be the singleton `[x]`. These specializations match the preceding recurrences exactly.

For `G=x-a-v-b-y`, the two exceptional Hamilton pairs listed in the manuscript are all of `A_X`, while `E_X` is empty. Direct enumeration independently gave:

```text
C(G)=8, H(G)=2, D(G)=6
sum_S c_X(S) D(B-S)=8
|E_X|=0, |A_X|=2, |E_X|-|A_X|=-2
```

The nonzero convolution terms are exactly `(S,c_X(S),D(B-S)) = (empty,1,4), ({a},1,2), ({b},1,2)`. Thus the example refutes the proposed nonnegative-correction extension while satisfying the original inequality.

The minimal-order claim is mathematical, not inferred from a finite search: a negative correction requires `A_X` nonempty; each of its two disjoint paths has an endpoint in `X` and a different endpoint outside `X`, so each has at least two vertices. Together with `v`, this forces order at least five. The displayed example attains five, including within the class with exactly two nonneighbors.

## Executed independent evidence

The following command was actually run and exited with code zero. Its raw standard output is saved as `stdout.txt`.

```bash
python3 /workspace/scratch/narayanan-round6-20261202/review_vertex/check.py --draft /workspace/scratch/narayanan-round6-20261202/vertex/NARAYANAN_01_NEAR_UNIVERSAL_REDUCTION.md
```

The script defines **17 fixed map/count graphs**: seven near-universal cases, four universal cases, and six general nonneighbor cases. These include the two-isolated-vertex boundary, `P3`, `K4` minus an edge, `K2,3`, disconnected and cyclic bases, an asymmetric seven-vertex graph, the universal one-vertex boundary, `P5`, and dense and sparse cases with two or three nonneighbors.

For these graphs it directly enumerated **884 cycle-cover objects** and checked every cycle-cut image, every reverse construction, image-set equality, and absence of collisions. It also checked **539 sources of the pair-swap bijection** and all reverse-map targets, again with image-set equality and no collisions. The domain and target sets were constructed independently from full Hamilton orders and subset path pairs.

Representative observed counts:

| Fixed case | C | H | D | Deficit convolution | Correction |
| --- | ---: | ---: | ---: | ---: | ---: |
| Two isolated vertices | 1 | 0 | 1 | 0 | 1 |
| Near-universal `K4` minus an edge | 14 | 12 | 2 | 0 | 2 |
| Near-universal `K2,3` | 19 | 12 | 7 | 7 | 0 |
| Near-universal vertex over a `C5` base | 75 | 52 | 23 | 21 | 2 |
| Universal vertex over a `C5` base | 108 | 80 | 28 | 28 | 0 |
| `P5`, distinguished middle vertex | 8 | 2 | 6 | 8 | -2 |
| Complete six-vertex graph with two incident edges missing | 336 | 288 | 48 | 0 | 48 |
| `C5` base, three nonneighbors | 31 | 16 | 15 | 11 | 4 |

Among the near-universal examples, the script exercised 18 empty-first-source cases, 18 empty-second-source cases, 38 swap-branch cases, 24 empty-first-target cases outside the exception, 12 empty-second-target cases, 10 singleton-`x` exceptions, and 42 target pairs with `x` internal to the first path. These counts confirm that the endpoints-only restriction was not silently replaced by excluding `x` from the path altogether.

Four additional fixed graphs were specified through their complements: a seven-vertex path, a seven-vertex star, a triangle with an attached path and an isolated vertex, and a four-cycle with an attached path and an isolated vertex. At each complement deletion step, the script checked the appropriate recurrence on **every induced subgraph containing the deleted vertex**. This produced **486 restricted hereditary identities**. The terminal cores were respectively empty, empty, the triangle, and the four-cycle. Directly evaluated hereditary properties agreed in all four examples.

The tests enumerate permutations and vertex subsets of those explicitly named graphs. They do not enumerate all graphs of any new order. The universal mathematical claims are supported by the symbolic audit above; the finite tests provide independent implementation and boundary evidence, not a replacement for the proof.

## Exact approved scope

Approval covers the frozen draft's identities and deductions for every finite simple undirected graph in their stated domains:

1. The exact near-universal deficit identity, with `c(S)` allowing `x` internally and `c(empty)=1`.
2. The universal-vertex deficit identity.
3. The permanent and Hamilton object decompositions and the full maps used to establish those identities.
4. The complement-minimum-degree-at-least-two restriction on every induced-minimal counterexample.
5. The hereditary property equivalence under complement leaf/isolated-vertex deletion, including the complement 2-core formulation.
6. The conditional lower bounds assuming the hereditary property on the base graph.
7. The arbitrary-nonneighbor signed correction identity.
8. The negative correction on `P5` and the minimum possible order five for a negative correction.

Approval does not extend to nonnegativity of the general correction, nonnegativity on all nonempty complement cores, the all-graph Narayanan target, real-weight variants, arbitrary directed matrices, the separate capacity task, or formal proof completion. No manuscript edits or replacement text are supplied by this reviewer.
