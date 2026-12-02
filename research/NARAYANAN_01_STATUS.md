# Narayanan 0/1 inequality — round 8 checkpoint

Date: 2026-12-02 (UTC+8). Branch: `narayanan-01-20261201`.
Continuation baseline: `ecd253c4b1e4794585aea963a1bfdeb4c371e837`.

**The original all-n, all-graph target remains unfinished.** Round 8 adds genuinely unbounded low-Xi triangle-plus-even-cycle-plus-transposition families to the existing mixed allocation. It accounts for all pentagon and old inverse slots, then proves a safe redistribution of old rows that repairs an explicit unbounded obstruction to keeping the old table fixed. An independent branch proves the exact nonnegative correction for an entire twin class of nonneighbors. None of these results is a new Lean theorem or a resolution of the original conjecture.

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
| Actual residual table | O union A* union P* union B*, normalizing actual q, Θ, Ψ, Ξ | Retained; new B I/D/J charge all current column loads |
| New five-point kernel | Every F[S] supporting a triangle and disjoint edge | Exact reverse slots; Hamilton supports give K_B>=9/4; non-Hamilton supports give K_BD>=5/4 |
| Pentagon local kernel | Every five-point Hamilton support | K_P=15/8 for K5; K_P>=5/2 for every proper support |
| Low old-I slot density | Four explicit z ranges, every even e>=6 | All qualifying fibers jointly added, not independently reserved |
| Connected zero-J examples | One exterior hub, arbitrary Hamiltonian exterior, every even e>=6 | Actual Xi=0, outside old component extension, covered for every internal support that supplies B |
| Safe old-row redistribution | All actual old I ancestors of selected local pools | Non-I-first rule never increases an I edge or exceeds the old raw joint budget |
| Entirely cleared local pools | Every relevant old ancestor has non-I row eta>=1 | All local P and remaining B jointly covered; missing local Psi<1 P may be added too |
| Periodic high-slot family | e divisible by 6 and e>=6804; z=e/3, Xi=0 | Fixed old table strictly insufficient; safe redistribution repairs the entire unbounded family |
| Entire nonneighbor twin class | Arbitrary k>=2, true or false twins | Exact nonnegative correction, marked recovery, regular cancellation, hereditary deletion |
| Leaf complete-bipartite complement blocks | Arbitrarily large blocks, including bridge stripping | New recurrence application; graph class was already covered |
| Residual low rows | Old ancestors with eta<1 and new actual rows still below one | Main remaining obligation; general low Psi/Theta also remain |
| General negative layers and nonempty paths | Arbitrary F | Unresolved; K4–bridge–triangle benchmark remains unpassed |
| Lean and #20 | Historical round-1 compiled interpretation/boundary statements | Unchanged; no new formalization or CI success claim |

New manuscripts: [joint residual and redistribution theorem](NARAYANAN_01_B_LOW_RESIDUAL_HALL.md), [five-point switching kernel](NARAYANAN_01_B_FIVE_VERTEX_SWITCHING.md), [periodic obstruction and repair](NARAYANAN_01_PERIODIC_ALLOCATION_REPAIR.md), [twin-nonneighbor correction](NARAYANAN_01_TWIN_NONNEIGHBORS.md). Frozen hashes, reviewer scripts, actual stdout and public reproduction commands are in [round-8 evidence](../audit/narayanan01/round8/README.md). Reviews are same-model internal checks, not external certification or Lean. The periodic reviewer discloses incidental exposure to another author's summary after the initial independent analysis; this is not described as fully isolated blind review.

The unchanged O is the fifth-round U5, or the already compatible S0 union U5 under the fourth-round MAIN original hypotheses. In the latter case MAIN is used on S0 and fifth-round weights on U5 minus S0. Actual q>=1 alone does not override the original eligibility definition. The separate Delta=4,k=6 supplement reserving T33 is not automatically included.

Preserved inputs include the [fifth-round joint table](NARAYANAN_01_TWO_ODD_JOINT_HALL.md), [triangle residual theorem](NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md), [pentagon table](NARAYANAN_01_PENTAGON_JOINT_RESIDUAL.md), [four-cycle capacity and excluded identity](NARAYANAN_01_PENTAGON_FOUR_CYCLE_CAPACITY.md), [split theorem](NARAYANAN_01_ODD_SPLIT.md), [layer obstruction](NARAYANAN_01_TWO_ODD_TOTAL_CAPACITY.md), [MAIN](NARAYANAN_01_MIXED_34_HALL.md), [general vertex correction](NARAYANAN_01_NEAR_UNIVERSAL_REDUCTION.md), and [nested two-nonneighbor theorem](NARAYANAN_01_NESTED_TWO_NONNEIGHBORS.md). Their bytes and scopes are unchanged; their verification suites were not rerun. In particular, the earlier e>=8Delta+6 joint A/P theorem and e>=24Delta+20 joint A/P/B theorem remain available.

## 3. Main result: mixed capacity for previously low-Xi B sources

Fix even e>=6 and n=e+5. Auxiliary cycles lie in F=complement(G). Directed cycles are identified under rotation only; reversal is distinct, and a transposition is counted once. Sources have empty residual paths. Set A=Q3+R_(e+2), P=Q5+R_e, B=Q3+R_e+one transposition.

### 3.1 Actual rows, actual slots, and one shared table

Starting with the previous O/A* unit rows and their residual sigma, normalize all admitted P and B rows by their actual entire Psi and Xi, then set

    tau(t)=sigma(t)-sum_(p in P*) w_P(p,t)/Psi(p)
                        -sum_(b in B*) w_J(b,t)/Xi(b).

This is nonnegative. Add to remaining B the following relations, all charged against the same tau:

| Channel | Target cycles besides the singleton root | Reverse bound |
|---|---|---:|
| I: release a triangle vertex and use the old transposition to make C4 | C4+R_e | 8 |
| D: release a triangle vertex and pair its remaining edge | R_e+two transpositions | 4 |
| J: merge the triangle and R_e, keep the old transposition | C_(e+2)+one transposition | 2(e+2) |

D must identify which output transposition restores the triangle and which of its two orientations was used. I likewise charges the original triangle orientation; it preserves the retained long-cycle orientation but does not claim to preserve the dismantled triangle direction. Reverse slots recover complete original objects, including unchanged cycles. Assign tau divided by the actual remaining inverse degree on each legal edge. Rows at least one can be simultaneously added: double counting proves Hall for every mixed subset. A fixed ordering and augmenting-path rule determine a global matching and its inverse; no unlabelled local injection is falsely claimed.

### 3.2 The five-point kernel and unbounded slot-density domains

Fix the retained directed R and let S be the five vertices in the original triangle and transposition. For B=Q+ab, write A=N_F(a) intersect Q and B'=N_F(b) intersect Q. If epsilon_v and eta_v indicate membership, the exact full-family inverse degrees are

    b_D(t_v)=2(1+epsilon_v eta_v),
    b_I(t)=2(1+epsilon_v)(1+eta_v).

A Hamilton pentagon exists in F[S] exactly when |A||B'|-|A intersect B'|>0. The kernel proves K_B>=9/4 in that case; otherwise D alone gives K_BD>=5/4. For pentagons, the local inverse-degree row is K_P=15/8 on K5 and at least 5/2 on every proper Hamilton support. The proof uses an explicit coefficient identity for B and a 2-by-2 grid of matching reconnections for P. Two, three, or four distinct unoriented inverse pentagons require at least seven, nine, or ten union edges, respectively. Root-degree and forced-path constraints finish the bounded local kernel analytically; there is no graph-order extrapolation.

For R=(r_i), define the directed slot count

    z_v=#{i: vr_i and vr_(i+3) are F edges},  z=max_(v in S) z_v.

At e=6 an antipodal pair supplies two different consecutive-two-vertex blocks and is counted twice. The only eligible old I identity into local V/D treats R as the new cycle; the alternative newly-created-C4 identity is B itself, whose actual old row was proved strictly below one in round 7. There are 2z_v formal long-cycle slots, followed by actual old-domain filtering. The respective old raw edge weights give

    sigma_V>=alpha_V=1-3z/(7e-4),
    sigma_D>=alpha_D=1-z/e.

A and B* do not occupy these pools; MAIN and its e=6 boundary are excluded by the original hypotheses. If all local K_P>=kappa and alpha=alpha_D, then Psi>=alpha kappa; after actual normalization tau>=alpha-1/kappa. This yields the following domains in the same mixed allocation:

| F[S] | Sufficient condition |
|---|---|
| K5 | z<=e(7e-4)/[15(13e-4)] |
| K5 minus one edge | z<=e(7e-4)/(23e-8) |
| Proper Hamilton support | z<=7e/45 |
| No Hamilton pentagon | z<=e/5 |

For K5, retain the two column costs separately: zeta=(5/4)alpha_V+(5/8)alpha_D and the new B row is at least (6/5)(zeta-1); zeta>=11/6 suffices. For K5 minus an edge, P and B both have channel coefficients (3/2,1), so zeta=(3/2)alpha_V+alpha_D and the B row is at least zeta-1. These are lower bounds only; normalization always uses each actual whole Psi.

The actual output identifies the unique retained directed e-cycle and its five-point complement. Thus different (S,R) fibers have disjoint local V/D columns; all qualifying fibers may be included at once. In particular, **z=0 covers every internal five-point missing-edge pattern supporting B**. Connect any connected such support to an arbitrary Hamiltonian exterior through just one exterior hub. F is connected, the triangle is not an isolated component, and every B J output would require two distinct exterior cross-endpoints, so Xi=0. This gives examples for every even e>=6 outside the previous component and high-degree-density guarantees.

### 3.3 Non-I-first redistribution and complete local clearing

Let Z be the union of all actually eligible old sources having positive I weight into selected local V/D fibers. Each is Q_(e-1)+C4+one transposition or Q_(e-1)+three transpositions. Process a shared source once. Write its raw I row as i>0 and its raw non-I row as eta=S+C+P_old, so q=i+eta>=1. Use the following multipliers on its original raw weights:

| Condition | I multiplier | Non-I multiplier |
|---|---:|---:|
| eta>=1 | 0 | 1/eta |
| eta<1 | (1-eta)/i | 1 |

Each new row is exactly one and each edge is at most its raw fifth-round weight. Also (1-eta)/i<=1/q, since eta(q-1)>=0: every current normalized I edge weakly decreases. All increased non-I columns have two odd cycles and at least one retained transposition. The later A/P two-odd targets have no transpositions, while B J is all-even. Consequently the original joint S/C/P budget still pays for every increased old load, without colliding with later sources.

If every actual old I ancestor of a selected fiber has eta>=1, its local old load is entirely cleared. Reassign each local P to its D/V inverse-degree weights divided by its actual K_P, deleting its former C/M weights. Already admitted P remains covered; previously missing local Psi<1 P can be added as well. The remaining B row is at least 21/20 on K5, 27/20 on a proper Hamilton support, and 5/4 on a non-Hamilton support; K5 minus one edge improves to 3/2.

This is compatible with the low-z domains. Different fibers have disjoint local columns, selected P only removes loads elsewhere, and shared old sources are redistributed once against the same raw budget. For eta<1, the rule leaves I row exactly 1-eta. That is minimal only within this raw-non-I-bounded rule, not a global lower bound on all possible redistributions.

### 3.4 A strict frozen-table obstruction and its unbounded repair

Take e divisible by 6, e>=6804, S inducing K5, and exterior H on Z/e with cyclic distances 1 and 3 through 65 as edges, omitting distance 2. Every S vertex is adjacent exactly to exterior indices 0 modulo 3. F is connected and z=e/3. B J and P M are zero because their exterior endpoints are at distance one or two; P C is zero because distance-two chords are missing.

For fixed natural directed R there are 30 V columns, 15 D columns, 24 P sources and 20 B sources. Each local old I column has 2e/3 long-cycle inverse ancestors. Their odd cycle is a translate or reverse of Q=(v,3,4,...,e-1,0). Guaranteed direction-preserving splits with short odd length 5,7,...,63 prove

    S(Q)>2(1-68/e) sum_(j=0)^29 1/(11+4j)>2013/2000>1.

Hence eligibility follows from the original Gamma>=S criterion. Every actual S output has a unique odd segment of length at most 65; counting pure-exterior and v-containing short segments gives S(Q)<251/99. For the D ancestor, all other channels satisfy I<=274/e<1/20, P_old=8/(7e-1)<1/100, C=0, hence actual q<3.

Every D column therefore has old normalized load greater than 1/9. Meanwhile all 24 P have Psi>=35/24>1 and no C/M output; their unit rows remain entirely in these 45 columns. Freezing the old and P allocations leaves strictly less than

    45-24-5/3=58/3<20

for the 20 B sources. No nonuniform adjustment of B's I/D/J alone can fix that frozen allocation. This is **not** a Hall counterexample when old rows may move.

Every relevant old ancestor has S>1, so move its whole row to raw S divided by its actual S row. These edges remain below the raw common budget and retain transpositions, clearing all local old I. Assign P D/V edges weights 1/15 and 2/15; assign B I/D edges 7/120 and 7/60. Every P row is one, every B row is 21/20, and every local column has P load 8/15 plus B load 7/15. The entire unbounded family is thereby repaired. It must not be retained as an unresolved counterexample to the final allocation.

### 3.5 Existing isolated-component extension remains intact

If F has an entire isolated chordless odd component, a full B cover either cannot exist (component length at least five), or its triangle must be that three-cycle and is already covered by the old component extension. After removing those sources the remaining B domain is empty, so no new row redistribution is performed in that case. The old operation and its unbounded retained odd layers remain available with unchanged scope.

## 4. Independent short branch: an entire twin class of nonneighbors

Let X be all nonneighbors of v, with k=|X|>=2. Put B=G-v, Y=V(B), W=Y minus X. Assume every X vertex has the same neighborhood on W and B[X] is complete or empty. Let c_X(S) count directed Hamilton paths on B[S] with both endpoints in W, allowing X internally, and set c_X(empty)=1. Let p_X(T) count all directed Hamilton paths on B[X union T] whose endpoints lie in X. All of X is included, and reversal is already counted.

The exact identity is

    D(G)=sum_(S subset Y) c_X(S)D(B[Y minus S])
         +sum_(T subset W) H(B[W minus T])p_X(T).

The correction is a nonnegative integer count, with no extra factor two. It does not assume that smaller graphs already satisfy the conjecture.

Continue from the old keep/swap exceptional sets. A bad pair ((x,P0),(Q0,y)) maps bijectively to the unused singleton output ((rev(P0),y,rev(Q0)),[x]), with internal y marked. P0,Q0 are nonempty and may contain other X vertices. Twin replacement is used only at three distinct vertices, handling true and false twins without self-loops. If L counts unused outputs with singleton second segment, each has k-1 internal X marks, so the bad-input count is (k-1)L.

For a singleton output, list its internal X vertices in order y1,...,y_(k-1). Fix d=j-i and move the complete segment after y_i through y_j inclusive to follow x. The remaining first segment contains b=k-1-d X vertices. There are exactly b forward intervals and exactly b inverse anchors: insert the second-segment tail after any remaining X vertex. Different anchors give different orders; both directions recover all vertices and orientations. For each 1<=d<=k-2 this is a b-regular actual relation, hence the number of such outputs is L. Thus nonsingleton mixed outputs total (k-2)L. Including singleton outputs would instead give (k-1)L; the distinction is explicit.

A fixed perfect matching in each regular relation removes the mark. The number of X vertices in the second segment identifies the matching layer and restores the original mark rank, followed by the marked inverse. The only unused outputs left have their first segment avoiding X; their count is precisely the displayed correction.

Empty or singleton W makes all bad inputs, L and mixed outputs empty, leaving p_X(empty) or p_X(empty)+p_X({w}) with H(empty)=H(singleton)=1 intact. For k=2 this agrees with the equal-neighborhood, zero-convolution specialization of round 7, without weakening that round's more general comparable-neighborhood theorem.

Writing P(G) for validity on every induced subgraph gives P(G) iff P(G-v). The twin condition survives restriction; zero or one retained nonneighbor invokes the old rules. An induced-minimal counterexample therefore has complement minimum degree at least two and, in addition to the previous degree-two incomparability restriction, **no vertex v whose entire complement neighborhood forms a twin class in F-v**. No unique deletion core is claimed.

In a leaf complete-bipartite complement block, delete nonattachment vertices on the attachment's side; their full opposite neighborhoods are twins. The remaining star is removed by the degree-one rule; bridge blocks are handled directly. This works for unbounded blocks and for leaf blocks attached to an arbitrary core. **These graph classes were already covered by the first-round bipartite-complement result and second-round stronger block theorem.** The new content is the exact recurrence, reversible exceptional cancellation and minimal-counterexample constraint, not a new solved graph class.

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

The four low-z thresholds tend respectively to proportions 7/195, 7/23, 7/45 and 1/5. Exceeding one only defeats that uniform lower bound; it does not prove the actual row below one or a Hall obstruction. In particular, internal missing edges alone are no longer a gap in the z=0 domain.

Keeping old unit rows permanently fixed and changing only remaining B I/D/J weights genuinely fails on the periodic family above. The same family is solved after the proved redistribution, so this is a failed strategy with a repair, not an unresolved counterexample. The first remaining main obligation is a B source whose actual post-priority row is still below one, outside the admitted fibers, with some actual old I ancestors having eta<1 and leaving I weight 1-eta. A common transfer of those residual loads or a longer recoverable alternating chain is not proved.

General Psi<1 pentagons, Theta<1 triangles, other odd lengths such as Q7+R_e, multiple negative odd cycles and nonempty residual paths remain unresolved. Locally adding all P after complete clearing does not solve the general low-Psi domain. The five-cycle direct-matching pool ratio 8/5, T35 ratio 13/4, and unbounded harmonic overload across original odd lengths into one even pool remain valid. For complete F and all negative sources, zero/two-odd positives are insufficient for every odd n>=13; every fixed cap of 2r positive odd cycles eventually fails at odd n>=6r+7.

The old benchmark is F=K4 on 0123, triangle 456, bridge 34, with competitor cycles (123),(46) and residual path [0,5]. Its nonempty-path mixed collision is still unpassed. Neither the empty-path allocation nor the twin vertex recurrence is reported as a common recovery for that auxiliary collision.

The independent branch still lacks a general correction bound for ordinary incomparable two-nonneighbor sets or larger non-twin sets. P5's negative correction does not satisfy the twin or comparable hypotheses. This branch does not replace the shared-capacity obligation.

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
- Rounds 2, 3, 4, 5, 6, 7 and 8 did not alter or recompile `Narayanan01.lean`; its SHA256 still matches the actually compiled round-1 source: `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`.
- No existing Main/CRIM target or CI workflow was changed or run by this checkpoint.
- Relevant [issue #20](https://github.com/hang4309/open-math-research/issues/20) was read and its configuration findings confirmed: the Lake file defines only Main, and the workflow neither triggers on this branch push nor builds/audits Narayanan01. The retained Narayanan evidence is local compilation, with no new Narayanan CI success claim. This issue remains open.
- None of the round-3/4/5/6/7/8 structural Hall proofs, split/capacity proofs, the user pentagon lemma, the merge/recovery/vertex-reduction and nested/twin-neighbor proofs, or the obstruction proofs is Lean formalized. No new Lean/Lake compilation or CI run was performed in round 8.

## 9. Next directly executable research step

Read the latest remote HANDOFF and relevant new issues, then continue from the actual research head without repeating eight rounds or expanding graph-order tables.

Retain O union A* union P* union B* and all round-8 admitted fibers; normalize any newly admitted rows by their actual whole rows. For a remaining B_e source, apply the non-I-first rule to actual old I ancestors and recompute the complete column residual. Fibers whose every old ancestor has eta>=1 are already solved by local P redistribution, even beyond the low-z thresholds, and should not be recycled as gaps.

The first unclosed obligation is the residual I mass 1-eta from eta<1 old ancestors when the remaining B row is still below one. Transfer this mass jointly to other actual all-even targets or prove a longer recoverable alternating relation while preserving all existing unit rows and column budgets. Original cycle identities, orientations, all P/B reverse slots and shared ancestors must be charged once. Exceeding a z threshold is not itself an actual obstruction.

Keep general low-Psi pentagons, unrestricted odd layers, nonempty residual paths and K4–bridge–triangle as explicit unresolved scope. The ordinary incomparable-neighbor correction remains a separate short branch.

The original conjecture is unfinished. Only this research branch's HANDOFF, Narayanan STATUS, four new manuscripts and round-8 evidence change. Main, CRIM, Draft PR #5, issue states/comments, Lean source, Lake and workflows remain outside the mutations. This checkpoint is a continuation point for the same research.
