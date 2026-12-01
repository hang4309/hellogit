# Narayanan 0/1 inequality — research checkpoint

**Date:** 2026-12-01 (UTC+8).  
**Branch:** `narayanan-01-20261201`, based on main `f82d7321cad795548e12c22adcfe503092250e91`.  
**Overall status:** arbitrary-size unrestricted conjecture **OPEN**. Complete arguments for specified graph classes; exact Lean statement and counting interpretations compiled. No priority claim.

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

| Item | Mathematical scope | Status |
|---|---|---|
| Full target | All finite simple undirected graphs, all `n>=1` | **Unproved** |
| Complement signed identity | Every finite simple graph, including auxiliary empty graph | Complete inclusion–exclusion derivation; also a corollary of existing Irving–Omar machinery |
| Complement with pairwise vertex-disjoint odd cycles | Every `n`; condition is on **all simple odd cycles**, not a cycle basis | Complete signed-count injection and explicit recovery algorithm; partial theorem |
| Co-bipartite graphs | Complement bipartite | Direct nonnegative specialization; strict unless `G` is complete |
| Join and disjoint-union closure | The target holds on **every induced subgraph** of each input | Complete coefficientwise defect formulas; partial structural theorem |
| Cographs | Constructed from single vertices by join/disjoint union, arbitrary size | Consequence of closure; equality exactly for complete nonempty graphs |
| Spectral sufficient condition | `I+Adj(complement G)` has at most one strictly negative eigenvalue | Application of published identity, interlacing and Hadamard; partial theorem |
| Lean statement and basic interpretations | Exact target as a `Prop`, count/weight equivalences, `n=1` | Actual Lean 4.36 compilation exit 0; no proof of the full target or the structural partial theorems |
| Finite scripts | Explicit orientation/rotation/recovery/empty-set tests | Error-detection evidence only |
| Originality | Identities and restricted-class consequences | **Unconfirmed**; no priority claim |

The frozen mathematical drafts and their acceptance boundaries are reviewed separately in [the audit summary](../audit/narayanan01/REVIEW.md). These are fresh-context checks by the same model family, not human or external peer review. The argument itself, not the examples, is what supports the arbitrary-size partial results.

## 3. Main structural result: a recoverable cancellation

Write `F=complement(G)` and `A_F=Adj(F)`. The exact identity is

\[
C(G)=\sum_{S\subseteq V}(-1)^{|S|}\operatorname{per}(A_F[S])H(G[V\setminus S]).
\tag{1}
\]

The empty-set summand is `H(G)`. Regard every remaining summand as a configuration consisting of disjoint directed `F`-cycles (including 2-cycles) on `S`, and a Hamilton ordering of `G[V\S]`. Then

\[
C(G)-H(G)=|\mathcal P_+|-|\mathcal P_-|,
\]

where positive configurations cover a **nonempty even** number of vertices and negative ones cover an odd number. An injection into the empty-cycle contribution would not suffice; that term has already been subtracted.

Assume all simple odd cycles of `F` are pairwise vertex-disjoint. In a negative configuration choose its first odd cycle `Q` in a fixed label order. Encode its two directions as 0 and 1. Every vertex `r` outside `Q` has at most one `F`-neighbor on `Q`: two such neighbors and the odd-length arc of `Q` would create a second odd cycle intersecting `Q`.

Consequently, for a nonempty residual path with first vertex `r`, at least two vertices of `Q` are `G`-neighbors of `r`. Choose the first two by label, and use the cycle direction to pick one vertex `v`. If the path is empty, choose the first two vertices of `Q` directly. Prepend `v` to the path and replace `Q-v` by the consecutive-edge perfect matching of its even-length path, interpreted as 2-cycles. The covered set loses one vertex and remains nonempty.

**Recovery:** the new path's first vertex `v` lies in a unique odd cycle of the fixed graph `F`, which identifies `Q`. Delete `v`, recompute the two candidates, recover the direction from which candidate `v` was, and replace the matching on `Q-v` by that directed cycle. All other cycles remain unchanged. This recovers the whole input, proving injectivity for every `n`.

[Full proof, conventions, and provenance](NARAYANAN_01_COMPLEMENT_CANCELLATION.md).

Equation (1) is credited to a specialization/inversion of [Irving–Omar, arXiv:2412.10572v3, Lemma 1](https://arxiv.org/html/2412.10572v3); the branch also supplies a direct inclusion–exclusion proof. It is not advertised as a newly discovered identity.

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

## 6. Exact open frontier and failed extensions

The full target would follow from an injection `P_- -> P_+` in (1) for arbitrary `F`. The present construction leaves two unresolved cases when odd cycles intersect:

1. **No legal released vertex:** `F=K_4`, a directed triangle `Q`, and the fourth vertex as the residual singleton path. The path endpoint has no `G`-neighbor in `Q`, so prepending a cycle vertex is impossible.
2. **Lost cycle identity / an actual collision:** let `F` have triangles `012` and `034` sharing only vertex 0. The two negative configurations `((012),(34); empty path)` and `((034),(12); empty path)` both map under the unmodified rule to `((12),(34); [0])`. Thus the first path vertex no longer identifies the removed cycle. This collision is recorded by the fresh-context review; it is outside the theorem's hypotheses.

Neither example refutes the original inequality. They refute attempts to remove the current construction's hypotheses without adding information.

One candidate operation is to absorb the first residual-path vertex into an odd cycle, producing an even cycle instead of releasing a vertex. Its sign changes correctly, but no invariant currently recovers the absorbed vertex, original odd cycle, insertion edge, and path order while also avoiding collisions with the release operation. **This is the first unclosed constructive condition.**

A separate impossible shortcut is to require the output permutation to use only the edges of its input Hamilton path. All such outputs are involutions; on `K_3` there are 6 input orders but only 4 involutions. A successful full injection must sometimes use graph edges outside the input path.

Consequences for any minimum-size counterexample, if one exists:

- `G` and its complement are both connected;
- the complement has two intersecting simple odd cycles;
- `I+Adj(complement G)` has at least two strictly negative eigenvalues.

These necessary conditions follow from the accepted partial results; they are not an existence claim or a finite-search result.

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
- The complement cancellation, join closure, and spectral corollaries have **not** been formalized in Lean.
- No existing Main/CRIM target or CI workflow was changed or run by this checkpoint.

## 8. Next task

Remain on this branch and this exact 0/1 target. First develop and disprove/test candidate recovery invariants for the release/absorb operations in the two explicit overlapping-cycle obstructions above. Use the signed identity and join reductions already proved. Do not repeat the co-bipartite argument, replace the theorem by a finite bound, or expand enumeration tables as a substitute for an invariant.

The original all-graph statement remains open in this checkpoint even if all scripts and the statement module compile. No direct Hamilton-order-to-legal-permutation injection for arbitrary graphs has been constructed.
