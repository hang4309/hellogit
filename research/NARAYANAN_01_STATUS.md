# Narayanan 0/1 inequality — research checkpoint

**Date:** 2026-12-01 (UTC+8).  
**Branch:** `narayanan-01-20261201`, based on main `f82d7321cad795548e12c22adcfe503092250e91`.  
**Round 2 continuation baseline:** `62f27e2956b7d030751cbc0ae9c78a2b880706aa`.  
**Overall status:** no proof of the unrestricted conjecture in this project. Complete arguments for the specified arbitrary-size subclasses; the exact Lean target and basic interpretations were compiled in round 1. No new Lean proof or priority claim.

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
| Full target | All finite simple undirected graphs, all `n>=1` | **Unproved here** |
| Rooted block recovery, round 2 | Every block of `F=complement(G)` is bipartite or a single simple odd cycle; includes all cactus complements | Complete negative-to-nonempty-positive injection with explicit recovery; arbitrary `n` |
| Single K4 block certificate, round 2 | One nonbipartite block, equal to K3 or K4, with arbitrary bipartite blocks; hereditary join closure permits one such block per F-component | Complete grouped count proof for arbitrary external size; **not** a unified release/absorb decoder |
| K4 external-endpoint release, round 2 | Selected triangle lies in a K4 block B, and the residual path is empty or starts outside B | Complete local injection and recovery; **not** a theorem for all K4-block graphs |
| Pure absorption no-go, round 2 | Even `m>=4`, F=K_m, only a single m-cycle allowed as output | Exact capacity obstruction `m(m-2)!>(m-1)!`; not a counterexample to the target |
| Release/absorb composition no-go, round 2 | K4 and triangle joined by a bridge; fixed external state | All nine local full-cover absorption outputs already occur as release images; explicit seven-vertex mechanism counterexample |
| First-round signed identity | Every finite simple graph, including auxiliary empty graph | Reused, not re-derived; credited to existing Irving–Omar machinery with an elementary proof in the branch |
| First-round restricted results | Pairwise vertex-disjoint complement odd cycles; join/union closure; cographs; spectral criterion | Retained with their original hypotheses; odd-cycle-disjoint class is contained in the new block class |
| Lean target and basic interpretations | Exact full target as a `Prop`, count/weight equivalences, `n=1` | Round-1 source and compilation evidence unchanged; **none of the round-2 structural proofs is formalized** |
| Targeted programs | Explicit boundary, direction, recovery, and failed-rule controls | Diagnostic checks only, not arbitrary-size proof or graph enumeration |
| Originality | All partial consequences and constructions | **Unconfirmed**; no claim of priority |

The [round-2 audit](../audit/narayanan01/round2/README.md) binds the frozen drafts, separate fresh-context reviews, publication edits and checks. These are same-model, role-separated checks, not human or external peer review. The [first-round audit](../audit/narayanan01/REVIEW.md) and its manifest are historical records bound to commit `62f27e2`, not new validation of files changed in this round.

## 3. The hard point now closed at cut vertices

Use the established signed identity, with `F=complement(G)`:

\[
C(G)-H(G)=|\mathcal P_+|-|\mathcal P_-|.
\tag{1}
\]

A configuration consists of disjoint directed F-cycles of length at least two and an ordered G-path on the remaining vertices. The positive class requires a **nonempty even** covered set; the negative class has an odd covered set. The empty-cycle term is already H(G) and cannot be used as an output.

### 3.1 Rooted block ownership preserves the missing information

Assume every F-block is bipartite or a single simple odd cycle. A selected odd cycle Q in a negative configuration is therefore an entire odd-cycle block. Use the incidence forest whose nodes are all vertices and all blocks, with each block joined to its vertices. Fix a total order once and for all.

If the original residual path P starts at r, root its F-component at r; root all other components at their smallest vertex. If P is empty, use the smallest-vertex root in every component. Let a_P(Q) be the unique parent vertex of the block Q. All vertices of Q except a_P(Q) are children of Q. If P is nonempty, all of them are G-neighbors of r: an F-edge rv would make v the rootward entry into Q, forcing v=a_P(Q).

Choose the first two vertices of Q minus its parent vertex and use the direction of Q to choose v. Replace Q by the unique perfect matching of the path Q-v, interpreted as 2-cycles, and prepend v to P. The covered count decreases by one and at least two vertices remain covered.

**Recovery is in this order:** read v from the output path; delete v to recover the entire original ordered P; rebuild the roots from P; read the unique parent block of v, which is Q; recompute the two candidates to recover the direction; replace the matching on Q-v by that directed Q. No extra annotation is stored in the output. A released cut vertex may have arbitrarily many child blocks and still has only one parent block.

This supplies a left inverse and hence an injection for every n. It includes arbitrary odd cycles meeting at cut vertices, arbitrary block-tree depth, and arbitrary bipartite blocks. [Full proof and inverse](NARAYANAN_01_BLOCK_RECOVERY.md).

The old butterfly collision is explicitly removed. For triangles 012 and 034 sharing 0, with P empty and root 0, the four oriented inputs release 1, 2, 3, 4 respectively. None releases 0. The corresponding outputs are `(02),(34);[1]`, `(01),(34);[2]`, `(04),(12);[3]`, and `(03),(12);[4]`.

### 3.2 K4: a separate unbounded count certificate

The same rooted-cycle-block theorem does **not** include K4. For Q a triangle and r its remaining vertex, no Q-vertex can be prepended to r in G.

A separate theorem handles a distinguished K4 block B when every other F-block is bipartite. Fix the outside cycle family D, which then has even sign, and the outside word sigma obtained by deleting B-vertices from P. The word is allowed to have bad G-adjacencies: those internal slots must receive B-vertices. Let t<=4 be the available B-vertices and R_j the number of ways to insert j distinct available vertices in distinct eligible slots while filling every bad slot. At most one B-vertex goes in a slot, since B is a clique in F.

The signed differences using a nonempty internal cycle family are

\[
L_2=R_0,\qquad L_3=R_1-2R_0,\qquad
L_4=9R_0+R_2-2R_1.
\]

Every outside vertex has at most one F-neighbor in B. This makes each endpoint slot eligible for at least three vertices when t=4, and each internal slot for at least two. The slot inequalities prove L_t>=0 for **every length and ordering of sigma**, including words that are not paths before insertion. The nine full B-covers are six directed 4-cycles and three double transpositions; the matching states supply the missing capacity at bare K4, where the comparison is 9>=8.

All negative configurations appear in these groups. Every positive term used has an internal cycle and thus nonempty coverage. Additional empty-internal-cycle states have even external sign and can be discarded. This proves the arbitrary-size subclass without claiming a reversible block-tree composition. [Complete certificate, including mandatory slots and nonempty coverage](NARAYANAN_01_K4_BLOCK_CERTIFICATE.md).

For a selected K4 triangle whose path starts **outside** its block, a local extension of the parent-block map is reversible: the parent block of the output head identifies B, and the unique 2-cycle entirely in B identifies the other two vertices of Q. This is a local lemma only. [Proof and limits](NARAYANAN_01_LOCAL_SWITCHING_OBSTRUCTIONS.md).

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

## 6. The first unclosed obligation: compose the moves without losing the acted-on block

Overlap at cut vertices is now resolved for the block class in Section 3.1. Overlap inside a general nonbipartite block is not resolved. In particular, neither the K4 certificate nor its local decoder has been combined with the release map into a collision-free global map.

Three exact obstructions delimit the next step:

1. **Pure single-cycle absorption is impossible on an unbounded family.** For even m>=4 and F=K_m, an (m-1)-cycle plus its remaining singleton path gives m(m-2)! negative inputs, but only (m-1)! directed m-cycle outputs. The first case is K4: 8>6. The original inequality holds on these graphs; the specified operation cannot be injective.
2. **Adding all matching codes still does not compose with existing release images.** Let F have K4 block 0123, triangle 456, and bridge 3–4. For each of the nine even full covers D of 0123, the negative input `A_D=(D,(456);empty)` releases 5 by the parent-block rule and produces `Y_D=(D,(46);[5])`. The other negative input `B_in=((123),(46);[0,5])` has no front-release option in its K4. Any absorption that leaves `(46)` and the suffix `[5]` unchanged and fully covers 0123 must land at one of these nine Y_D, all already occupied. Both inputs have only one odd cycle, so merely changing the priority of odd-cycle selection does not fix the problem.
3. **Unsigned local certificates do not automatically iterate.** For two K4 blocks sharing a cut vertex, fix an outside directed triangle in the second block and an empty outside word. The first block's local surplus is 9-8=1, but the odd outside cycle reverses its sign: the fixed group has 9 negative states and 8 positive states. It is not a counterexample to the total inequality, but it refutes an unqualified blockwise multiplication argument.

The next constructive obligation is a **signed boundary invariant or a reversible chain of reassignments** that distinguishes “this block absorbed the old path head” from “this block was already evenly covered while another block released a vertex.” It must recover the affected block, original cycle and orientation, original ordered path, and all other cycles, while keeping the target coverage nonempty. It must also survive the seven-vertex collision above and odd external cycle families. No such general invariant or termination argument has been proved.

The separate first-round path-edge-only no-go and the full-cross-edge requirement for join closure remain unchanged. Do not infer a result for arbitrary directed matrices, zero diagonals, or real weights from any of these constructions.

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
- Round 2 did not alter or recompile `Narayanan01.lean`; its SHA256 still matches the actually compiled round-1 source: `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`.
- No existing Main/CRIM target or CI workflow was changed or run by this checkpoint.

## 8. Next task

Remain on `narayanan-01-20261201` and the exact arbitrary-size symmetric 0/1 target. Start from the seven-vertex bridge collision in Section 6, not from the now-closed butterfly problem. Seek an operation that can reassign some existing release images or retain a signed boundary state. A proof of local capacity without recoverable block selection is insufficient.

Read the latest HANDOFF and new issues first. Do not repeat first-round source checks or expand finite graph tables. Keep main, Draft PR #5, existing Lean modules and workflows unchanged. Publish only statements with their exact scope, actual verification status, and first unclosed obligation.

The original all-graph statement remains unproved in this checkpoint. No direct Hamilton-order-to-legal-permutation injection for arbitrary graphs has been constructed.
