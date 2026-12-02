# Narayanan 0/1 inequality — round 6 checkpoint

Date: 2026-12-02 (UTC+8). Branch: `narayanan-01-20261201`.
Continuation baseline: `be77b0319971dd60082dd3390b81e31191ef9334`.

**The original all-n, all-graph target remains unfinished.** Round 6 adds an unbounded triangle-plus-long-even-cycle source family to the actual existing Hall allocation, using the residual capacity left after normalizing the old rows. It proves reversible merge slots, strict all-length/matching obstructions, compatibility of a known isolated-odd-component operation with the current allocation, and an independent exact reduction at vertices of complement degree zero or one. None changes the original symmetric 0/1 target. No new Lean or CI was run.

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
| Original target | Every n>=1, every simple undirected G | **Unfinished** |
| Actual residual-column certificate | Old O together with every new triangle/e-cycle source having exact new row Θ>=1 | One joint Hall certificate; actual old loads, both triangle directions and every legal inverse slot are charged once |
| New full unbounded family | e even, e>=max(6,5Δ+2), Δ(G)<=Δ | All triangle+e-cycle sources, no transpositions, empty path, jointly admitted with O |
| Complete F | Every even e>=6 | Entire requested triangle+long-even family admitted, preserving O |
| No C_(e−1) in F | Every even e>=6, no degree assumption | Direct triangle release has residual row 3/2; O retained |
| All four bare T_(3,e−1) competing families | e−1>=17(2 ceil(Δ/2)+3); complete F: even e>=24 | All four complete source families jointly included; at smaller sizes only already-qualified old competitors are retained |
| Merge recovery | Fixed odd a>=3, even b>=4, c=a+b−1 | At most 2c inverse slots for one concrete target c-cycle; all a together cost c(c−4) |
| All odd lengths into a single even spectrum | Complete F, every even c>=10 | Strict total-capacity obstruction, with unbounded harmonic ratio |
| Long odd cycle replaced by matching | Length 2j+1, target t transpositions | Inverse burden 2^j t!/(t−j)!; simple root encoding fails from j=t=2 |
| Isolated chordless odd component | All full empty-path negative covers; other components arbitrary | Known direction-root operation is compatible with old/new allocation after removing already-covered sources; permits arbitrarily many positive odd cycles |
| Complement degree zero/one | Exact defect identities, all sizes | Proven; induced-minimal counterexample must have complement minimum degree at least 2 |
| Complement 2-core reduction | Hereditary validity on every induced subgraph | Equivalent before/after peeling complement degree 0/1 vertices |
| Next one-odd frontier | Q5 plus R_e, e>=6, no transpositions | Still unbounded and outside this round's triangle domain; old row e/(11e−6)<1 |
| Arbitrary negative layers and nonempty paths | General F | Still unresolved; old K4–bridge–triangle benchmark remains unpassed |
| Lean and #20 | Historical round-1 compiled interpretation/boundary statements only | Unchanged source; no new formalization or CI success claim |

New manuscripts: [actual residual capacity](NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md), [merge/matching/pressure compatibility](NARAYANAN_01_MERGE_AND_MATCHING.md), [near-universal reduction](NARAYANAN_01_NEAR_UNIVERSAL_REDUCTION.md). Frozen bytes, fresh-context reviews, portable diagnostics and actual logs are indexed in [round-6 evidence](../audit/narayanan01/round6/README.md). These are same-model internal checks, not external peer review or Lean proof.

The unchanged old input O may be the fifth-round U5, defined by K+S+C+P>=1 in [the common two-odd certificate](NARAYANAN_01_TWO_ODD_JOINT_HALL.md). In the original fourth-round MAIN range Δ>=5,k>=Δ+2 it may instead be S0 union U5, with MAIN on S0 and fifth-round weights on U5 minus S0. The old exact target-spectrum exclusion is retained. The separate Δ=4,k=6 supplement that reserved T33 is not silently included.

The old [odd-split theorem](NARAYANAN_01_ODD_SPLIT.md), [complete-F total-capacity theorem and layer obstruction](NARAYANAN_01_TWO_ODD_TOTAL_CAPACITY.md), [even-spectrum criterion](NARAYANAN_01_EVEN_SKELETON_HALL.md), [pentagon A/B](NARAYANAN_01_PENTAGON_AB.md), and [MAIN mixed 3+4 theorem](NARAYANAN_01_MIXED_34_HALL.md) remain unchanged. Their proofs and diagnostic suites were not rerun.

## 3. Main new result: one shared allocation for triangle plus a long even cycle

All auxiliary cycles lie in F, the complement of G. A directed cycle is identified only under rotation; reversal is distinct for length at least three, and a transposition is counted once. The new family A_e has n=e+3 vertices, e even and at least six, an empty residual path, one directed triangle Q and one directed e-cycle R, with no transpositions. Its old row is h(R)/(7e−1)<1, so the new sources are disjoint from U5 and S0.

### 3.1 Normalize actual old rows; do not reserve a second copy of a column

For each old source, set q_s=Σ_t w0(s,t)>=1 and replace each old edge by w0(s,t)/q_s. Old rows are exactly one, and no old edge increases. Define the actual column residual

\[
\rho(t)=1-\sum_{s\in O}\frac{w_0(s,t)}{q_s}\ge0.
\]

Only legal old sources that actually belong to O appear in the sum. The entire old row, not one channel's rough lower bound, defines q_s.

| New channel | Actual singleton-root target | Exact new inverse degree |
|---|---|---|
| D: remove a triangle vertex; replace the opposite edge by a transposition | One e-cycle and one transposition | 2 whenever there is an inverse |
| C: contract a vertex of R while keeping Q | A triangle and an (e−1)-cycle | a(t), the number of legal insertion edges in the long odd cycle |
| M: remove a vertex of Q or R and concatenate the two remaining directed paths | One (e+2)-cycle | b(t), the number of legal consecutive two-/three-vertex inverse blocks |

The target spectra are pairwise disjoint. Give each actual new edge weight ρ/2, ρ/a(t), or ρ/b(t), respectively. Here a(t)<=e−1 and b(t)<=2(e+2). Every target's total new load is at most its actual residual; no target carries an extra source-type label.

At T_(3,e−1), the old split of Q_(e+3), contraction of a four-cycle while retaining Q_(e−1), and two-transposition conversion while retaining Q_(e−1) all remain in the old load whenever eligible. Their distinct legal inverse slots and directions are not omitted. The new exact row is

\[
\Theta(s)=\tfrac12\sum_{v\in Q}\rho(D_v)
+\sum_{C_v\text{ legal}}\frac{\rho(C_v)}{a(C_v)}
+\sum_{M\text{ output }t}\frac{\rho(t)}{b(t)}.
\]

For **every graph**, O together with all A_e sources satisfying Θ>=1 obeys Hall by summing this one weighted relation over any mixed source subset. A deterministic augmenting-path matching table gives a global injection and inverse. Slot-by-slot recovery is not presented as a slot-free local decoder.

### 3.2 A full unbounded domain with Θ>1

Assume Δ(G)<=Δ and e>=max(6,5Δ+2). At a D target, the only old I preimages have an (e−1)-cycle and two transpositions; their old actual rows satisfy q_s>=4(e−1−2Δ)/e. At an M target the old I preimages have an (e+1)-cycle and one transposition; their rows satisfy q_s>=2(e+1−2Δ)/(e+2). Other old channels and the permitted MAIN target pools do not meet these two actual spectra.

The new D source degree is exactly three. M preserves both original path directions and has degree at least 6e−4e_G(Q,R)>=6(e−2Δ). Complete inverse reconstruction gives at most 2(e+2) M slots for this fixed original triangle length. Therefore

\[
W_D\ge\frac{3(3e-4-8\Delta)}{8(e-1-2\Delta)},\qquad
W_M\ge\frac{3(e-2\Delta)(e-4\Delta)}{2(e+2)(e+1-2\Delta)}.
\]

With e=5Δ+2+x, x>=0, their sum minus one has positive denominator and numerator

\[
13x^3+(89\Delta+65)x^2+(171\Delta^2+278\Delta+94)x
+63\Delta^3+213\Delta^2+150\Delta+24>0.
\]

Hence **O union the entire A_e has joint Hall**. C remains in the same certificate and can only add row weight. For G empty this covers every r>=3, with e=2r. No finite-order table supports the universal assertion.

If F has no (e−1)-cycle, the D target has no old I inverse at all, so ρ_D=1 and its new row equals 3/2 without a degree bound. The disjoint union of C3 and any e-vertex bipartite graph with a Hamilton cycle is an explicit unbounded example, including a chordless even component.

Under e−1>=17(2 ceil(Δ/2)+3), the unchanged fifth-round split theorem also puts every one-cycle Q_(e+3), Q_(e−1)+C4, and Q_(e−1)+two-transposition source in U5. Thus all four complete competing families are covered together. In complete F the stronger old complete-support bound gives every even e>=24. At smaller e, the theorem preserves all qualified old sources but does not invent coverage for old ineligible competitors.

## 4. Independent structural reduction to the complement 2-core

Write D=C−H, with C(empty)=H(empty)=1 and D(empty)=0. Suppose v has exactly one nonneighbor x in G, B=G−v, W=V(B). Let c(S) count directed Hamilton paths of B[S] with both endpoints different from x, and c(empty)=1. Vertex x may occur internally; c({x})=0.

The exact recurrence is

\[
\boxed{D(G)=\sum_{S\subseteq W}c(S)D(B[W\setminus S])+H(B[W\setminus\{x\}]).}
\]

The permanent identity cuts the permutation cycle through v, including its singleton fixed point and a two-cycle exactly once. For Hamilton paths, split the order as (P,v,Q). Swap P,Q precisely when P starts at x. In the target pair, undo the swap precisely when the second path starts at x and has length at least two. The only omitted target pairs have second path [x], giving H(B−x). Empty paths, singleton paths and directions have explicit inverses in the manuscript.

For universal v the recurrence is instead

\[
\boxed{D(G)=\sum_{S\subseteq W}H(B[S])D(B[W\setminus S]).}
\]

Every induced-minimal counterexample must consequently have complement minimum degree at least two. More precisely, if P(G) means validity for every induced subgraph, and K is the vertex set of the complement 2-core, then P(G) iff P(G[K]). This is a hereditary reduction, not an inference from a single inequality D(B)>=0.

The analogous general nonneighbor-set identity has a signed exceptional correction |E_X|−|A_X|. It can be negative already for two nonneighbors: on G=P5=x−a−v−b−y, it equals −2; C=8, H=2, D=6 and the convolution sum is 8. Thus positivity of that correction is not a route through complement degree two. The original inequality is not refuted.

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

## 7. Strict obstructions, pressure coverage and remaining scope

### 7.1 Both source identity and total capacity constrain the next merge

For an original odd a-cycle and even b-cycle, c=a+b−1, the two direction-preserving merge operations have at least max(0,2ab−4e_G(Q,R)) outputs. Fixed a,b and a concrete target c-cycle allow at most 2c inverse slots, each with unique recovery. Over all a=3,5,...,c−3 the slots sum to c(c−4); identities of different concrete target cycles must also be counted.

In complete F on c+1 vertices, the ratio of the entire one-odd/one-long-even source union to singleton-plus-one-c-cycle targets is

\[
\frac{c}{c+1}\sum_{j=3}^{c-2}\frac1j.
\]

It equals 31/28 at c=10, strictly increases through even c, and is unbounded. Every even c>=10 therefore rules out putting all original odd lengths into this single even target spectrum.

Likewise, releasing a (2j+1)-cycle vertex and matching consecutive pairs loses the matching blocks' order and orientations. With t output transpositions the inverse-slot bound is 2^j t!/(t−j)!, exact in complete F. The corresponding source/target ratio is 2^j t!/[(2j+1)(t−j)!], already 8/5 at j=t=2. A root cannot silently encode this information.

The previously proved T35 source ratios 5/3+5/6+3/4=13/4 still prohibit a T35-only allocation. This round uses separate actual target spectra, with all old loads deducted, and does not reverse that obstruction.

### 7.2 Chordless odd-component pressure is compatible, with unbounded positive layers

Suppose F has a connected component Q0 exactly equal to a chordless odd cycle. Every full empty-path cover uses the entire Q0 in one of its two directions. The previously established operation uses two fixed roots to encode those directions and pairs consecutive vertices of the remaining path. The new work proves compatibility with the actual current allocation.

All old U5 outputs have roots outside Q0. If |Q0|>=5, the new triangle-plus-one-even family is empty on this graph. If |Q0|=3, those new sources have Q0 as their triangle and exactly one exterior even cycle; their D images have this same exterior data and row 3/2. Remove already-covered sources before applying the component injection. Remaining images have different exterior cycle data, so cannot collide with the new D images; C roots are outside Q0 and M has no cross-component edge. MAIN's original density hypotheses cannot hold here.

Thus all remaining full empty-path negative sources on this structural domain may be added to the old/new certificate. The exterior may retain 0,2,4,6,... odd cycles, so actual positives are not cut off at a fixed layer. This handles the F=C_L zero-two-odd-target pressure without claiming an arbitrary-F cancellation rule. The direction-root mechanism is credited to the previous work, not reported as a newly proved whole-graph class.

For general complete F, the old all-negative fixed-layer obstruction remains: zero/two-odd positives are insufficient at every odd n>=13; any fixed cap of 2r odd cycles fails at every odd n>=6r+7. The separate old total-capacity result for **one** odd source and T0 union T2 at all odd n>=7 remains valid. Neither count is substituted for arbitrary-F local Hall.

### 7.3 First remaining obligations

An explicit next unbounded family is Q5 plus one even R_e, e>=6, no transpositions. Even in complete F its old row is e/(11e−6)<1 and it is not in this round's triangle family. Its direct matching-replacement target pool alone has source/target ratio 8/5. Its merge outputs are shared with already admitted triangle sources at the same total order, so those columns are not fresh capacity.

Arbitrary triangle sources with Θ<1, multiple-odd negative sources, nonempty residual paths, and the separate low-degree MAIN boundaries remain open. The complement 2-core reduction does not solve these capacity problems.

The old bridge benchmark remains F=K4 on 0123, triangle 456 and bridge 34. The nine historical A_D sources have six directed-four-cycle or three double-transposition decompositions on 0123; the competitor B has cycles (123),(46) and residual path [0,5]. Its triangle is not an isolated component, and B has a nonempty residual path. **This benchmark is still unpassed.** Neither the new triangle/long-even domain, the isolated-component map nor the vertex reduction is claimed to resolve its mixed collision.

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
- Rounds 2, 3, 4, 5 and 6 did not alter or recompile `Narayanan01.lean`; its SHA256 still matches the actually compiled round-1 source: `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`.
- No existing Main/CRIM target or CI workflow was changed or run by this checkpoint.
- Relevant [issue #20](https://github.com/hang4309/open-math-research/issues/20) was read and its configuration findings confirmed: the Lake file defines only Main, and the workflow neither triggers on this branch push nor builds/audits Narayanan01. The retained Narayanan evidence is local compilation, with no new Narayanan CI success claim. This issue remains open.
- None of the round-3/4/5/6 structural Hall proofs, split/capacity proofs, the user pentagon lemma, the merge/recovery/vertex-reduction proofs, or the obstruction proofs is Lean formalized. No new Lean/Lake compilation or CI run was performed in round 6.

## 9. Next directly executable research step

Read the remote latest HANDOFF and any new relevant issue, then continue from the actual branch head. Do not rerun six rounds or enlarge finite graph-order tables; #20's CI configuration issue is not a substitute for mathematical progress.

At fixed n=e+5, start from the uncovered Q5+R_e family, preserving O union A_(e+2). Normalize the admitted triangle sources' actual new rows to one as well, and compute the next actual residual column capacities. Direct pentagon replacement has inverse degree eight, not two. Pentagon merge produces a single (e+4)-cycle, exactly the spectrum already used by the triangle+(e+2)-cycle M channel. Charge old I, both original odd lengths, and the actual row surpluses together. Prove a mixed-subset Hall bound or an alternating-path rule with recovery; do not allocate 2c afresh to each odd length.

Keep the general Θ<1 triangle obligation, nonempty residual paths and the bridge benchmark explicit. Any all-negative general theorem must permit unbounded positive odd-cycle layers. The isolated-component result is a resolved structural pressure domain, not permission to assume an identifiable original cycle elsewhere.

The independent reduction restricts induced-minimal counterexamples to complement minimum degree at least two. Its two-nonneighbor signed correction can be negative; no positive recurrence at that threshold is presently proved. This branch is supplementary and does not replace the main capacity obligation.

The original objective remains unfinished. Only this research branch's HANDOFF, Narayanan STATUS, three new manuscripts and round-6 evidence are changed. Main, CRIM, Draft PR #5, issue states/comments, Lean source, Lake and workflows remain outside this round's mutations. This checkpoint is a handoff for continuing the same research, not a solution announcement.
