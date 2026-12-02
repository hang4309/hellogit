# Narayanan 0/1 inequality — round 7 checkpoint

Date: 2026-12-02 (UTC+8). Branch: `narayanan-01-20261201`.
Continuation baseline: `5f9b536e552348c1f17a76c5ef75c8cc7a8edfaa`.

**The original all-n, all-graph target remains unfinished.** Round 7 adds the pentagon-plus-long-even-cycle family to the old actual allocation and the admitted triangle family through one shared residual-column certificate. A second unbounded range also admits the same-order triangle-plus-even-cycle-plus-one-transposition competitor. The independent short branch proves an exact nonnegative correction and a recoverable residual injection when the two nonneighbors have comparable external neighborhoods. These are partial structural results, with no new Lean or CI execution.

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
| One actual residual allocation | O union A* union P* union B*, with the actual new rows Θ, Ψ, Ξ qualifying each family | One Hall certificate for every mixed source subset; no repeated column reservations |
| Pentagon plus even cycle | e even, e>=8Δ+6, Δ(G)<=Δ | Entire P_e jointly covered with O and the entire same-order triangle A_(e+2) |
| Additional same-order competitor | e>=24Δ+20 | Entire B_e=Q3+R_e+one transposition covered in the same table too |
| Complete F | Every even e>=6 | Entire requested pentagon/long-even family covered; no finite-order extrapolation |
| Four-cycle target | Singleton root+C4+C_e, e>=6 | All old I identities counted; actual V inverse degree<=4; residual>=4(e−1)/(7e−4) |
| Chord-rich pentagons | h(Q)=5 and e>=max(6,3Δ+3), or h(Q)>=4 and e>=max(6,5Δ+5) | Added to the same table; first range preserves admitted A* but does not alone guarantee all A |
| Isolated chordless odd component | Full empty-path covers, arbitrary exterior cycles | Previous component operation remains compatible after removal of newly covered sources; arbitrary even positive odd-cycle counts retained |
| Two nonneighbors, comparable neighborhoods on W | Every order, either inclusion direction, arbitrary xy edge | Exact correction, explicit residual injection and hereditary deletion proved |
| Bridge/C4 complement blocks | Arbitrarily many blocks, every induced subgraph | New deletion proof; graph class already covered by stronger old results |
| Remaining low rows | General Ψ<1 pentagons and Ξ<1 competitors outside the component extension | Still unresolved |
| Arbitrary negative layers and nonempty paths | General F | Still unresolved; K4–bridge–triangle benchmark remains unpassed |
| Lean and #20 | Historical round-1 compiled interpretation/boundary statements | Unchanged; no new formalization or CI success claim |

New manuscripts: [joint pentagon and competitor capacity](NARAYANAN_01_PENTAGON_JOINT_RESIDUAL.md), [four-cycle capacity and inverse identities](NARAYANAN_01_PENTAGON_FOUR_CYCLE_CAPACITY.md), [nested two-nonneighbor correction and recovery](NARAYANAN_01_NESTED_TWO_NONNEIGHBORS.md). Frozen hashes, fresh-context reviews, actual execution logs and public reproduction commands are in [round-7 evidence](../audit/narayanan01/round7/README.md). These are same-model internal reviews, not external certification or Lean proofs.

The unchanged input O is the fifth-round U5, or the already compatible S0 union U5 under the fourth-round MAIN original hypotheses. In the latter case MAIN is used on S0, and fifth-round weights on U5 minus S0. The separate Δ=4,k=6 supplement reserving T33 is not automatically included. The previous [two-odd certificate](NARAYANAN_01_TWO_ODD_JOINT_HALL.md), [triangle residual theorem](NARAYANAN_01_TRIANGLE_EVEN_RESIDUAL.md), [merge/matching proof](NARAYANAN_01_MERGE_AND_MATCHING.md), [split theorem](NARAYANAN_01_ODD_SPLIT.md), [layer obstruction](NARAYANAN_01_TWO_ODD_TOTAL_CAPACITY.md), [MAIN](NARAYANAN_01_MIXED_34_HALL.md) and [general vertex correction](NARAYANAN_01_NEAR_UNIVERSAL_REDUCTION.md) retain their bytes and original scopes. Their verification suites were not rerun.

## 3. Main result: one real allocation for pentagons and competing source types

Fix even e>=6 and n=e+5. All auxiliary cycles use F=complement(G); directed cycles are identified under rotation only, reversal is distinct, and a transposition is counted once. The sources have empty residual paths. Let A_(e+2)=Q3+R_(e+2), P_e=Q5+R_e, and B_e=Q3+R_e+one transposition.

First normalize each actual old row q_s to one, and write ρ(t)=1−Σ_O w0(s,t)/q_s. The sixth-round triangle table w_A uses this actual residual. Admit A*={Θ>=1}, where Θ is its entire actual row, normalize those rows too, and only then define

    σ(t)=1−Σ_O w0(s,t)/q_s−Σ_(a∈A*) w_A(a,t)/Θ(a).

Both denominators are actual whole rows, not coarse lower bounds. Only legal and actually eligible old sources contribute. All target objects are concrete objects without source-type labels.

| New channel | Root plus these remaining cycles | Actual inverse bound |
|---|---|---:|
| P D: release Q vertex, pair the remaining path | R_e and two transpositions | 8 |
| P V: contract Q with an actual F chord | C4 and R_e | 4 |
| P M: preserve directions while merging Q and R | One C_(e+4) | 2(e+4) |
| P C: contract R, retain Q | Q5 and C_(e−1) | e−1 for e>=8; 10 at e=6 |
| B J: merge Q3 and R_e, retain original transposition | C_(e+2) and one transposition | 2(e+2) |

These five spectra are pairwise disjoint. On each actual new edge use σ(t) divided by the actual legal reverse degree for that channel. Let Ψ and Ξ be the P and B rows, and retain P*={Ψ>=1}, B*={Ξ>=1}. Every old or admitted triangle row is exactly one, every retained new row is at least one, and each column is at most one. Double counting proves Hall for **every mixed subset of O union A* union P* union B***. A fixed-order augmenting-path matching table gives a global injection and inverse; slot reconstruction is not misrepresented as a label-free local decoder.

### 3.1 The pentagon theorem for an unbounded domain

Assume Δ(G)<=Δ and e>=8Δ+6. With a=e+2, the old triangle lower bounds give D>=1 and M>=3/4, hence every actual Θ>=7/4. At a single C_(e+4) target, old I comes from Q_(e+3)+one transposition. After its actual normalization and the triangle M normalization,

    σ_M >= 3(e+2−4Δ)/[14(e+3−2Δ)].

Pentagon merge has at least 10(e−2Δ) outputs and at most 2(e+4) inverse slots, so

    W_M >= 15(e−2Δ)(e+2−4Δ)/[14(e+4)(e+3−2Δ)].

At a pentagon D target, old I comes from Q_(e−1)+three transpositions; no admitted triangle channel enters. Its whole row is at least 6(e−1−2Δ)/e, giving

    W_D >= (5/8)[1−e/(6(e−1−2Δ))].

Multiply W_D+W_M−1 by the positive denominator 336(e+4)(e+3−2Δ)(e−1−2Δ), and substitute e=8Δ+6+x. The numerator becomes

    199x³+(2470Δ+2941)x²+(8008Δ²+21464Δ+12030)x
      +2112Δ³+21648Δ²+29160Δ+10800 > 0.

Thus O union the entire A_(e+2) union the entire P_e has joint Hall for all such parameters. No pentagon chord is assumed. In complete F, Δ=0 covers every even e>=6. V and C remain in the same table and can only increase rows.

### 3.2 New V capacity and the competing B family

At root+C4+C_e, the old I identities are Q3+R_e+one transposition and Q_(e−1)+C4+one transposition. For the first identity, the actual old whole row in every graph is at most

    6(e−1)/(7e−4)+e/(7e−1)
      =1−(17e−2)/[(7e−4)(7e−1)] < 1.

It therefore cannot belong to O, even under the actual-degree eligibility strengthening. This does not cancel that source. The other identity is retained whenever qualified; its normalized column load is at most 3e/(7e−4). No triangle channel enters V. Therefore σ_V>=4(e−1)/(7e−4) and W_V>=h(Q)(e−1)/(7e−4). Together with D, positive-coefficient quadratic identities prove the two chord-rich domains in the ledger. The h5 domain alone guarantees only admitted A*, not every triangle source.

The excluded first identity is precisely B_e. To admit a full unbounded B domain without spending P's V/D capacity again, use J: root+C_(e+2)+one transposition. It is already occupied by old I from Q_(e+1)+two transpositions and by triangle D. Under Θ>=2, these normalizations leave at least half the old residual and give

    Ξ >= 3(e−2Δ)(3e+2−8Δ)/[8(e+2)(e+1−2Δ)].

For e>=24Δ+20, the triangle D and M lower bounds are each at least one. The displayed B row minus one has numerator

    e²−26eΔ−18e+48Δ²+20Δ−16.

Substitute e=24Δ+20+x to obtain x²+(22Δ+22)x+28Δ+24>0. Consequently **O union all A_(e+2), P_e and B_e has one Hall certificate in this unbounded range**. P and B may share the same residual because their new target spectra are disjoint; B's future I/direct channels cannot make the same claim.

### 3.3 Chordless isolated components and unrestricted positive odd layers

For an entire chordless C5 component Q0, P uses Q0 as its pentagon and exactly one exterior even cycle. V and M have no legal edge, and old sources and new C have roots outside Q0. At P D targets rooted in Q0 the actual inverse degree is two, not eight, and the D row is 5/2. Remove these covered P sources before applying the old two-fixed-roots component injection. Remaining exterior cycle data differ, so no D collision survives. For Q0=C3 the new B merge has no cross-component edge and admits no B; for larger Q0, B cannot fully cover that component. The earlier component extension therefore remains compatible.

The component map preserves arbitrarily many exterior cycles, hence permits 0,2,4,6,... positive odd cycles without a fixed layer cap. This is a compatibility extension of an old mechanism, not a new whole-graph class or a general non-isolated cancellation rule.

## 4. Independent short branch: comparable two-nonneighbor correction

Let v be nonadjacent to exactly x,y; write B=G−v, W=V(G) minus {v,x,y}, and D=C−H. Let c_X(S) count directed Hamilton paths on B[S] with both endpoints in W, allowing x,y internally; c_X(empty)=1. For nonempty T subset W, let g_z(T) count paths on T union {z} ending at z, and set only this auxiliary function g_z(empty)=0. Let d(T)=g_x(T)−g_y(T), and let h_xy(T) count paths from x to y on T union {x,y}, with h_xy(empty)=1 if xy is an edge.

The exact identity, without any comparability hypothesis, is

    D(G)=Σ_(S⊆V(B)) c_X(S)D(B[V(B)∖S])
         +Σ_(T⊆W) d(T)d(W∖T)
         +2Σ_(T⊆W) h_xy(T)H(B[W∖T]).

The first two exceptional bad-input families have different outer endpoints x,y. The unused outputs whose second segment is [x] or [y] give the same-endpoint products. Their difference is exactly the proposed convolution. All other unused outputs have second-segment endpoints x,y and give the last nonnegative term. The xy edge affects only the correction's T=empty term, by 2H(B[W]); this is not a claim that the whole D(G) is monotone in xy.

If N_G(x) intersect W is contained in N_G(y) intersect W, replace the terminal x by y on each support to inject g_x into g_y. All d(T)<=0, so every convolution summand is nonnegative. Reverse inclusion reverses all signs and has the same conclusion. The path-pair residual map also has an explicit inverse. For the smaller neighborhood at x, let a be the first vertex of the nonempty ordinary path P':

| Bad input | Condition | Unused output |
|---|---|---|
| ((x,P'),(Q',y)) | Always | ((Q',y,P'),[x]) |
| ((y,P'),(Q',x)) | a adjacent to x | ((Q',x,P'),[y]) |
| ((y,P'),(Q',x)) | a not adjacent to x | ((Q',y,P'),[x]) |

The second output segment identifies the middle exceptional vertex. Split there; for [x], the vertex immediately after internal y determines the first versus third branch. The third branch also requires the predecessor of y adjacent to x. The predicates are disjoint and uniquely restore both original directed subpaths. No added label or xy edge is used. The old kept/swapped map uses none of these outputs.

Empty W and singleton W give zero convolution and the correct direct xy or x-w-y contributions. H(empty)=H(singleton)=1 is unchanged. P5=x−a−v−b−y has incomparable neighborhoods {a},{b}, so its correction −2 does not contradict this result.

If P(G) denotes validity of the original inequality on every induced subgraph, the new rule gives P(G) iff P(G−v). Comparability survives restriction; retaining only one or neither exceptional vertex invokes the previous degree-one/zero rule. Thus an induced-minimal counterexample has complement minimum degree at least two and, at every complement-degree-two vertex, incomparable external neighborhoods of its two complement neighbors. No unique generalized core is claimed.

For a leaf complement four-cycle a−x−v−y−a, delete v opposite the attachment a: the two external complement neighborhoods equal {a}. Then x,y become leaves. Together with bridge leaves and isolated vertices, this gives an induced-hereditary deletion proof for all bridge/C4-block graphs. **This class was already covered by the first-round complement-bipartite theorem and the stronger second-round cactus theorem.** The new contribution is the exact correction and deletion rule, not a new solved graph class.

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

The pentagon direct-matching pool alone still has inverse degree eight and source/target ratio 8/5. The old T35-only ratio remains 5/3+5/6+3/4=13/4. Across all original odd lengths, a single even target pool has the unbounded harmonic source/target ratio proved in round 6, already above one for even target length at least ten. The new theorem uses actual different spectra and actual row surpluses; it does not invalidate any of these obstructions.

For complete F and all negative sources, zero/two-odd positives remain insufficient at every odd n>=13; every fixed cap of 2r positive odd cycles eventually fails, at odd n>=6r+7. The separate earlier one-odd-source total-capacity result is not substituted for an arbitrary-F local Hall proof.

General Ψ<1 pentagons and Ξ<1 B sources outside the isolated-component extension remain uncovered; the earlier Θ<1 triangle obligation is also retained. In particular, few chords and too few cross-cycle edges can defeat the present lower bounds without producing an identifiable component. A separate explicit complete-F frontier is Q7+R_e, e>=6, no transpositions, whose old row is 7/30+e/(15e−8)<1; it belongs to none of A/P/B. These gaps cannot be removed by assigning each odd length its own copy of a shared even pool.

The old benchmark remains F=K4 on 0123, triangle 456, and bridge 34. The nine historical A_D sources use six directed four-cycles or three double-transposition decompositions on 0123; the competitor has cycles (123),(46) and residual path [0,5]. Its triangle is not an isolated component and its path is nonempty. **This benchmark is still unpassed.** Neither the present empty-path allocation nor the vertex reduction is reported as a joint recovery rule for that collision.

The independent short branch still lacks a general compensation principle for incomparable neighborhoods: the convolution can be negative, and a global bound involving its additional nonnegative terms or induced defects is not proved. It does not replace the main shared-capacity obligation.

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
- Rounds 2, 3, 4, 5, 6 and 7 did not alter or recompile `Narayanan01.lean`; its SHA256 still matches the actually compiled round-1 source: `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`.
- No existing Main/CRIM target or CI workflow was changed or run by this checkpoint.
- Relevant [issue #20](https://github.com/hang4309/open-math-research/issues/20) was read and its configuration findings confirmed: the Lake file defines only Main, and the workflow neither triggers on this branch push nor builds/audits Narayanan01. The retained Narayanan evidence is local compilation, with no new Narayanan CI success claim. This issue remains open.
- None of the round-3/4/5/6/7 structural Hall proofs, split/capacity proofs, the user pentagon lemma, the merge/recovery/vertex-reduction and nested-neighbor proofs, or the obstruction proofs is Lean formalized. No new Lean/Lake compilation or CI run was performed in round 7.

## 9. Next directly executable research step

Read the latest remote HANDOFF and any relevant new issue, then continue from the actual research branch head. Do not rerun seven rounds or expand graph-order tables.

At fixed n=e+5, retain the actual joint table for O union A* union P* union B*. Normalize each admitted P and B row by its actual Ψ and Ξ, then recompute residual columns. Start with remaining B_e=Q3+R_e+one transposition sources having Ξ<1 outside the component extension. Add their old I and direct triangle-release operations: these enter exactly the C4+C_e and C_e+two-transposition pools now occupied by P's V and D. Direct B release has at most four inverse slots, because either of the two output transpositions can be the restored triangle edge, with either triangle direction. Do not use two or treat old q<1 exclusion as a permanent free pool.

A mixed Hall bound or recoverable alternating-path argument must pay for all these actual sources simultaneously. Keep general Ψ<1 pentagons as an explicit unresolved part of the original current family. Q7+R_e is another precise unbounded frontier only if useful; it cannot be handled by re-reserving a single-even pool for length seven. General negative layers, nonempty paths and the old bridge benchmark require a broader common mechanism.

The original conjecture is unfinished. Only this research branch's HANDOFF, Narayanan STATUS, three new manuscripts and round-7 evidence change. Main, CRIM, Draft PR #5, issue states/comments, Lean source, Lake and workflows remain outside the mutations. This checkpoint records a continuation point for the same research.
