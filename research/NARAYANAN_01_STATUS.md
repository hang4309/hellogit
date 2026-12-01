# Narayanan 0/1 inequality — round 3 checkpoint

Date: 2026-12-01 (UTC+8). Branch: `narayanan-01-20261201`.
Continuation baseline: `bf3eb6569ac547a6edd97c0913a21c1c2dc9cc8a`.

**The unrestricted target remains unproved here.** Round 3 proves joint Hall bounds for explicitly specified negative source families. It does not prove the original inequality for every graph satisfying the new degree assumptions. No new Lean or CI run, and no priority claim.

## 1. Exact fixed target

For every integer `n >= 1` and every simple undirected graph `G` on `n` vertices, put

\[
C(G)=\operatorname{per}(I+\operatorname{Adj}(G)).
\]

Let `H(G)` be the number of vertex permutations `(v_1,...,v_n)` with `v_i v_(i+1)` an edge for every `i<n`. Reversed orders count separately; `H(K_1)=1`. The fixed target is

\[
H(G)\le C(G).
\]

Fixed points and edge transpositions are legal on the left-hand permanent count. Isolated vertices can be fixed. There is no last-to-first requirement on the Hamilton ordering, and no diagonal-zero or directed-graph substitution. All weights in this checkpoint are symmetric 0/1 off the diagonal, with diagonal one.

For internal subset identities only, use `C(empty)=H(empty)=1`. This auxiliary convention does not change the target domain.

Original sources: [MFO Report 1/2022, problem 12, printed pp.69–70](https://publications.mfo.de/bitstream/handle/mfo/3924/OWR_2022_01.pdf#page=65) and [independent list, problem 13, p.6](https://www.ucw.cz/~kral/ow22-openproblems.pdf#page=6). Definitions, squared-weight distinction, exact literature/GitHub queries, and negative-search limits are in [the source/prior-art audit](../audit/priority/NARAYANAN_01_PRIOR_ART.md).

## 2. Status ledger

| Item | Exact scope | Status |
|---|---|---|
| Original target | All finite simple undirected G, all n>=1 | **Unproved here** |
| Shared T4 capacity, round 3 | S3 union S5; k>=5 when Δ=0, or k>=5Δ+4 when Δ>=1 | Complete joint weighted Hall proof for every mixed source subset; not a theorem for the entire graph class |
| Layered allocation, round 3 | All single odd-cycle-plus-transpositions source types indexed by 1<=j<=k−Δ−1 | One relation with disjoint observable target layers; every mixed subset expands by at least 3/2 |
| Triangle and pentagon together, round 3 | k>=Δ+3, targets T4 union T6 | Corollary of the preceding joint theorem; explicitly reserved target layers within this source domain |
| Uniform common-base route | Claimed pointwise capacity under k>=Δ+2 | Disproved on an unbounded family; global Hall is **not** disproved |
| Original boundary k=Δ+2 | S3 union S5 with a sufficiently rich shared target relation | Still open in this work; prescribed S5-to-T6 relation can have degree zero |
| Rooted-block graph-class theorem, round 2 | Every F-block bipartite or a single odd cycle | Retained complete partial proof and explicit inverse |
| Single K4 graph-class theorem, round 2 | Each F-component has at most one K3/K4 nonbipartite block; others bipartite | Retained grouped-count theorem, not a general block-tree decoder |
| Earlier identity, closures, cographs, spectral criterion | Exactly the hypotheses in their original notes | Retained; not rerun or enlarged in this round |
| Lean | Exact target as Prop, basic count/weight interpretation, n=1 | Historical local compilation only; no new structural theorem formalized; CI gap #20 remains open |
| Diagnostic scripts | Local degree/orientation controls, specified C9, structural obstruction examples | Actually executed error checks; no graph-order sweep or proof by extrapolation |

The [round-3 audit](../audit/narayanan01/round3/README.md) binds the published bytes, separate mathematical reviews, corrected scope statement, and actual logs. Reviews are fresh-context checks within the same model family, not external peer review. First- and second-round manifests are historical records at their stated commits; they are not current HANDOFF/status hashes.

## 3. Third-round hard point: prove capacity for mixed source subsets

Write F=complement(G), n=2k+1, Δ(G)<=Δ and k>=Δ+2. Reuse the established signed identity

\[
\operatorname{per}(I+\operatorname{Adj}G)-H(G)
=|\mathcal P_+|-|\mathcal P_-|.
\]

Cycles in these auxiliary configurations use F. Every source below covers all vertices and has an empty residual path; every target has a singleton residual path and nonempty even cycle coverage. Directed cycles are taken modulo rotation, with reversal distinct for length at least three. A transposition is counted once.

S3 has one directed triangle and k−1 transpositions; S5 has one directed pentagon and k−2 transpositions. T4 has a unique directed 4-cycle, k−2 transpositions and one residual vertex. T2 has a perfect matching and one residual vertex.

### 3.1 Shared T4: add both source loads at every target

For S3, release v and merge the surviving triangle edge with an external transposition, preserving both edges in the resulting 4-cycle. Distinct outputs give

\[
d_3(s)\ge12(k-1-\Delta),\qquad b_3(t)\le8.
\]

The upper bound is 8, not merely 12: the surviving triangle edge must be one of the four cycle edges, and the original triangle has two directions. The target's diagonal matching is not part of this retained-edge relation.

For S5, use two relations. D deletes a vertex and closes the remaining four vertices **in the original direction**. E deletes a vertex, takes the unique perfect matching of the remaining path, and merges one of these two edges with an external transposition while leaving the other edge as a transposition. Assign D base weight 16 and E base weight 1.

Let q count G-chords within the pentagon and r count G-edges from it to the outside. Then 2q+r<=5Δ. The weighted source degree is at least

\[
16(5-q)+40(k-2)-8r\ge40(k-\Delta),
\]

while the weighted target indegree is at most 16·4+32(k−2)=32k. Normalizing gives, at **every common target**,

\[
\operatorname{load}(t)
\le \frac{2}{3(k-\Delta-1)}+\frac{4k}{5(k-\Delta)}.
\tag{J}
\]

When (J)<=1, every source emits weight at least one and every target receives total weight at most one. For every mixed X⊆S3 union S5,

\[
|X|\le\sum_{s\in X,t}w(s,t)
\le\sum_{t\in N(X)}1=|N(X)|.
\]

This is a joint Hall proof on the same target set. The displayed certificate has integer threshold k>=5 for Δ=0, and k>=5Δ+4 for Δ>=1. This threshold is not asserted to be optimal for existence of some injection. For Δ=0, allocating part of the S5 demand to T2 gives a joint certificate for every k>=2.

[Full switching counts, direction controls, weighted proof and canonical matching recovery](NARAYANAN_01_JOINT_SHARED_HALL.md).

### 3.2 A joint theorem for an unbounded number of odd-cycle types

Let \(\mathcal S_j\) contain one directed (2j+1)-cycle and k−j transpositions, with empty residual path. For all 1<=j<=k−Δ−1, use one relation: release v, retain the entire path Q−v, and join it to an external transposition ab, using either cross attachment and either final direction.

The target layer \(\mathcal T_j\) has one singleton residual vertex, a unique directed (2j+2)-cycle and k−j−1 transpositions. The cycle length identifies the source type reservation, so distinct layers are genuinely disjoint.

The actual distinct-neighbor and reverse bounds are

\[
\delta_j=4(2j+1)(k-j-\Delta),\qquad \rho_j=4j+4.
\]

For every mixed X in the union of all these source types,

\[
|N(X)|\ge
\sum_j\frac{2j+1}{j+1}(k-j-\Delta)|X\cap\mathcal S_j|
\ge\frac32|X|.
\tag{L}
\]

This proves Hall for the entire declared union, including an unbounded number of possible odd-cycle lengths as k grows. In particular, k>=Δ+3 includes S3 and S5 at once, with T4 and T6 explicitly reserved for their respective types.

The reservation is proved only inside this stated source union. Targets have not been shown to remain available to unrelated source families or prior cancellation stages. [Full proof, exact inverse candidates, and zero-degree boundary family](NARAYANAN_01_JOINT_LAYER_HALL.md).

### 3.3 Recovery supplied by the joint matching

Fix a canonical ordering of directed cycles and configurations. Process all sources in a fixed order, using a deterministic breadth-first augmenting-path search in the common relation. Hall prevents failure: a failed search would expose a source set with fewer target neighbors. Every augmentation increases the number of matched sources by one, so the procedure terminates after exactly the number of sources.

The resulting matching table is injective. Its inverse is the reverse lookup; without a saved table, regenerate it from G and the fixed order. This is an explicit global matching and recovery procedure, not a local decoder or a polynomial-time claim in n. The reverse-degree reconstructions in the proof enumerate candidate sources; only the selected global matching chooses which candidate owns a target.

The earlier graph-class partial results remain in [the rooted-block note](NARAYANAN_01_BLOCK_RECOVERY.md), [the K4 certificate](NARAYANAN_01_K4_BLOCK_CERTIFICATE.md), and the original complement note. They are distinct from the source-family conclusions above.

## 4. Join closure and cographs

For square-zero variables `x_v^2=0`, define

\[
P_G=\sum_{\varnothing\ne S\subseteq V}H(G[S])x^S,\qquad
Z_G=\sum_{S\subseteq V}C(G[S])x^S,\qquad
D_G=Z_G-1-P_G.
\]

Thus `D_G` has nonnegative coefficients precisely when the target holds on every induced subgraph. If `J=G_1 join G_2`, all edges between the two vertex sets are present. Unique maximal same-side path blocks give

\[
1+P_J=\frac{(1+P_1)(1+P_2)}{1-P_1P_2},\qquad
Z_J=\frac{Z_1Z_2}{1-P_1P_2}.
\]

The second denominator counts unordered sets of crossing directed cycles; a cycle with `k` blocks in each side has exactly `k` side-1 starting blocks. This includes a crossing 2-cycle exactly once.

Subtracting yields

\[
D_J=\frac{D_1(1+P_2)+(1+P_1)D_2+D_1D_2}{1-P_1P_2}.
\tag{2}
\]

The inverse is a finite geometric series with nonnegative coefficients. Disjoint union similarly satisfies

\[
D_{G_1\sqcup G_2}=D_1(1+P_2)+(1+P_1)D_2+D_1D_2+P_1P_2.
\tag{3}
\]

Equations (2)–(3) prove closure, hence all cographs. More generally one may start from any proved hereditary class, including the complement-odd-cycle class above and the spectral class below, and repeatedly apply these operations. The full cross-edge hypothesis in (2) is essential to the displayed factorization.

[Complete block-counting proof and equality cases](NARAYANAN_01_JOIN_CLOSURE.md).

## 5. Spectral criterion and a failed general shortcut

Put `B=Adj(G)`, `M=J-B=I+Adj(F)`. Irving–Omar Proposition 2 and fixed-point expansion give

\[
H(G)=\sum_S\det(M[S])\operatorname{per}(B[V\setminus S]),\qquad
C(G)=\sum_S\operatorname{per}(B[V\setminus S]).
\]

Therefore `det(M[S])<=1` for every principal submatrix is sufficient. It follows if `M` has at most one strictly negative eigenvalue: every principal submatrix inherits this bound by interlacing; with one negative eigenvalue its determinant is nonpositive, and with none Hadamard bounds the positive-semidefinite determinant by the unit diagonal product.

This is a sufficient condition, **not** a property of all graphs. For `G=C_5`, `det(M)=3`, whereas `C(G)=13` and `H(G)=10`. The termwise shortcut fails; the original inequality does not.

## 6. Failed allocations and the first remaining obligation

### 6.1 The specified one-cycle baseline

Releasing a triangle vertex and otherwise changing only that triangle gives three S3-to-T2 outputs per source. Every T2 target has at least 2(k−Δ)>=4 incoming sources: all but at most Δ of its matching edges can close a triangle through the residual vertex, each in two directions. Thus this restricted operation lacks capacity.

The named C9 control was independently checked: S3=462, T2=324. Its other recorded counts are S5=1206 and T4=1944. These distinguish the target families: 462/324 is not a T4 obstruction, and 1668<1944 does not prove Hall for arbitrary mixed subsets.

### 6.2 Shared T4 cannot cover the entire original parameter range

For G empty, the exact symbolic ratio is

\[
\frac{|S3|+|S5|}{|T4|}=\frac{2}{3(k-1)}+\frac45.
\]

It exceeds one for k=2,3,4, giving 22/15, 17/15, 46/45. A universal joint matching under only k>=Δ+2 therefore needs additional targets or a different scope. This is a capacity obstruction to that restricted target set, not to Narayanan.

### 6.3 The lifted layer has an actual zero-degree boundary

For any Δ>=5, let G be K_(5,Δ) plus Δ isolated vertices. Then n=2(Δ+2)+1, so k=Δ+2. Put the pentagon on the five-vertex part, and pair each vertex of the Δ-part with one isolated vertex to obtain the external transpositions in F. Each external pair has only one endpoint F-adjacent to the pentagon. Consequently none can close Q−v into a 6-cycle: the prescribed S5-to-T6 relation has degree zero at this source.

Thus the layer proof cannot simply replace k>=Δ+3 by k>=Δ+2. This graph does not refute a richer joint matching or the original inequality.

### 6.4 Uniform common-base budgets fail on an unbounded family

If all triangle and pentagon sources are uniformly released to their three/five T2 matching bases, while each T4 target gives half its capacity to each of its two matching resolutions, a base B would need

\[
\frac{2t(B)}3+\frac{p(B)}5\le1+\frac{q(B)}2.
\]

[The common-base note](NARAYANAN_01_COMMON_BASE_OBSTRUCTION.md) constructs graphs with k=4m+1, Δ=k−2, for every m>=1. At its designated base, t=k, p=2k² and q=2k. Demand is 2k/3+2k²/5, capacity is 1+k, and their ratio grows without bound. This disproves the specified pointwise certificate. It is not a Hall-deficient subset for the full relation and does not rule out nonuniform redistribution.

### 6.5 The old bridge collision remains a separate failure

For F consisting of K4(0123), K3(456) and bridge34, k=3 and Δ(G)=4, outside the density regime. Among the old nine A_D, six have type3+4 and three have type3+2+2. The latter **are S3 sources**, but the new merge relation gives them degree zero because the proposed 4-cycle would cross a bridge. The old B input has a two-vertex residual path, outside the present source domain. No new theorem claims to recover or vacate those old targets.

This distinction corrects a P1 scope error in the initial shared-Hall draft; the corrected draft, superseded initial bytes and exact diff are retained in the round-3 audit.

**First unclosed obligation:** under the original boundary k=Δ+2, find a common relation and state-dependent capacity assignment for S3 union S5 across T2/T4/T6 or other explicitly defined targets that handles the actual zero-degree family and the failed uniform-base budget. Then include longer odd cycles, source types such as3+4, multiple odd cycles, and nonempty residual paths in the same allocation. The current target reservations have not been justified against these omitted sources.

## 7. Lean correspondence and compiled scope

[`Narayanan01.lean`](../Narayanan01.lean) contains

```lean
def Conjecture : Prop :=
  ∀ n : ℕ, 1 ≤ n → ∀ G : SimpleGraph (Fin n),
    hamiltonCount G ≤ (loopedAdjacency G).permanent
```

The file proves `loopedAdjacency G = 1 + G.adjMatrix ℕ`, both indicator/count identities, `permanent_eq_legalCount`, the equivalence with the order-weight/cycle-weight statement, and the `n=1` boundary. `Conjecture` is a definition of an obligation, not a theorem and not an axiom. No restricted graph hypothesis is smuggled into that obligation.

- Lean 4.36.0; Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.
- Actual author source compilation and axiom audit both exited 0.
- All 11 audited interpretation/boundary lemmas use only `propext`, `Classical.choice`, `Quot.sound`.
- [Actual command/output log](../audit/narayanan01/lean_compile.log), [environment and reproduction](../audit/narayanan01/lean_environment.md), and [audit source](../audit/narayanan01/lean_axioms.lean).
- The complement cancellation, join closure, spectral corollaries, rooted block recovery and K4 certificate have **not** been formalized in Lean.
- Rounds 2 and 3 did not alter or recompile `Narayanan01.lean`; its SHA256 still matches the actually compiled round-1 source: `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`.
- No existing Main/CRIM target or CI workflow was changed or run by this checkpoint.
- New [issue #20](https://github.com/hang4309/open-math-research/issues/20) was read and its configuration findings confirmed: the Lake file defines only Main, and the workflow neither triggers on this branch push nor builds/audits Narayanan01. The retained Narayanan evidence is local compilation, with no new Narayanan CI success claim. This issue remains open.
- None of the third-round joint Hall proofs or obstruction proofs is Lean formalized.

## 8. Next task

Continue this same branch and the exact symmetric 0/1 target. Start with joint allocation at k=Δ+2: the pentagon lift can have degree zero, and the uniform matching-base budget fails by an unbounded factor. Any replacement must handle mixed source subsets, not merely show that each source type separately matches or that total target count is large enough.

The old bridge collision remains unresolved by the new relation. Other cycle types and nonempty residual paths are still outside the current joint domain. Read the latest HANDOFF and issues first; do not rerun prior rounds or expand finite tables. Keep main, CRIM, PR #5, Lean statements and existing CI unchanged for this research continuation.

The full all-graph inequality remains unproved here.
