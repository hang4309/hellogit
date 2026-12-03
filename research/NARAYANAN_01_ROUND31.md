# Narayanan round 31: row-budgeted multi-even-cycle rerouting beyond condition (30.5)

Date: 2026-12-03 (UTC+8). Every write in this round explicitly targets `narayanan-01-20261201`. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 write, no issue comment, and no external contact.

## 1. Remote baseline, issue audit, and protected refs

Starting research HEAD was verified as `5d986a106638369453c88b1e6aea32e0e8fc346c`. Read HANDOFF, ROUND30, ROUND29, ROUND28, ROUND27, ROUND25 and ROUND21. Issues #20–#25 were read directly, including full bodies and all comments; all remain open with zero comments. Issue #26 does not exist. No new related issue was found. PR #5 remains open, Draft, unmerged. main was read-only checked at `f82d7321cad795548e12c22adcfe503092250e91`; CRIM untouched. All writes in this round explicitly use the research branch. No reset, force-push, main ref update, PR edit, issue comment, closure, or external contact occurred.

## 2. Corrected ROUND30 claims

### 2.1 ROUND30 versus ROUND27

The ROUND30 estimate \(K_k\ge3/2\) was proved only for old-I rows entering a **deficient** group \(C_Q<2\). An I edge entering a successful group \(C_Q\ge2\) can still be a genuine zero-domino collision edge. ROUND30 leaves it unchanged, while ROUND27 scales every genuine collision column subject to its exact row condition \(W_I-\ell_{\rm exact}\ge1\). The deficient-group \(K_k\ge3/2\) estimate cannot be applied to those successful-group rows.

No proof currently shows that every successful-group row retained unchanged by ROUND30 satisfies ROUND27's exact row condition. Conversely, no actual qualified row or unbounded family has been exhibited that ROUND30 covers but ROUND27 does not. Therefore the source-domain relation is **undetermined by the current proofs**: do not claim equality or strict inclusion. The proved difference is allocation behavior only.

This correction is made in ROUND30 §5, §7 and HANDOFF §30.4.

### 2.2 The two R boundary pairs

The \(2q-6\) bound in ROUND30 counts \(2q-4\) cross pairs between the borrowed pair p and \(R\setminus p\), and removes **at least two specified F boundary edges** at the ends of the deleted consecutive block. Additional F-chords between p and \(R\setminus p\) only decrease the number of G-edges. No inducedness assumption on R is made. The wording in ROUND30 §3 now says “at least two”, not “exactly two”.

## 3. General row-budgeted group allocation

Fix a zero-domino group with selected odd cycle \(Q\) of length
\[
N=2m-1,\qquad m\ge3,
\]
and root targets \(t_v\), \(v\in Q\). Let \(H_I(t_v)\) be the actual old-I load and
\[
c_v=1-H_I(t_v),\qquad C_Q=\sum_{v\in Q}c_v.
\]
Each of the two orientation source rows has unit mass and the same N root targets.

For an old-I source row s, let \(W_I(s)\ge1\) be its **actual** old-I row mass. Its matching has m pairs whenever it enters a target in this group: an I inverse restores one borrowed pair to the target's \(m-1\) dominoes. Put
\[
h_0=\frac2N,\qquad
\boxed{\sigma_s=\min\left(h_0,\,1-\frac1{W_I(s)}\right).}
\]
Scale only edges of s entering targets of deficient groups with the same matching parameter m, and only by a chosen amount between zero and \(\sigma_s w_I(s,t)\). Since
\[
\sigma_s W_I(s)\le W_I(s)-1,
\]
the total removed mass from row s, even across several disjoint target groups, is at most its actual row surplus. Rows with \(W_I=1\) are not reduced.

For one group, let \(a_v\) be the total old-I mass actually removed from column \(t_v\), with
\[
0\le a_v\le\sum_{s\to t_v}\sigma_s w_I(s,t_v).
\]
The residual capacity after reduction is \(c_v+a_v\). If
\[
\boxed{\sum_{v\in Q}\left(c_v+a_v\right)\ge2,}
\tag{31.1}
\]
send \(x_v=(c_v+a_v)/\sum_u(c_u+a_u)\) from each of the two orientation rows to \(t_v\). Each source row has total one, and the combined new load \(2x_v\) is at most \(c_v+a_v\). If \(C_Q\ge2\), take \(a_v=0\) and do not alter any old-I edge. If \(C_Q<2\), the reductions can be chosen continuously up to their per-edge caps to supply exactly the missing aggregate amount \(2-C_Q\), whenever the maximum available reduction satisfies (31.1).

Different zero-domino target groups are disjoint by the recovered singleton-plus-domino support, retained directed cycles and canonical selected-cycle rule. An old-I row can touch only groups with the same m, since its matching size is fixed. Thus its single row budget \(\sigma_sW_I(s)\le W_I(s)-1\) controls all reductions across all deficient groups simultaneously. This is a genuine row/column flow construction, not merely a Hall-condition restatement.

## 4. Structural multi-even-cycle lower bound using each R's own inverse mass

Let E be the nonempty retained even-cycle family, \(q_R=|R|\), and
\[
\Phi=\Phi(E)=\sum_{R\in E}\frac{q_R}{2(q_R-1)}.
\]
For each R define:
- \(e_R=e_G(Q,R)\), the actual number of G cross-edges;
- \(b_R(v)\), the number of indexed directed three-edge arcs of R whose two endpoints are F-neighbors of v;
- \(\beta_R(v)=q_R-b_R(v)\);
- the formal I inverse mass from R across the root group,
\[
T_R=\sum_{v\in Q}\frac{b_R(v)}{2(q_R-1)\Phi}.
\]

The indexed arcs retain multiplicity. A G-neighbor \(r_j\) of v blocks the two distinct indexed arcs starting at j and ending at j; for every even \(q_R\ge4\) these are distinct, including C4/C6.

### 4.1 Residual capacity

ROUND29's inverse-slot formula gives
\[
H_I(t_v)\le\sum_{R\in E}
\frac{b_R(v)}{2(q_R-1)\Phi}.
\]
Since \(\sum_R q_R/[2(q_R-1)\Phi]=1\),
\[
C_Q\ge\sum_{R\in E}
\frac{\sum_v\beta_R(v)}{2(q_R-1)\Phi}
\ge\sum_{R\in E}\frac{e_R}{2(q_R-1)\Phi}.
\tag{31.2}
\]
The last inequality holds because every G cross-edge blocks at least one indexed arc.

Each G cross-edge blocks at most two indexed arcs. Hence
\[
\sum_v\beta_R(v)\le2e_R,\qquad
\boxed{T_R\ge
\frac{(Nq_R-2e_R)_+}{2(q_R-1)\Phi}.}
\tag{31.3}
\]

### 4.2 Per-R lower bound on the actual old-I row surplus

An I inverse into \(t_v\) choosing R has:
- old operated odd cycle \(Q'=\{v\}\cup(R\setminus p)\), length \(L=q_R-1\);
- old matching of m pairs: the borrowed pair p plus the \(m-1\) dominoes of Q-v;
- old even skeleton \(E\setminus\{R\}\), so the ROUND21 normalization is exactly \(A_i=\Phi(E)\).

The G-edge count from \(Q'\) to the old matching is at most
\[
r_i\le(2m-4)+e_R+(2q_R-6)
=2m+2q_R-10+e_R.
\]
The terms are: v to Q-v (because F[Q] is an induced \(C_N\)); all Q-R cross-edges; and the \(2q_R-4\) cross pairs between p and R-p, with at least two specified F boundary edges. Extra F-chords only lower the G count.

Substitution in ROUND21's row formula gives
\[
\boxed{
K_i\ge\kappa_R:=
\frac{m(q_R-3)-2q_R+10-e_R}
{(q_R-1)\Phi}.
}
\tag{31.4}
\]
If \(\kappa_R>1\), every formal I inverse using R is an admitted old-I source row and its actual mass satisfies \(W_I(s)\ge K_i\ge\kappa_R\). Therefore its allowable reduction fraction obeys
\[
\sigma_s\ge
\boxed{\sigma_R:=
\min\left(\frac2N,\,1-\frac1{\kappa_R}\right).}
\tag{31.5}
\]
Set \(\sigma_R=0\) when \(\kappa_R\le1\); no qualification or removable mass is asserted for that R channel.

For every R with \(\kappa_R>1\), all its formal inverse edges are present in the qualified old-I table. Their total mass is exactly \(T_R\), and the removable mass from those edges is at least \(\sigma_RT_R\). Combining (31.2)–(31.5), a sufficient structural condition for the row-budgeted group flow (31.1) is
\[
\boxed{
\mathcal A_Q:=
\sum_{R\in E}
\frac{e_R+\sigma_R(Nq_R-2e_R)_+}
{2(q_R-1)\Phi}
\ge2.
}
\tag{31.6}
\]
This condition charges each even cycle only for its own legal inverse mass and its own source-row surplus. It does not assign the entire group deficit to every R, and it does not require all inverse rows to have \(K_i\ge3/2\).

## 5. ROUND34 restoration: admissible 45-C4 complete-F-join family

**ROUND35 re-audit:** source admissibility, exact inverse qualification and degree, and the simultaneous flow over every actual directed group have been independently checked. The example is restored on that mathematical evidence.

Take:
- \(Q=C_{189}\), so \(N=189,m=95\);
- \(E\) consists of 45 vertex-disjoint induced C4 cycles \(R_1,\ldots,R_{45}\);
- four further vertex-disjoint induced odd cycles \(S_1,\ldots,S_4\), each of arbitrary odd length at least five;
- no source dominoes, no selected triangle cycle, and empty residual path.

Define F/G on these supports as follows:
1. F[Q] is exactly the chordless C189.
2. Each F[R_j] is exactly a chordless C4.
3. Every Q-R_j cross pair is an F-edge.
4. Each S_i induces its stated odd cycle and has exactly one F bridge to the core \(Q\cup\bigcup R_j\); all its other cross pairs to the core and to other S_h are G-edges.
5. Choose the fixed vertex order so Q is the lexicographically least odd-cycle support.

Then F is connected, the five odd cycles are induced, Q is the selected cycle, and the graph order is unbounded as the four \(S_i\) lengths grow.

For every root v and every R_j, all four indexed arcs are legal:
\[
b_{R_j}(v)=4,\qquad \beta_{R_j}(v)=0.
\]
Thus there are no E-safe roots. The inverse mass contributed by one C4 to one target is
\[
\frac{b}{2(q-1)\Phi}=\frac4{2\cdot3\cdot30}=\frac1{45},
\]
because
\[
\Phi=45\cdot\frac23=30.
\]
All 8 inverse identities per C4 (four indexed arcs times two orientations) are qualified, as verified below. Therefore every root target is exactly saturated:
\[
\boxed{H_I(t_v)=45\cdot\frac1{45}=1,\qquad C_Q=0.}
\]

For an I inverse choosing any R_j, the old source has:
- a triangle \(Q'=v\cup(R_j\setminus p)\);
- m=95 old dominoes (p plus 94 pairs from Q-v);
- 44 retained C4 cycles, so \(A_i=44(2/3)+2/3=30\).

Its G-edge count is exactly
\[
r_i=(2m-4)+0+2=186+2=188:
\]
there are \(2m-4=186\) G edges from v to Q-v, no Q-R cross G edges, and two G diagonals between p and R_j-p. Hence
\[
\boxed{K_i=\frac{95-188/3}{30}=\frac{97}{90}>1.}
\]
The four retained S_i channels cannot create I outputs: each S_i has only one F edge to the core, whereas an I move needs two F reconnection edges to a borrowed pair. The exact triangle degree, counting root v borrowing a Q pair, either other triangle root borrowing one of the two endpoint Q pairs, and all three roots borrowing p, is
\[
D=4\cdot94+8+6=390,\qquad W_I=390/360=13/12.
\]
Thus every one of the \(45\cdot8\) formal inverse rows is qualified, and no other I inverse type exists. Old one-odd S/C/P and modern A/P/B rows have too few odd cycles; F-connectedness excludes independent-component extension. This verifies the exact column load above.

Here
\[
h_0=\frac2{189},\qquad
1-\frac1{K_i}=\frac7{97}>\frac2{189},
\]
so every actual inverse row can afford the full reduction \(\sigma_s=h_0\). Scaling only its edges entering these 189 targets by \(1-h_0=187/189\) leaves each old-I row with at least
\[
(1-h_0)K_i=\frac{187}{189}\frac{97}{90}>1.
\]
Each target's old-I load falls from 1 to \(187/189\), leaving exactly \(2/189\) capacity. Send \(1/189\) from each of the two zero-domino orientation rows to every root target. Every new column is filled exactly to one; both new source rows have total one. No old-I row is lost. The same rule is applied to the union of all \(2^{45}\) actual C4 direction assignments and all 16 satellite direction assignments. These visible directed identities separate the target groups. A shared old row is reduced by at most the single fraction \(h_0\) of its full mass, so its cost is at most \(h_0W_I\) across the entire union, not one such budget per group.

The structural gate (31.6) is sharp here:
\[
\kappa_R=\frac{97}{90},\quad
\sigma_R=\frac2{189},\quad
\mathcal A_Q
=45\cdot\frac{(2/189)(189\cdot4)}{2\cdot3\cdot30}
=\boxed{2}.
\]
But ROUND30's condition (30.5) fails:
\[
m(q-3)=95
<
2q-10+\frac{11}{2}(q-1)\Phi
=-2+\frac{11}{2}\cdot3\cdot30
=493.
\]
This is a genuine unbounded multi-even-cycle family crossing the old (30.5) sufficient condition. It does not establish source-domain novelty beyond ROUND27: in this family ROUND27's exact row condition also holds because every affected row has \(W_I\ge97/90\) and the total collision loss is at most \(h_0W_I\).

## 6. Evidence comparison and first remaining obligation

Strict analytic:
- the source-row budget \(\sigma_s=\min(h_0,1-1/W_I(s))\) and simultaneous group allocation;
- the per-R actual inverse mass \(T_R\), row lower bound \(\kappa_R\), and weighted structural gate (31.6);

Explicit-family claims independently re-audited in ROUND35:
- the explicit unbounded 45-C4 family with \(C_Q=0\), all old-I columns saturated, \(K_i=97/90<3/2\), and a full row-safe rerouting;
- the fact that this family violates ROUND30's (30.5) condition but satisfies (31.6).

Comparison:
- ROUND30's (30.5) is genuinely weakened for the explicit family;
- the explicit family is also covered by ROUND27's exact row condition, so no source-domain expansion beyond ROUND27 is claimed;
- ROUND30 versus ROUND27 on successful groups remains undetermined as corrected in §2.1.

Not proved:
- that (31.6) holds for every multi-E deficient group;
- that every deficient group failing (31.6) can be repaired from actual row surplus or alternate positive targets;
- universal preservation of all boundary I rows;
- k=3 shared short-cycle columns and the arbitrary-n Narayanan inequality.

No finite graph-order enumeration was used. No Lean, Lake, or CI was run.

## 7. Round-32 continuation

ROUND32 replaces ROUND31's uniform per-row edge truncation by a max-flow allocation on **actual collision edges**. Row s has budget \(W_I(s)-1\), row-to-group capacity is the true collision mass \(B_{sg}\), and group demand is \((2-C_g)_+\). The exact cut criterion is
\[
\sum_{g\in X}(2-C_g)_+
\le\sum_s\min\left(W_I(s)-1,\sum_{g\in X}B_{sg}\right).
\]
An unbounded family with \(Q=C_{4b-5}\), b C4 cycles, \(m=2b-2\), and four bridge-attached odd cycles satisfies this cut exactly with ample slack. Each old I row has \(W_I=1+1/(4b)\) and exactly two true collision edges of total mass \(B_s=1/(4b)=W_I-1\). ROUND31's uniform truncation releases less than one unit over the group, below demand two; collision-edge targeting releases the needed two while keeping all rows valid.

The family is not beyond ROUND27's exact row test. The first remaining task is a genuine ROUND27-failing but shared-cut-feasible source family, or a proof none exists. Full details: [NARAYANAN_01_ROUND32.md](NARAYANAN_01_ROUND32.md).


## 8. Historical ROUND33 withdrawal revoked by ROUND34

ROUND33's withdrawal of §5 as an inadmissible source was based on an incorrect graph-wide reading of ROUND25. The selected source cover contains no 3-cycle or 2-cycle, its five odd supports are induced cycles of length at least five, and F is connected. The complete F-join creates ambient triangles, which ROUND25 permits. The withdrawal is therefore revoked. The extra ambient-triangle-free restriction applies only to ROUND33's conditional lemma; it is not an assumption of this family or of ROUND25.

The inverse qualifications and row-safe allocation in §5 are the actual claims requiring mathematical verification; ambient triangles are not a reason to discard them. The ROUND32 continuation must likewise be checked through its displayed identities and shared-row budgets, not through the withdrawn admissibility objection.
