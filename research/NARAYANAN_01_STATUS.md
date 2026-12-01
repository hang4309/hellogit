# Narayanan 0/1 inequality — round 5 checkpoint

Date: 2026-12-02 (UTC+8). Branch: `narayanan-01-20261201`.
Continuation baseline: `f0b4e7074e90e1d1d0e66e43ea56c4e147850555`.

**The original all-n, all-graph target remains unfinished.** Round 5 admits positive targets containing exactly two odd cycles, with a common inverse budget for splitting, contracting an existing even cycle, and combining two transpositions. It proves unbounded qualifying source unions, includes the entire old spectrum domain, and preserves the fourth-round main allocation under its original hypotheses. It also settles the complete-F one-odd pressure in total capacity at every odd size and proves when further positive odd-cycle layers are necessary. These are explicitly partial results, not a replacement of the original symmetric 0/1 goal. No new Lean, CI, external-review or originality claim.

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
| Original target | All n>=1, every simple undirected G, symmetric 0/1 | **Unfinished** |
| New shared two-odd target budget | Split one odd cycle; contract an existing even cycle; turn two transpositions into a triangle | One inverse-slot denominator counts every origin, both concrete odd-cycle identities and their directions |
| New joint source domain U | Empty residual path, exactly one odd cycle; K+S+C+P>=1 as defined below | Every mixed source subset satisfies Hall into actual T0 union T2 |
| Old spectrum domain | m−Δ>=Φ(E)+(L+1)/(2L) | Entirely included in U by the new common normalization of all-even targets |
| Long odd cycle with missing chords | L>=17(2 ceil(δ/2)+3), δ>=maximum degree of G on the odd support | New two-odd row exceeds one; arbitrary even skeleton and zero transpositions allowed |
| Complete odd support | F[V(Q)] complete and odd L>=23 | Same common inverse budget suffices; no global density assumption |
| Many contractible existing even cycles | At least 2L+2 old even cycles with every predecessor/successor shortcut present | Their contraction weights alone reach one, including all split/pair competition |
| Chordless odd support with pair reservoir | F=C_L disjoint union K_(2m), L>=7 odd, 4m(m−1)>=7L+6 | Pair-to-triangle channel covers these sources even though split and old lift have degree zero |
| Retain round-4 main and spectrum results together | Δ>=5,k>=Δ+2 | S0 union U has joint Hall; exact inverse-preimage exclusion protects old T4/T6/T44 capacity |
| Complete-F pressure: all one-odd sources | Every odd n>=7 | T0 union T2 has strictly sufficient total capacity; exact global rank injection with recovery, distinct from local Hall |
| Complete-F pressure: all negative sources | Positives truncated at at most 2r odd cycles | Insufficient for every odd n>=6r+7; with zero/two odd targets, failure begins at n=13 |
| Uniform-budget frontier even with complete F | One triangle plus one 2r-cycle, m=0, every r>=3 | Current row is 2r/(14r−1)<1; unbounded family remains outside U |
| Chordless single odd cycle | F=C_L, odd L>=7, no other source cycles | All four current channels have zero degree and T2 is empty; other all-even operations are necessary |
| Old bridge benchmark | K4–bridge–triangle, including nonempty-path competitor | **Still unpassed** |
| Lean/CI | Historical round-1 interpretation and n=1 only | Source unchanged; no round-5 Lean, Lake or CI; #20 remains an evidence gap |

The complete new manuscripts are [odd splitting](NARAYANAN_01_ODD_SPLIT.md), [the joint two-odd capacity certificate](NARAYANAN_01_TWO_ODD_JOINT_HALL.md), and [complete-F total capacity and layer obstruction](NARAYANAN_01_TWO_ODD_TOTAL_CAPACITY.md). Their exact reviewed bytes, independent local diagnostics and actual executions are indexed in [round-5 evidence](../audit/narayanan01/round5/README.md). These are internal role-separated checks, not external peer review or formal verification.

Earlier results remain in the unchanged manuscripts: [pentagon A/B](NARAYANAN_01_PENTAGON_AB.md), [round-4 mixed 3+4](NARAYANAN_01_MIXED_34_HALL.md), and [even spectrum](NARAYANAN_01_EVEN_SKELETON_HALL.md). They were not rerun. Historical manifests bind their original commits, not this updated HANDOFF/STATUS.

## 3. Fifth-round hard point: admit two odd cycles as real new capacity

Reuse the established signed identity
\[
\operatorname{per}(I+\operatorname{Adj}G)-H(G)
=|\mathcal P_+|-|\mathcal P_-|.
\]
All auxiliary cycles lie in F=complement(G). Directed cycles are modulo rotation only; transpositions occur once. The new negative source is s=(Q,E,M): odd Q has length L, E is an unordered family of long even cycles, M contains m transpositions, and the residual path is empty. A positive target has a singleton residual path and either zero or exactly two odd cycles. The fractional weights below are weights of an auxiliary relation, not changes to the original symmetric 0/1 problem.

### 3.1 Direction-preserving splitting and complete inverse recovery

Write Q=(v,p1,...,p_(L−1)) in its directed order. Choose odd a,b>=3 with a+b=L−1. Close the two consecutive paths on p1,...,p_a and p_(a+1),...,p_(L−1) only when both required F chords exist. Their orientations are inherited. No chord is assumed to exist.

For a fixed source, the output root determines v; the output support containing p1 is the first segment, determining a. This proves no repeated outputs, including a=b. Conversely, a target with two concrete directed odd cycles A,B of lengths a,b permits at most 2ab split inverse slots: order A,B, cut one directed edge in each, and append the two resulting directed paths after v. Checking the three reconnection edges recovers the unique candidate Q and all unmodified cycles.

The same target may also arise by contracting an old even cycle, or by replacing two old transpositions with a triangle. The complete inverse budget is
\[
\boxed{D_*(a,b)=2ab+a+b+3\mathbf1_{a=3}+3\mathbf1_{b=3}.}
\]

| Channel into the same actual two-odd target | Inverse slots | Recovery |
|---|---:|---|
| Split one odd cycle | 2ab | Order the two concrete cycles, cut one directed edge in each, reconnect through the root |
| Contract an old even cycle | a+b | Choose which target odd cycle was created; insert the root into one directed edge |
| Two transpositions create a triangle | 3 per triangular target odd cycle | Choose the triangle vertex paired with the root; the other two vertices form the second pair |

Two equal-length odd cycles remain different concrete supports, so both identities are counted. A triangle's target orientation does not create another factor two in the pair inverse. All three actual edge types receive weight 1/D_*. Their combined column load, across every source type and spectrum, is at most one. These are recovery rules given an inverse slot; an unlabelled local output is not falsely claimed to have just one original source.

### 3.2 The joint row criterion, including the previous all-even capacity

Set
\[
\Phi(E)=\sum_{R\in E}\frac{|R|}{2(|R|-1)},
\qquad A_s=\Phi(E)+\frac{L+1}{2L}.
\]
Let r_s=e_G(Q,V(M)), u_s=e_G(V(M)), and h(R) be the number of vertices of R whose predecessor and successor are F-adjacent. Define
\[
\begin{aligned}
K(s)&=\frac{\max(0,m-r_s/L)}{A_s},\\
S(s)&=\sum_{\text{legal splits }(v,a)}\frac1{D_*(a,L-1-a)},\\
C(s)&=\sum_{R\in E}\frac{h(R)}{D_*(L,|R|-1)},\\
P(s)&=\frac{\max(0,4m(m-1)-4u_s)}{D_*(L,3)}.
\end{aligned}
\]

The last numerator follows because a pair of transpositions has eight root/orientation candidates, while one missing cross edge destroys at most four. This provides a cross-cycle channel even if the old odd cycle has no closure chords at all.

For the old lift I, retain its actual degree bound d_I>=max(0,4Lm−4r_s), but give each edge the new weight 1/(4LA_s). At any actual all-even target, every possible new long cycle has A_s equal to the same target value Φ(E_t). Summing its inverse slots across all concrete long cycles gives column load at most one. Its row is at least K(s). In particular the entire old spectrum domain m−Δ>=A_s is retained because r_s<=LΔ.

Let U be **all** sources satisfying
\[
\boxed{K(s)+S(s)+C(s)+P(s)\ge1.}
\]
Each source row is at least one. Each all-even target has combined I load at most one; each two-odd target has combined S/C/P load at most one. The target sectors are disjoint. Summing once over an arbitrary mixed X subset U proves |N(X)|>=|X|. This is a common Hall certificate, not several potentially conflicting family matchings.

A deterministic augmenting-path algorithm on this finite relation fixes one matching table. Given an output in its image, recomputing that table recovers its unique original source. No local decoder or polynomial running-time bound is claimed.

### 3.3 Structural guarantees that include sources failing the old spectrum condition

The source qualification above has unbounded, explicitly proved sufficient conditions:

- **Long odd cycle:** for δ>=maximum degree of G[V(Q)],
  \[
  L\ge17(2\lceil\delta/2\rceil+3)\implies S(s)>1.
  \]
  Missing chords are grouped by their unique even directed distance on the odd cycle. Total loss budget is at most Lδ/2. Sorting the per-unit loss weights and handling the equal-length central half-pair leaves a harmonic-sum lower bound. If F[V(Q)] is complete, every odd L>=23 suffices at the same D_* weights. Other cycles are arbitrary and m can be zero.
- **Many existing even cycles:** if at least 2L+2 old even cycles have every predecessor/successor shortcut, then h(R)=|R| and each contributes at least 1/(2L+2). Thus C(s)>=1. Cross-cycle edges and all other chords need not be present.
- **A chordless odd support with a pair reservoir:** in F=C_L disjoint union K_(2m), choose Q to be the chordless odd L-cycle and M any perfect matching on the complete component. If L>=7 and 4m(m−1)>=7L+6, the pair channel has weight at least one. Old lift and split have degree zero, while pair-to-triangle degree is exactly 4m(m−1). Here Δ(G)=L+2m−3, so the old spectrum condition fails.

These results concern source-domain cancellation, not a newly proved whole-graph Narayanan class. They all use the same combined inverse budget; none adds a hidden marker to the target.

### 3.4 Preserve the fourth-round main certificate without spending its targets twice

In the fourth-round main range Δ>=5,k>=Δ+2, let S0=S3 union S5 union S34. Keep its established T4/T6/T44 allocation on S0, and use the new certificate only on U minus S0.

For an I output, the long-even spectrum is precisely E plus the new (L+1)-cycle. Having only one 4-cycle implies source S3; only one 6-cycle implies S5; exactly two 4-cycles implies S34. Thus after removing S0, no new I output lies in T4/T6/T44. The remaining new targets have two odd cycles and were not used by the old main certificate. This proves joint Hall for
\[
\boxed{S0\cup U.}
\]

The conclusion retains the old three-family domain, every old Φ-qualified source, and the new qualifying sources. It does not include the separate Δ=4,k=6 supplement that already reserved T33; that occupied two-odd layer needs its own new accounting.

### 3.5 The complete-F pressure for every odd size

For G empty, write E(z)=(1−z²)^(-1/2), O(z)=atanh(z)−z. All one-odd sources have EGF EO; all singleton zero/two-odd targets have EGF zE(1+O²/2). The new analytic proof shows
\[
|T_0(2k+1)|+|T_2(2k+1)|>|S_1(2k+1)|
\quad(k\ge3).
\]

With a_k=[z^(2k)]E, r_k=[z^(2k+1)]EO/a_k and t_k=[z^(2k)]EO²/(2a_k), the normalized difference D_k=1+t_k−r_k has D_3=1/1575>0. Its exact increment for k>=4 is a positive factor times r_(k−1)−h_k, where h_k<=26/25<206/175=r_3<=r_(k−1). Hence the inequality holds at every larger odd size, not by finite extrapolation.

An exact first-cycle counting recurrence gives a deterministic global rank/unrank injection for this complete-F pressure domain, with recovery of every original directed cycle. It is not direction-preserving, is not a proof of local Hall for the four-channel relation, and does not extend to arbitrary missing-chord graphs. The original inequality for the empty G was already immediate; the new result verifies the required signed-cancellation capacity, not that trivial graph case.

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

## 6. Strict obstructions and the first unclosed obligations

### 6.1 The common inverse budget is sufficient, not exhaustive

Even with F complete, let the source have a triangle Q, one directed even cycle of length 2r, no transpositions and an empty residual path, with any r>=3. Then K=S=P=0 and
\[
C=\frac{2r}{D_*(3,2r-1)}=\frac{2r}{14r-1}<1.
\]
This is an unbounded family outside the current criterion. It disproves sufficiency of these particular uniform weights for the entire source domain, not existence of another common Hall allocation. The complete-F total count and global rank injection remain valid.

At fixed n=9+2m, with only the number of transpositions fixed, the complete-F source spectra S9, S36 and S54 have ratios to the same T35 target spectrum 5/3, 5/6 and 3/4. Their sum is 13/4>1. The S5 source with m+2 transpositions adds another 3/[4(m+1)(m+2)]. These count all labelled objects, without freezing a particular matching. Consequently a T35-only scheme cannot cover the full block, regardless of how source identity is encoded.

### 6.2 Missing chords can eliminate the entire new target sector

For F a chordless odd cycle C_L, L>=7, and the source consisting of that one directed cycle, every new split fails, there is no even cycle to contract, and there are no transpositions to borrow or combine. All four current channels have degree zero. More strongly, F has no two vertex-disjoint odd cycles, so its entire T2 target sector is empty. The same target obstruction holds for the disjoint union with chordless even cycle/edge components.

All-even positive targets still exist: release one odd-cycle vertex and pair successive vertices along the remaining path. A universal argument must include additional relations that can create these smaller even components and recover the lost source information while respecting already allocated T0 capacity. This is a channel/target-space obstruction for the unrestricted all-graph goal, not a counterexample to the original inequality. These graphs need not satisfy old restricted density assumptions.

### 6.3 Why a fixed number of positive odd-cycle layers cannot be the final answer

For complete F, let S_odd contain all full negative covers with any odd number of odd cycles. The exact formal identity
\[
zE\cosh O-E\sinh O=\sinh z
\]
shows that at every odd size, all singleton positive covers outnumber all negative covers by exactly one. If positives are restricted to at most 2r odd cycles, the difference becomes
\[
1-\sum_{h\ge r+1}|T_{2h}(n)|.
\]
The first omitted sector contains 2r+2 triangles and a root, so is absent through odd n<=6r+5 and has more than one actual object for every odd n>=6r+7 (add transpositions for the remaining vertices). Thus every fixed layer cutoff fails eventually. In particular zero/two-odd positives fail for ALL negative sources at every odd n>=13; four-odd positives are necessary additional capacity there.

The distinction is essential: T0 union T2 suffices in total for the complete-F ONE-odd source family at every odd n>=7. It does not suffice for the enlarged ALL-negative family from n=13 onward. Neither statement proves the corresponding arbitrary-F local Hall theorem.

### 6.4 The old bridge benchmark is still independent and unresolved

Let F consist of K4 on 0123, triangle 456, and bridge 34. Then k=3,Δ=4. The historical nine A_D have six directed-4-cycle and three double-transposition choices for D on 0123, together with triangle (456) and an empty residual path. Their competitor B has cycles (123),(46) and residual path [0,5].

The nonempty-path B is outside the new source domain, and the old density main theorem does not apply. Some contraction outputs exist, but this does not establish common capacity for the original mixed collision. No round-5 result is described as passing this benchmark.

The old Δ=4,k=6 chordless-four-cycle S34 boundary, the low-Δ three-family boundary, multiple-odd negative sources and nonempty residual paths remain separate open obligations. They are not replaced by a finite boundary task in this round.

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
- Rounds 2, 3, 4 and 5 did not alter or recompile `Narayanan01.lean`; its SHA256 still matches the actually compiled round-1 source: `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`.
- No existing Main/CRIM target or CI workflow was changed or run by this checkpoint.
- Relevant [issue #20](https://github.com/hang4309/open-math-research/issues/20) was read and its configuration findings confirmed: the Lake file defines only Main, and the workflow neither triggers on this branch push nor builds/audits Narayanan01. The retained Narayanan evidence is local compilation, with no new Narayanan CI success claim. This issue remains open.
- None of the round-3/4/5 structural Hall proofs, split/capacity proofs, the user pentagon lemma, or the obstruction proofs is Lean formalized. No new Lean/Lake compilation or CI run was performed in round 5.

## 8. Next directly executable research step

Read the latest remote HANDOFF and new relevant issues, and continue the same branch from its actual head. Keep the original all-n symmetric 0/1 target; do not repeat the five completed checkpoints, enlarge finite graph tables, or replace mathematical progress with the #20 CI configuration issue.

The first unbounded allocation task is the triangle plus a 2r-cycle family, m=0, r>=3. At the same T_(3,2r−1) target, jointly reallocate contraction of the 2r-cycle, splitting a (2r+3)-cycle, contraction of a 4-cycle while retaining a (2r−1)-cycle, and the two-transposition source. The present combined weight gives only 2r/(14r−1) to the first family. Explore a direction-preserving merge of the old odd and even cycles into all-even output as well, but charge its incoming sources against the actual old and new T0 loads. A new joint Hall inequality or an alternating-path rule with recovery is required; separate family matchings are insufficient.

Independently, when F has no pair of disjoint odd cycles, T2 cannot supply capacity at all. A concrete operation to investigate is releasing an odd-cycle vertex and pairing alternate edges of the remaining path into transpositions. The missing obligation is unique recovery/common capacity against every source already using those all-even targets, not merely existence of a legal output.

The complete-F total-capacity pressure for all one-odd sources is closed by the new analytic result, while the full local Hall relation is not. Extending to all negative odd-cycle counts requires unbounded even positive odd-cycle layers; the exact cutoff obstruction must be respected. Keep the old bridge example, nonempty residual paths and low-degree boundaries explicit.

The original mathematical objective remains unfinished. This handoff is a continuation point for the user, not a declaration that the conjecture or research is concluded. Main, CRIM, Draft PR #5, issue states/comments, Lean source, Lake and workflows remain outside this round's mutations. Only actually compiled historical Lean content retains that status.
