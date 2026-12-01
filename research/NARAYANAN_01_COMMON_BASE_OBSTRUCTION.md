# A rigorous obstruction to the uniform common-base budget

## Scope

This note concerns one sufficient certificate for a joint injection from `S3 ∪ S5` to `T2 ∪ T4`. It disproves that certificate on an unbounded family satisfying the original density hypothesis. It does **not** disprove the desired global Hall inequality, nor rule out nonuniform release weights or an augmenting-path construction.

Throughout, cycles are directed cyclic permutations; reversing a cycle of length at least three gives a different object. A 2-cycle is identified with its undirected matching edge. We have `n = 2k + 1`, `F = complement(G)`, and `Δ(G) ≤ k − 2`.

* `S3`: a directed triangle and `k − 1` matching edges covering all vertices.
* `S5`: a directed 5-cycle and `k − 2` matching edges covering all vertices.
* `T2`: one singleton root and a perfect matching on the other `2k` vertices.
* `T4`: one singleton root, a directed 4-cycle, and `k − 2` matching edges.

## The proposed sufficient certificate

Use the objects `B = (r,M) ∈ T2` as intermediate bases.

Every `S3` object has exactly three releases to bases: delete a triangle vertex and retain the opposite triangle edge as a matching edge. Every `S5` object has exactly five releases: delete a cycle vertex, and retain the unique perfect matching of the remaining four-vertex path. Every `T4` object has exactly two resolutions to bases, corresponding to the two perfect matchings in its 4-cycle.

For a base `B = (r,M)`, write:

* `t(B)` for the number of edges `ab ∈ M` such that both `ra` and `rb` belong to `F`;
* `p(B)` for the number of `S5` objects releasing to `B`;
* `q(B)` for the number of `T4` objects resolving to `B`.

There are exactly `2t(B)` incoming `S3` objects. Uniformly distributing an `S3` object's unit demand over its three releases, and an `S5` object's unit demand over its five releases, gives incoming demand

`L(B) = 2t(B)/3 + p(B)/5`.

Give the target `B ∈ T2` capacity one and reserve half of each adjacent `T4` target for each of its two bases. The reserved outgoing capacity at `B` is

`C(B) = 1 + q(B)/2`.

If `L(B) ≤ C(B)` held at every base, distributing each base's incoming demands among these reserved target capacities would give a fractional matching. All source demands would equal one, all target loads would be at most one, and integrality of bipartite matching would supply an injection. This is a joint certificate: both source types consume the same capacities.

The first gap in this route is the attempted assertion that the density hypothesis guarantees `L(B) ≤ C(B)` for every base.

## Unbounded counterexample family

Fix any integer `m ≥ 1` and put `k = 4m + 1`. Indices below lie in `Z/kZ`. The vertices are

`{r} ∪ {a_i,b_i : i ∈ Z/kZ}`.

Define `F` as follows.

1. Join `r` to every other vertex.
2. Include every matching edge `a_i b_i`.
3. Orient the complete graph on block indices by `i → j` when the representative of `j − i mod k` lies in `{1,…,2m}`. This is a regular tournament, with outdegree and indegree `2m`.
4. For each oriented block pair `i → j`, let `d = j − i mod k ∈ {1,…,2m}`. If `d ≤ m`, include exactly the cross edges `a_i a_j` and `a_i b_j`. If `m < d ≤ 2m`, include exactly `b_i a_j` and `b_i b_j`.
5. Add the `k` cross edges `b_i a_{i+1}`, for all `i`.

These last edges were absent at step 4: the pair `i → i+1` has distance one and its star is centered at `a_i`. They form a perfect matching on the `2k` nonroot vertices, distinct from the original matching in step 2. No two added edges belong to the same unordered block pair, since `k ≥ 5`.

### Degree verification

Before step 5, each endpoint in block `i` has:

* `2m` neighbors from the `m` outgoing stars centered at that endpoint;
* `2m` neighbors from incoming stars, one in each incoming block.

Thus its cross-block degree is `4m = k − 1`. Step 5 increases each endpoint's cross-block degree by exactly one. Including its original matching edge and its edge to `r`, every nonroot vertex has degree `k + 2` in `F`; `r` has degree `2k`.

Consequently the complement `G` has degree zero at `r` and degree `k − 2` at every other vertex. In particular,

`Δ(G) = k − 2`, so `k = Δ(G) + 2`.

The counterexamples satisfy the original hypothesis with equality, for arbitrarily large `k`.

### Exact budget at the distinguished base

Take `B = (r,M)` with `M = {a_i b_i : i ∈ Z/kZ}`.

Since `r` is universal, `t(B) = k`.

Before the added edges, each unordered block pair has a two-edge star as its cross graph. Such a graph has no perfect matching between the two blocks. The `k` consecutive block pairs receive one extra edge each, producing a three-edge bipartite cross graph, which has exactly one cross perfect matching. Together with the two fixed matching edges, each such cross perfect matching creates one undirected 4-cycle, hence two directed 4-cycles. Therefore

`q(B) = 2k`.

Again using that `r` is universal, every cross edge `xy` between distinct matching blocks gives exactly two directed 5-cycles releasing to `B`: if `x'` and `y'` are the respective matching partners, the underlying undirected cycle is

`r — x' — x — y — y' — r`.

Conversely, every directed 5-cycle releasing to `B` arises in this way. There are `2 binom(k,2) + k = k²` cross edges, so

`p(B) = 2k²`.

Hence

`L(B) = 2k/3 + 2k²/5`, whereas `C(B) = 1 + k`.

The excess is

`L(B) − C(B) = (6k² − 5k − 15)/15 > 0`

for every member of the family (`k ≥ 5`). The ratio `L(B)/C(B)` grows asymptotically as `2k/5`. Therefore even a fixed constant-factor relaxation of this particular pointwise budget fails on the family.

For the smallest member, `k = 5`, we have `n = 11`, `Δ = 3`, `t = 5`, `p = 50`, `q = 10`; incoming demand is `40/3`, while reserved target capacity is `6`.

## Exact logical conclusion

The following argument is invalid under only `k ≥ Δ + 2`:

> Uniformly release `S3` and `S5` to their three and five near-perfect matching bases, respectively; reserve each `T4` target equally for its two matching resolutions; invoke a pointwise density estimate to finish Hall.

The obstruction is local concentration of source demand at a base whose matching-block cross graphs are almost all stars. The graph itself is dense enough; that condition does not force many alternating 4-cycles relative to the chosen base matching.

A successful common-base proof would need at least one additional mechanism: nonuniform release weights depending on all neighboring bases, redistribution between bases with a proved invariant and termination rule, or a genuinely global Hall bound. No such mechanism is established here. In particular, the counterexample does not exhibit a deficient source subset for the full source-to-target relation.

## Relation to the separate parent-block obstruction

The earlier finite example `K4(0123) ∪ K3(456) + edge 34` has a different role: it demonstrates that a deterministic parent-block reservation can occupy targets needed by another source type. It is not within the density regime: there `n = 7`, `k = 3`, while the complement's maximum degree is `4`, violating `k ≥ Δ + 2`. The family above removes that limitation for the particular uniform common-base budget it addresses; it still does not turn either local obstruction into a counterexample to global Hall.
