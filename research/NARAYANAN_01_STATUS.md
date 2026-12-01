# Narayanan 0/1 inequality — round 4 checkpoint

Date: 2026-12-02 (UTC+8). Branch: `narayanan-01-20261201`.
Continuation baseline: `1fe7efee57076d13514481855fd788df165677ed`.

**The original all-graph target remains unfinished.** Round 4 verifies the user’s pentagon A/B lemma, proves a joint allocation including the 3+4 source type, and proves a general even-cycle spectrum certificate. These are explicitly restricted source-domain results, not the original inequality for every graph satisfying a degree assumption. The new all-even-target obstruction is a counterexample to a target restriction, not to Narayanan. No new Lean/CI or priority claim.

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

| Item | Exact scope | Current status |
|---|---|---|
| Original target | All n>=1 and all simple undirected G | **Unfinished** |
| User pentagon A/B lemma | S5 to T6, Δ>=3 and k>=Δ+2; q=0 and q>0 mixed at each inverse slot | Proved by a single weighted Hall certificate; includes the original density boundary |
| Main three-family allocation | S3 union S5 union S34, Δ>=5 and k>=Δ+2 | Every mixed subset satisfies Hall into actual T4/T6/T44, with shared capacities explicitly deducted |
| Further three-family range | Δ=4, k>=7 | Complete S3/S5/S34 joint certificate |
| Remaining Δ=4 boundary | Δ=4,k=6 | With T33, all S3/S5 and S34 with at least one F diagonal in its 4-cycle are covered; chordless-in-F 4-cycle sources remain open |
| General existing-even-cycle spectrum | One odd cycle Q, any long even family E and m transpositions; m−Δ >= Φ(E)+(j+1)/(2j+1) | Joint Hall over all eligible source spectra; all possible modified target cycles contribute to the same load |
| All-even singleton target restriction | All one-odd-cycle sources with arbitrary even companions, G empty | Impossible for every odd n>=7; exact source/target ratio grows without bound |
| Older three-round results | Original hypotheses of their source files | Retained unchanged, not rerun; old A-only failures do not refute the new A/B relation |
| Old K4–bridge–triangle benchmark | Includes three S3, six S34 and a nonempty-path source | **Still not covered by the new joint theorem** |
| Lean and CI | Historical round-1 interpretation and n=1 compilation only | Source unchanged; no round-4 Lean/CI; #20 evidence gap remains open |

The complete new manuscripts are [pentagon A/B](NARAYANAN_01_PENTAGON_AB.md), [mixed 3+4 allocation](NARAYANAN_01_MIXED_34_HALL.md), and [general even spectrum / target obstruction](NARAYANAN_01_EVEN_SKELETON_HALL.md). The [round-4 evidence index](../audit/narayanan01/round4/README.md) binds their final bytes and role-separated internal reviews. Historical manifests remain bound to their original commits.

## 3. Fourth-round hard point: include existing long even cycles

Reuse the established signed identity
\[
\operatorname{per}(I+\operatorname{Adj}G)-H(G)=|\mathcal P_+|-|\mathcal P_-|.
\]
All auxiliary cycles use F=complement(G), directed cycles are modulo rotation only, and transpositions are counted once. Each source below has empty residual path and odd full coverage. Each target has a singleton residual path and even nonempty coverage. Thus the inequalities concern genuine subsets of the original signed objects. Fractional edge weights below belong only to the auxiliary Hall certificates; the original graph and permanent remain symmetric 0/1.

### 3.1 The candidate pentagon lemma, including mixed q cases

Let a source have directed pentagon Q and m=k−2 transpositions. A releases a Q vertex and inserts one external pair consecutively into the gap. B releases one endpoint of the external pair and inserts its partner into a directed Q edge. Directions are preserved for the chosen auxiliary Q.

For one pair ab, marking its two neighborhood sets on Q produces C10 squared. The cyclic-gap argument and the 4-regular complement identity prove
\[
e(S)\ge2|S|-7.
\]
Let q=|E(G[V(Q)])|. For q>0, retain the actual Q and give each relation edge base weight one. For q=0, F[V(Q)]=K5: allow all 24 directed Hamilton pentagons on that vertex set and give each actual source-target edge weight 1/24. “24” includes changes of cyclic order, not merely reversal.

If s=|A|+|B|, the q=0 output union for one external pair has exactly
\[
D(A,B)=6[s(s-1)-2|A\cap B|]\ge48s-144
\]
distinct targets. Direction and auxiliary-cycle duplicates are explicitly resolved in the manuscript.

With 2q+r<=5Δ and Σs=10m−r, the base source weights satisfy
\[
d_w^+(s)\ge
\begin{cases}
14m-10\Delta,&q=0,\\
13m-10\Delta+4q,&q>0.
\end{cases}
\]
A T6 target has six consecutive-pair inverse slots and six single-insertion slots. Each slot uniquely determines the recovered five-set U. Its q_U is therefore fixed: the slot contains either at most one weight-one source, or at most 24 sources of weight 1/24. The two cases cannot both consume the same slot. Thus
\[
d_w^-(t)\le12.
\]
At m>=Δ, Δ>=3, both row bounds are at least 12. This proves Hall for every mixed q=0/q>0 source subset; S3 can simultaneously retain its separate T4 layer.

The stated Hamiltonian stress family works for every d>=8: old A has no output, B has exactly 5d direction-preserving outputs, and the manuscript supplies an explicit Hamilton ordering of G. This verifies the strengthened operation on a nontrivial Hamiltonian pressure example.

### 3.2 Three source types, shared T4 and T6 capacities

S34 has one triangle Q, one directed 4-cycle R, and k−3 transpositions M. Let
\[
u=e_G(Q,V(M)),\qquad r=e_G(Q,R),\qquad u+r\le3\Delta.
\]

The new triangle-plus-pair A/B relation keeps R and produces T44. For a fixed external pair, with neighborhood counts f_a,f_b and common-neighbor count c, its exact number of outputs is
\[
\binom{f_a+f_b}{2}-c\ge2(f_a+f_b)-4.
\]
Hence
\[
d_{44}\ge8(k-3)-2u,\qquad d_{44}^-\le16.
\]
The reverse bound includes both choices of which output 4-cycle was created. Every actual edge receives weight 1/16.

A direction-preserving merge of Q and R produces T6, with
\[
d_6\ge\max(0,24-4r),\qquad d_6^-\le12.
\]
Set
\[
\delta_5=\min(4\Delta,3\Delta+4),\qquad
b_\Delta=\frac1{12}-\frac1{\delta_5}.
\]
Normalize S5's base weights by δ5, and assign each S34 merge edge weight bΔ. At each actual T6 target,
\[
\operatorname{load}_{S5}+\operatorname{load}_{S34}
\le12/\delta_5+12b_\Delta=1.
\]

The crucial extra channel releases a triangle vertex directly and leaves R plus the opposite triangle edge and M. Its output is T4, already used by S3. For that target let h be the number of 4-cycle edges whose two endpoints are F-neighbors of its root, and a the number of matching edges with the same property. S3 edges have weight 1/12, giving total load at most h/6. Every S34 direct-release edge receives
\[
w_D=\frac{1-h/6}{2a}.
\]
If a=0, there is no such S34 edge. Its reverse degree is at most 2a, so the two source types together load T4 by at most one.

For a fixed S34 source, Cauchy applied to its three actual output denominators gives
\[
W_D\ge\frac{3}{6(k-2)-u}.
\]

These are capacities of the ordinary output objects, without extra source-type labels:

| Target | Combined load |
|---|---|
| T4 | S3: <=h/6; S34 direct release: <=1−h/6 |
| T6 | S5: <=12/δ5; S34 merge: <=12bΔ |
| T44 | All S34 A/B origins, including both 4-cycle identities: <=16/16 |

For Δ>=6, k=Δ+2, the T44/T6 source bounds already give weight at least (Δ+2)/8>=1. For Δ=5,k=7, all three channels give
\[
W\ge\frac{32-2u}{16}+\frac3{30-u}
+\frac7{228}\max(0,24-4r),\qquad u+r\le15.
\]
The first two terms decrease in u on the allowed interval. Substituting u=15−r reduces this to
\[
g(r)=\frac{1+r}{8}+\frac3{15+r}
+\frac7{228}\max(0,24-4r),
\]
whose global minimum is
\[
g(6)=\frac78+\frac17=\frac{57}{56}>1.
\]
Larger k only improves the relevant row estimates. Thus, for Δ>=5,k>=Δ+2, all three source families emit at least unit weight while every shared target receives at most unit weight. Summing over any mixed source subset proves the joint Hall inequality.

The same proof also covers Δ=4,k>=7. At Δ=4,k=6, adding the disjoint T33 layer covers S34 whose original 4-cycle has at least one F diagonal: releasing a 4-cycle vertex and closing the remaining triangle has degree 4−2q_R and reverse degree at most 6. The chordless-in-F 4-cycle case is not closed.

### 3.3 Arbitrarily many existing even cycles: sum all source spectra

For a source with one (2j+1)-cycle, existing long even cycles E, and m transpositions, define
\[
\Phi(E)=\sum_{C\in E}\frac{|C|}{2(|C|-1)}.
\]
Include all source spectra satisfying
\[
m-\Delta\ge\Phi(E)+\frac{j+1}{2j+1}.
\]
Release an odd-cycle vertex and borrow one transposition, leaving E unchanged. A source has at least 4(2j+1)(m−Δ) neighbors. A target with t transpositions and a_r cycles of length 2r may have been created from any one of its long cycles; all identities are counted. With per-edge source weight
\[
\frac1{4(2r-1)(m-\Delta)},
\]
their combined load is at most
\[
\frac{\sum_{r\ge2}a_r\,r/(2r-1)}{t+1-\Delta}.
\]
Every possible source qualification becomes the same target inequality, so this load is at most one. This is a joint Hall certificate over the full declared spectrum domain, including repeated lengths and different source spectra sharing one target.

For example, a 4+6 target receives both 3+6 and 5+4 source types, with combined load 19/[15(t+1−Δ)]. The condition t+1−Δ>=2 closes that capacity block.

This spectrum certificate and the three-family certificate are alternatives on their respective declared domains. Their matching tables cannot simply be superimposed. A fixed deterministic augmenting-path algorithm gives a finite global matching and inverse lookup for either certificate; no local decoder or polynomial-time bound is claimed.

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

## 6. Strict obstructions and the current frontier

### 6.1 What the new pentagon relation changes

The former zero-degree example applied to A alone. It is not a counterexample to the new A/B relation. The user’s strengthened Hamiltonian stress family explicitly has zero A outputs and 5d B outputs for every d>=8.

The former uniform common-base budget is still false; it is not used in the new state-dependent T4 allocation. Its failure did not disprove global Hall.

### 6.2 Exact capacity of a fixed all-even spectrum

For G empty, if a target has t transpositions and long even spectrum a, the total number of all possible source spectra obtained by replacing one 2r-cycle by a (2r−1)-cycle and adding one transposition has exact ratio
\[
\frac{\#\text{sources}}{\#\text{targets}}
=\frac{\sum_r a_r r/(2r-1)}{t+1}.
\]
This equals the spectrum certificate's complete-graph load. Above one, even a perfect choice of labels or a local inverse cannot overcome the target count.

In particular S34 at n=9 has 15120 objects, while T44 has 11340, ratio 4/3. This rules out restricting that entire source family to T44; it does not rule out the new certificate using additional target types.

### 6.3 A global all-even-target restriction is impossible at unbounded size

Take G empty, F complete. Let S_k be all full covers having exactly one odd cycle of length >=3 and arbitrary even cycles. Let T_k be all singleton residual paths with only even cycles. Their exponential generating functions are
\[
E(z)=(1-z^2)^{-1/2},\quad T(z)=zE(z),\quad
S(z)=(\operatorname{atanh}z-z)E(z).
\]
The exact ratio R_k=|S_k|/|T_k| satisfies
\[
R_0=0,\qquad
R_k=\frac{4k^2R_{k-1}+2k}{4k^2-1}.
\]
Since R_3=206/175>1 and R_k−R_(k−1)>1/(2k), the ratio is greater than one for every k>=3 and is unbounded. This is an analytic infinite family, not graph-order enumeration.

At n=7, these sources total 1854, versus only 1575 all-even singleton targets. Singleton plus two directed triangles supplies another 280 positive objects, giving 1855. For G empty there is no legal residual path of length greater than one. Thus a full proof must admit suitable positive configurations containing two odd cycles; excluding all of them cannot be the endpoint of this research.

The restriction is disproved, **not Narayanan's inequality**.

### 6.4 The old bridge benchmark remains independent and unresolved

Let F consist of K4 on 0123, triangle 456, and bridge 34. Then k=3,Δ=4. The nine A_D=(D union {(456)},empty) have six S34 cases (directed 4-cycle D) and three S3 cases (double-transposition D). The old B has cycles (123),(46) and residual path [0,5].

The S3 lift remains zero-degree. The six S34 cases have no external transposition for T44 and cannot merge across the bridge into T6. Direct release and T33 contraction may produce some outputs, but neither the parameter hypotheses nor the source domain cover this whole collision including B. No result here is described as having repaired that benchmark.

### 6.5 First unclosed obligations

Within the three-family density boundary, the remaining cases include Δ=4,k=6 with a chordless-in-F original 4-cycle, and the Δ<=3 original boundary. S5 alone has been covered at Δ=3; the unresolved statement there is the larger mixed source family.

For an unbounded extension, source spectra below the Φ condition need new target types and an updated common budget. The new total-count obstruction shows that positive pairs of odd cycles must enter. Further long-cycle combinations, multiple-odd-cycle negative sources, nonempty residual paths and their competition with already used targets remain outside the present proof.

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
- Rounds 2, 3 and 4 did not alter or recompile `Narayanan01.lean`; its SHA256 still matches the actually compiled round-1 source: `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`.
- No existing Main/CRIM target or CI workflow was changed or run by this checkpoint.
- Relevant [issue #20](https://github.com/hang4309/open-math-research/issues/20) was read and its configuration findings confirmed: the Lake file defines only Main, and the workflow neither triggers on this branch push nor builds/audits Narayanan01. The retained Narayanan evidence is local compilation, with no new Narayanan CI success claim. This issue remains open.
- None of the round-3 or round-4 joint Hall proofs, the user pentagon lemma, or the obstruction proofs is Lean formalized. No new Lean/Lake compilation or CI run was performed in round 4.

## 8. Next directly executable research step

Read the latest remote HANDOFF and issues and continue the same branch from its actual head. Keep the original all-n symmetric 0/1 target; do not rerun the four completed rounds, enlarge finite graph tables, or turn the CI gap into the research task.

A concrete unbounded next step is to treat 3+6 and 5+4 sources together (all other cycles transpositions, empty residual path) using the same T35 positive layer. Contracting the even cycle by releasing a vertex makes one of T35's two odd cycles; in reverse, the two source types use the five insertion positions in the 5-cycle and the three insertion positions in the 3-cycle. Those loads must be added at the same actual target and coordinated with T46/T8 and any existing shared layers. No Hall bound for this enlarged domain is currently asserted.

Keep the low-degree three-family boundary and the old seven-point bridge benchmark explicit as separate outstanding obligations. Record rigorous partial results, failed routes and the first missing condition. The fourth-round handoff does not mean the research objective is complete.

Main, CRIM and Draft PR #5 remain unchanged. Only actually compiled Lean content may be marked compiled; all new structural proofs remain unformalized.
