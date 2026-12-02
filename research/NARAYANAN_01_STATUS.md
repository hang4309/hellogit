# Narayanan 0/1 inequality — round 9 checkpoint

Date: 2026-12-02 (UTC+8). Branch: `narayanan-01-20261201`.
Continuation baseline: `5bfe060ba72d72768568b8346b54cbfa8b2e35f0`.

**The original all-n, all-graph target remains unfinished.** Round 9 jointly counts actual S/C/P inverse slots and safely amplifies selected old non-I edges beyond their raw bounds. An explicit unbounded family has genuinely eligible old rows with eta<2/3 whose residual I mass is completely transferred. This is a new transfer domain, not a proved strict enlargement of the final B coverage after every old actual-Lambda test. A separate exact recurrence extends entire twin nonneighbor classes to arbitrary internal modules, with a direct recoverable cancellation. No new Lean or CI result is claimed.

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

## 2. Status ledger and preserved inputs

| Item | Exact scope | Current status |
|---|---|---|
| Original target | Every n>=1 and every simple undirected G | **Unfinished** |
| Current allocation | All previously admitted O/A/P/B, each actual whole row normalized to one | Retained; every real column is charged once |
| Full residual network | All current rows, true legal edges, actual column slack | Exact flow/cut and recoverable matching interface; not itself a new all-n theorem |
| Actual T2 amplification | Joint S/C/P inverse identities, targets retaining a transposition | Allows selected old edges above raw weight while preserving every other row |
| Bounded-root transfer criterion | Integer d>=1; two odd outputs at least five, root degree on their union <=d | Joint inverse bound floor(d^2/2)+d; unbounded cycle lengths |
| Near-bipartite carrier | Every e divisible by six, e>=432 | Entire old I ancestor union clears by short S segments of lengths 3 and 5 |
| Genuine eta<1 anchor | Original Gamma-qualified V/D old ancestors in that carrier | eta<2/3; more than 1/3 of residual I row fully moved |
| Novelty limitation | B in the explicit carrier | Not proved to fail all round-8 actual-Lambda tests; no claim of strict new final B coverage |
| Restricted-channel obstruction | Every odd L>=5; chordless Q plus three matching edges with almost complete cross edges | True old O source has eta=0 and no original S/C/P neighbor; not a global Hall counterexample |
| Round-8 low-z and cleared pools | Four low-z domains and all applicable joint local P/B allocations | Retained without rerunning |
| Round-8 M65 periodic family | e divisible by six, e>=6804 | Already repaired; not an unresolved example |
| Module nonneighbors | Entire X, external all-or-none adjacency, arbitrary B[X] | Exact nonnegative correction, block-preserving bijection, hereditary deletion |
| First remaining main obligation | Actually short B rows after all applicable transfers | Full mixed residual cuts through other all-even or two-odd columns remain open |
| Other source domains | General low Psi/Theta, other odd lengths, multiple odd negatives, nonempty paths | Unresolved; K4–bridge–triangle remains unpassed |
| Lean and #20 | Historical round-1 correspondence and n=1 | Unchanged; no new compilation or CI success claim |

New manuscripts: [actual T2 amplification and flow](NARAYANAN_01_ACTUAL_T2_AMPLIFICATION.md), [explicit hub carrier](NARAYANAN_01_HUB_BIPARTITE_TRANSPORT.md), [module nonneighbor recurrence](NARAYANAN_01_MODULE_NONNEIGHBORS.md). Frozen hashes, independent-context same-model reviews, executed diagnostic logs and public reproduction are in [round-9 evidence](../audit/narayanan01/round9/README.md). These checks are not external certification, independent-model validation, or Lean proofs.

The unchanged O is fifth-round U5, or the already compatible S0 union U5 under fourth-round MAIN hypotheses, with MAIN on S0 and fifth-round weights on the remainder. Actual q>=1 is not substituted for original Gamma eligibility. The separate Delta=4,k=6 supplement reserving T33 is not automatically included.

All earlier proof/evidence bytes remain unchanged. In particular retain the [round-8 joint table](NARAYANAN_01_B_LOW_RESIDUAL_HALL.md), [five-point kernel](NARAYANAN_01_B_FIVE_VERTEX_SWITCHING.md), [periodic repair](NARAYANAN_01_PERIODIC_ALLOCATION_REPAIR.md), [twin recurrence](NARAYANAN_01_TWIN_NONNEIGHBORS.md), [fifth-round common table](NARAYANAN_01_TWO_ODD_JOINT_HALL.md), [triangle table](NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md), [pentagon table](NARAYANAN_01_PENTAGON_JOINT_RESIDUAL.md), [four-cycle identity exclusion](NARAYANAN_01_PENTAGON_FOUR_CYCLE_CAPACITY.md), [general vertex correction](NARAYANAN_01_NEAR_UNIVERSAL_REDUCTION.md) and [nested-neighbor theorem](NARAYANAN_01_NESTED_TWO_NONNEIGHBORS.md). No previous diagnostic suite was rerun. Existing e>=8Delta+6 and e>=24Delta+20 domains retain their scopes.

## 3. Main result: actual inverse slots and joint old-row transfer

Fix even e>=6, n=e+5, F=complement(G), A=Q3+R_(e+2), P=Q5+R_e and B=Q3+R_e+one transposition. Sources have empty residual paths; long cycles are directed modulo rotation only, reversal is distinct and transpositions count once. Normalize every admitted old and new row to one before computing any residual capacity.

### 3.1 Full-table residual network and recovery

For current table f on U and new sources N, allow only actual legal source-target edges, including the support of f. Use source-to-new-row capacity one, source-row-to-target infinite capacity, target-to-current-row reverse capacity f(s,t), and target-to-sink capacity 1-sum_s f(s,t). All modern P/B rows are present.

A full flow gives a common reassignment by adding forward and subtracting reverse flow. Conversely, the signed difference from any common feasible table decomposes into alternating paths and cycles; retaining the new-source paths gives a full flow. For a finite cut with source-side rows X and targets Y, legality forces N_R(X) subset Y. Its exact capacity is

    |N minus X| + |Y| - |U intersect X|.

Thus the first unresolved obligation concerns all mixed cuts, not a residual mass asserted to be immovable. A unit fractional table proves Hall; a fixed object ordering and ordinary augmenting matching then yield a determinate global matching and recovery by recomputation. The local inverse slots establish valid relations and degrees; they are not themselves a claimed unmarked injection. This interface is not counted as a new unbounded theorem by itself.

### 3.2 Actual-column amplification

Remove selected rows Z from f. Put c_Z(t)=1-sum_(u notin Z) f(u,t), and let d_Z(t) count selected legal replacement neighbors. If every selected row has sum_t c_Z(t)/d_Z(t)>=1, normalize these replacement weights by its actual row. All old units survive and all columns remain at most one. This treats shared sources and columns once and includes capacity released by the selected rows themselves.

For a rooted double-odd target with concrete directed cycles A,B, let d_A,d_B count root neighbors and c_A,c_B count cycle edges whose two endpoints neighbor the root. Complete actual old S/C/P inverse slots satisfy

    m_O(t)<=2 d_A d_B+c_A+c_B+1_(|A|=3)d_A+1_(|B|=3)d_B.

The S term includes both cycle orders and all cuts; C includes both preserved-odd identities; old P includes all possible root partners on each triangle with its already fixed direction. There are no private copies of the target for different channels or fibers.

Let kappa be the smaller of this bound and the old D_*=2ab+a+b+3*1_(a=3)+3*1_(b=3). On selected replacement edges use 1/kappa, then divide by the actual whole row W(o)>=1. Every changed edge is at most 1/kappa; every unchanged old edge is at most 1/D_*<=1/kappa, and the total possible old degree is at most kappa. Thus total column load stays at most one. These targets retain a transposition, so the round-8 modern A/P two-odd rows and all-even B rows do not occupy them.

If another previous amplification has changed external edges beyond their raw bounds, merge those rows into the same Z or return to the exact c_Z rule; one cannot repeatedly assume the raw bound. For an integer d>=1, if both output odd cycles are at least five and d_A+d_B<=d, the inverse degree is at most floor(d^2/2)+d. At least this many distinct S outputs per selected source suffice, with no upper bound on cycle lengths. The initial draft omitted d>0; review caught the vacuous zero-output case at d=0. The author corrected this boundary before final review/publication, preserving the original draft and exact amendment evidence. The carrier theorem is unaffected.

### 3.3 A genuine eta<1 unbounded transfer domain

For every e divisible by six with e>=432, let S induce K5 and H=Z/e. Include all natural parity-crossing edges of H, same-side cyclic distances two and four, and make vertices 1,2 universal within H. Join each S vertex exactly to N={0,3,...,e-3}. Retain the natural directed e-cycle R. Here z=e/3, B-J=0 and P-M=0; P-C is present and must not be discarded.

For every genuinely eligible old I ancestor of local V/D columns, direction-preserving splits with short odd segments 3 and 5, avoiding hub roots, provide at least 2(e-10) and 2(e-12) different outputs. A nonhub root has at most five same-side neighbors. The long output odd cycle has at most one exceptional S point, and all other cycle edges cross the natural bipartition. Its C insertion slots are at most twelve. All possible old S/C/P inverse identities are consequently bounded by 3e+54 and 5e+77, respectively.

Hence the common replacement row is at least

    2(e-10)/(3e+54)+2(e-12)/(5e+77)
    =1+(e^2-411e-6994)/((3e+54)(5e+77))>1.

The numerator is 2078 at e=432 and increases thereafter. These source unions can share actual two-odd columns; the joint degree proof pays for all such sharing.

Deleting the hub block gives Q=(v,3,...,e-1,0). D-type old ancestors have K_D=2/3+6/e; V-type have K_V=6(e-3)/(7e-4). Their original S row exceeds 36/77-316/(77e), establishing original Gamma>1 in both cases. Actual non-I rows are eta_D=S+8/(7e-1) and eta_V=S+4/(7e-1), both strictly below 2/3. Round-8 raw-weight priority therefore leaves over one third of an I unit row, which this new rule transfers completely.

After clearing all actual old V/D ancestors, reassign all local P and B whole rows, including already admitted ones. P D/V edge weights are 1/15 and 2/15; B I/D edge weights are 1/18 and 1/9. Every row equals one and every actual column has total load 8/15+4/9=44/45. Removed old P-C/M and B edges release other capacity. Other rows remain in place.

**This proves a new eta<1 transfer domain, not a strictly new final B coverage domain.** The carrier's B rows have not been proved to fail all prior actual-Lambda tests. The gain is a real unbounded common transfer of true old load that the eta>=1 rule could not clear, with all current rows and columns preserved.

### 3.4 Retained round-8 domains and stronger strategy boundary

The four low-z ranges, arbitrary five-point support analysis and cleared-fiber P/B allocation remain available. The M65 periodic family with e>=6804 is already repaired by S>1 and is not tested or relisted as unresolved here. If an isolated chordless odd-component extension leaves no remaining B, do not start a new allocation on that empty domain.

A different infinite construction excludes universal clearing solely through original non-I channels. Take odd L>=5, chordless Q=C_L, and six other vertices inducing only ab,cd,fg. Include all cross edges except q0-a. The actual old source Q+{ab,cd,fg} has no S, C or old-P output at all, but original K=(6L-2)/(L+1)>1. Thus it really belongs to O and eta=0.

It is a true old I neighbor of a local B-D column: release q0 and borrow ab to form R_(L+1), giving [q0]+R+cd+fg; the B source triangle(q0,c,d)+R+fg releases directly to that same column. G is connected through one bridge. This only blocks universal removal of old I mass using the original non-I relations. It neither proves that this B is actually remaining nor excludes other I/all-even destinations or complete alternating chains.

## 4. Independent short branch: module nonneighbors and direct cancellation

Let X be all nonneighbors of v in G, B=G-v, Y=V(B), W=Y minus X. Assume every W vertex is adjacent to all or none of X, with B[X] arbitrary. Define c_X(S) as the count of directed Hamilton paths on B[S] whose ends are in W, with c_X(empty)=1. Define p_X(T) on B[X union T] to count nonempty directed Hamilton paths whose ends are in X; put p_empty(T)=0. Then

    D(G)=sum_(S subset Y)c_X(S)D(B[Y minus S])
         +sum_(T subset W)H(B[W minus T])p_X(T).

The second term counts actual residual pairs: the first path avoids X and the second contains all X with both ends in X. There is no extra factor of two or a block-count weight.

Partition covering path pairs by the unordered collection of their maximal directed X blocks, retaining each block's complete internal order. Compress each block to a labelled independent false twin with the common external neighborhood. Distinct block atoms cannot be adjacent, exactly enforcing maximality. Compression and expansion preserve every path-pair endpoint condition and recover the layer from the actual output. Use only the quotient path-pair identity, never a quotient permanent.

The marked singleton-output cancellation has a direct inverse. If the marked twin is the first twin in the first path, simply remove the mark. Otherwise move the entire interval after the first twin through the marked twin to follow the singleton second path. Inverse: insert the second path's tail after the first twin of the remaining first path and mark the inserted tail's endpoint. The first twin remains the same anchor. At block level all reversals act on atom order, keeping each block's internal direction fixed. A vertexwise reversal would leave a fixed directed layer, and a vertexwise twins replacement may require a missing internal edge; neither is used.

With zero or one block there is no exceptional input; the one-block output remains in the residual term. Empty paths and X empty/singleton recover the earlier universal/near-universal rules. This supplies a collision-free global bijection with no extra mark or matching search.

If P(K) denotes validity on every induced subgraph, module restriction is hereditary, giving P(G) iff P(G-v). Thus every vertex v of an induced-minimal counterexample has N_F(v) non-modular in F-v: some outside vertex distinguishes two of its neighbors. This contains the old delta(F)>=2 condition but does not claim that F has no other nontrivial modules. Old twin classes, cographs and leaf complete-bipartite examples are not counted again as new graph classes. Ordinary incomparable two-nonneighbor sets and general nonmodules remain outside the result.

## 5. Join closure and cographs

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

## 6. Spectral criterion and a failed general shortcut

Put `B=Adj(G)`, `M=J-B=I+Adj(F)`. Irving–Omar Proposition 2 and fixed-point expansion give

\[
H(G)=\sum_S\det(M[S])\operatorname{per}(B[V\setminus S]),\qquad
C(G)=\sum_S\operatorname{per}(B[V\setminus S]).
\]

Therefore `det(M[S])<=1` for every principal submatrix is sufficient. It follows if `M` has at most one strictly negative eigenvalue: every principal submatrix inherits this bound by interlacing; with one negative eigenvalue its determinant is nonpositive, and with none Hadamard bounds the positive-semidefinite determinant by the unit diagonal product.

This is a sufficient condition, **not** a property of all graphs. For `G=C_5`, `det(M)=3`, whereas `C(G)=13` and `H(G)=10`. The termwise shortcut fails; the original inequality does not.

## 7. Strict obstructions and remaining scope

An eta<1 old row need not keep I mass 1-eta under arbitrary reassignment; the explicit qualified eta<2/3 carrier removes all of it. The original weight bound can be conservative because actual target inverse slots are much fewer. Conversely, an actual eta=0 source with no original S/C/P neighbor defeats any universal plan that insists on moving every I row only along those relations. It does not defeat the whole actual relation, and its neighboring B is not established as a final remaining source.

The first open main obligation is an actually short B row after the complete round-8 table and all applicable round-9 transfers. One must prove the mixed residual cuts using other real all-even/two-odd columns, or construct longer recoverable alternating paths through all current rows. Exceeding a z bound, having eta<1, or failing the sufficient W(o)>=1 test is not itself a Hall obstruction. The explicit round-9 carrier is not claimed to be strictly new final B coverage after all previous actual tests.

General Psi<1 pentagons, Theta<1 triangles, other odd lengths, multiple odd negative cycles and nonempty residual paths remain unresolved. Pentagon direct-matching capacity ratio 8/5, T35 ratio 13/4 and unbounded harmonic overload of one even pool remain valid. For complete F and all negative sources, zero/two-odd positives are insufficient for every odd n>=13; every fixed cap of 2r positive odd cycles eventually fails at odd n>=6r+7.

The benchmark F=K4 on 0123, triangle 456, bridge 34, with competitor cycles (123),(46) and residual path [0,5], is still unpassed as a common auxiliary recovery. Neither this empty-path transport nor the module recurrence is claimed to solve that mixed collision.

Module deletion covers arbitrary internal X but still requires external all-or-none adjacency. Ordinary incomparable two-nonneighbor sets and general nonmodules remain open; P5's negative correction and the new nonmodule diagnostic are outside the proved hypothesis. The short branch does not replace the capacity obligation.

## 8. Lean correspondence and compiled scope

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
- Rounds 2, 3, 4, 5, 6, 7, 8 and 9 did not alter or recompile `Narayanan01.lean`; its SHA256 still matches the actually compiled round-1 source: `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`.
- No existing Main/CRIM target or CI workflow was changed or run by this checkpoint.
- Relevant [issue #20](https://github.com/hang4309/open-math-research/issues/20) was read and its configuration findings confirmed: the Lake file defines only Main, and the workflow neither triggers on this branch push nor builds/audits Narayanan01. The retained Narayanan evidence is local compilation, with no new Narayanan CI success claim. This issue remains open.
- None of the round-3/4/5/6/7/8/9 structural Hall proofs, split/capacity proofs, the user pentagon lemma, the merge/recovery/vertex-reduction and nested/twin/module-neighbor proofs, or the obstruction proofs is Lean formalized. No new Lean/Lake compilation or CI run was performed in round 9.

## 9. Next directly executable research step

Read the latest remote HANDOFF and relevant new issues, then continue from the actual research head without repeating nine rounds or expanding graph-order tables.

Retain all admitted O/A/P/B rows, including low-z, cleared fibers, the repaired M65 family and applicable actual T2 transfers. Normalize every new row to one. If prior amplification has increased external weights beyond the raw table, use exact c_Z or combine the affected rows; do not reuse the raw bound silently.

First identify a B source whose actual row remains below one after those operations. For its actual old I ancestors, build the complete residual network of the main draft. Permit chains through other I/all-even columns, modern P/B rows and shared double-odd targets. Prove every closed finite cut |N minus X|+|Y|-|U intersect X|>=|N|, or provide a recoverable full flow. Charge each target and shared source once. The eta=0 construction is a useful test for alternative I exits only after checking whether its adjacent B is actually remaining.

The newly proved eta<1 transfer domain and the round-8 repaired periodic family should not be recycled as open tasks. General low Psi/Theta, other odd lengths, arbitrary odd layers, nonempty paths and K4–bridge–triangle remain explicit gaps; general nonmodule vertex correction is an independent short branch.

The original conjecture is unfinished. Only this research branch's HANDOFF, Narayanan STATUS, three new manuscripts and round-9 evidence change. Main, CRIM, Draft PR #5, issue comments/states, Lean, Lake and workflows remain outside the mutations. This checkpoint is a continuation point for the same problem.
