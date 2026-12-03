# Narayanan round 30: one-even-cycle deficient groups and multi-even-cycle extension

Date: 2026-12-02 (UTC+8). Every write in this round explicitly targets `narayanan-01-20261201`. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 write, no issue comment, and no external contact.

## 1. Remote baseline and read-only protection

Starting research HEAD was verified as
`16b906bc52176cb0643e7bd39935ce78c41ce07e`.
Read HANDOFF, ROUND29, ROUND28, ROUND27, ROUND25, ROUND21 and the ROUND29 inverse-slot calculation. main was read-only checked at `f82d7321cad795548e12c22adcfe503092250e91`. PR #5 was read-only checked: open, Draft, unmerged, base still main. Issues #20–#25 were read directly; all remain open with zero comments. Issue #26 does not exist. No main ref update, reset, force-push, PR edit, issue comment, or external contact occurred.

## 2. One-even-cycle deficient-group calculation

Fix a ROUND25 zero-domino group with:
- selected induced chordless odd cycle \(Q\) of length \(2m-1\), where \(m\ge8\);
- exactly one retained directed even cycle \(R\), of arbitrary even length \(q\ge4\);
- the remaining odd cycles retained and unchanged;
- no old 2-cycles, no triangles, empty residual path, and connected F.

For each root \(v\in Q\), let \(t_v\) be the zero-domino target. Write
\[
\beta_R(v)=q-b_R(v),
\quad
c_v=1-H_I(t_v).
\]
Since \(\Phi(\{R\})=q/[2(q-1)]\), ROUND29's indexed-arc formula gives
\[
H_I(t_v)\le b_R(v)/q,
\qquad c_v\ge\beta_R(v)/q.
\]
If the actual aggregate group residual is below two,
\[
\sum_{v\in Q}c_v<2,
\]
then
\[
\sum_{v\in Q}\beta_R(v)<2q.
\]

For each fixed root v, every G-cross-neighbor r_j in R blocks the indexed three-edge arc beginning at r_j. Different neighbors r_j give different starting indices for this fixed v. Thus
\[
|N_G(v)\cap R|\le\beta_R(v).
\]
Summing over v,
\[
\boxed{e_G(Q,R)\le\sum_v\beta_R(v)\le2q-1.}
\tag{30.1}
\]
The distinctness is within each fixed root v; the sum over v counts root-neighbor incidences, so no false global distinctness of arcs is assumed.

## 3. Exhaustive I inverse identity and its old-row qualification

A current I inverse into \(t_v\) must use R as its newly created even cycle, since it is the only even cycle in the target. It chooses one indexed three-edge arc \((r_j,r_{j+3})\) whose endpoints are F-neighbors of v; its middle pair
\[
p=\{r_{j+1},r_{j+2}\}
\]
is the borrowed old 2-cycle. The old odd cycle is
\[
Q'=\{v\}\cup(R\setminus p),
\]
of length \(q-1\), and the old matching consists of p plus the \(m-1\) dominoes on \(Q-v\), hence has m pairs. Its old even skeleton is empty. The other \(k-1\) odd cycles are exactly those retained in the target. This reconstructs every I inverse; no alternate new-even-cycle identity exists.

For the ROUND21 operated channel \(Q'\), its G-edge count to the old matching endpoints is bounded by three disjoint types:

1. **Within Q:** since \(F[Q]\) is an induced \(C_{2m-1}\), v has exactly two F-neighbors in \(Q-v\), hence
   \[
   e_G(v,Q-v)=2m-4.
   \]
2. **Across Q and R:** all such edges used by \(Q'\) to the old matching are a subset of \(E_G(Q,R)\), bounded by \(2q-1\) from (30.1).
3. **Within R across p and \(R\setminus p\):** there are \(2(q-2)=2q-4\) cross pairs, among which at least two specified boundary pairs are F-edges: the two cycle edges joining p to the two ends of the complementary R-path. Any additional F-chords between p and \(R\setminus p\) only decrease the G-edge count. No inducedness assumption on R is used. Thus at most \(2q-6\) are G-edges. This also holds for q=4: the two remaining vertices give two G cross-pairs.

Therefore
\[
\boxed{r_i\le(2m-4)+(2q-1)+(2q-6)=2m+4q-11.}
\tag{30.2}
\]
The old operated odd cycle has \(L=q-1\), old E is empty, and
\[
A_i=\frac{L+1}{2L}=\frac{q}{2(q-1)}.
\]
The ROUND21 row lower-bound contribution of this one channel is consequently
\[
\boxed{
K_i\ge
\frac{2(q-3)m-8q+22}{q}
=2m-8+\frac{22-6m}{q}.
}
\tag{30.3}
\]
For m>=8, \(22-6m<0\), so the right side is minimized over even q>=4 at q=4:
\[
K_i\ge\frac{m-5}{2}\ge\frac32.
\]
Thus every admitted old I row that actually enters a deficient one-R group has \(K_k\ge K_i\ge3/2\), regardless of its other odd-cycle channels. This is a genuine original ROUND21 qualification and full-row certificate.

## 4. Hybrid group allocation: successful groups keep all old I edges; deficient groups scale only their columns

Let
\[
C_Q=\sum_{v\in Q}(1-H_I(t_v)),\qquad
h_0=\frac2{2m-1},\qquad
\alpha_m=1-h_0=\frac{2m-3}{2m-1}.
\]
The target groups belonging to distinct zero-domino sources are disjoint by the recovered singleton-plus-domino support, retained directed odd cycles/even cycle, and canonical selected-cycle rule. Old I source rows may be shared between groups; they are never duplicated, and the same multiplier \(\alpha_m\) applies to every deficient group they touch because the matching size is m.

**Case A: successful group, \(C_Q\ge2\).** Put \(c_v=1-H_I(t_v)\), \(x_v=c_v/C_Q\). Send \(x_v\) from each of the two Q-orientation source rows to target \(t_v\). Each source row has total one and the combined new load at t_v is \(2x_v\le c_v\). No old I edge in this group is changed.

**Case B: deficient group, \(C_Q<2\).** Send \(1/(2m-1)\) from each orientation row to each of the \(2m-1\) root targets. Each new column load is exactly \(h_0\). Multiply every old I edge entering any target of this deficient group by \(\alpha_m\). Then
\[
\alpha_m H_I(t_v)+h_0\le\alpha_m+h_0=1.
\]
Any old I row touched by this scaling is an actual I inverse into one of the group's targets, so §3 gives \(K_k\ge3/2\). All its I edges are scaled by at least \(\alpha_m\) (untouched edges retain factor one), hence its remaining row mass is at least
\[
\alpha_m K_k
\ge\frac{2m-3}{2m-1}\cdot\frac32
\ge\frac{13}{15}\cdot\frac32
=\frac{13}{10}>1
\quad(m\ge8).
\]
Old I rows not touching a deficient-group column are unchanged and retain their ROUND21 row mass at least one.

Therefore all zero-domino source pairs in the stated one-R, m>=8 family can be jointly added to the complete qualified ROUND21 I table. Every row has mass at least one, every column has load at most one, and no source row is double-counted. This is a strict unbounded joint Hall theorem for this source domain.

## 5. Comparison with ROUND25/27: source-domain relation unresolved

The touched rows in a **deficient** group \(C_Q<2\) have \(K_k\ge3/2\), so they lie in ROUND25's high-margin I domain for m>=8. This does not settle the comparison for the entire ROUND30 source domain.

For a **successful** group \(C_Q\ge2\), ROUND30 does not reduce any old-I edge, even if a target \(t_v\) is a genuine zero-domino collision target. The \(K_k\ge3/2\) estimate in §3 was derived only from the deficient-group inequality \(C_Q<2\), so it cannot be applied to I rows entering successful groups. ROUND27, by contrast, scales every genuine collision column and needs the exact row condition \(W_I-\ell_{\rm exact}\ge1\).

The current proofs establish neither:
- that every I row retained unchanged by ROUND30 in successful groups necessarily satisfies ROUND27's exact row condition; nor
- an actual qualified source row (or unbounded source family) covered by ROUND30 but not by ROUND27.

Therefore **the existing evidence does not determine whether the two methods cover the same source domain or whether either strictly expands the other**. Do not claim equality or strict inclusion. The proved difference is allocation behavior only: ROUND30 leaves all old-I edges untouched in successful groups and scales only deficient-group columns; ROUND27 scales every true collision column when its source-row condition permits.


## 6. Multi-even-cycle extension with an explicit \(m/\Phi(E)\) condition

The same argument extends conditionally to arbitrary nonempty E, provided the deficit group satisfies an explicit parameter condition.

For each \(R\in E\), let \(q_R=|R|\), and put
\[
\Phi=\Phi(E)=\sum_{R\in E}\frac{q_R}{2(q_R-1)}.
\]
ROUND29 gives
\[
C_Q\ge\sum_{R\in E}
\frac{\sum_{v\in Q}\beta_R(v)}{2(q_R-1)\Phi}
\ge\sum_{R\in E}\frac{e_G(Q,R)}{2(q_R-1)\Phi}.
\]
Thus if \(C_Q<2\), each individual R satisfies
\[
e_G(Q,R)<4(q_R-1)\Phi.
\tag{30.4}
\]

An I inverse chooses one actual target even cycle R. Its old even skeleton is \(E\setminus\{R\}\), so the ROUND21 normalization is
\[
A_i=\Phi(E\setminus\{R\})+\frac{q_R}{2(q_R-1)}=\Phi(E),
\]
not the one-cycle normalization. The old odd cycle is still \(v\cup(R\setminus p)\), length \(q_R-1\), and its old matching has m pairs. Repeating the three-part count gives
\[
r_i\le2m-4+e_G(Q,R)+2q_R-6
<2m+2q_R-10+4(q_R-1)\Phi.
\]
Hence
\[
K_i>
\frac{m(q_R-3)-2q_R+10-4(q_R-1)\Phi}
{(q_R-1)\Phi}.
\]
A sufficient condition for \(K_i\ge3/2\) for every possible new cycle R is therefore
\[
\boxed{
m(q_R-3)\ge
2q_R-10+\frac{11}{2}(q_R-1)\Phi(E)
\quad\text{for every }R\in E.
}
\tag{30.5}
\]
Under (30.5), every old I row entering a deficient group again has \(K_k\ge3/2\), and the same hybrid allocation works for m>=8. Successful groups still use ROUND29's no-reduction aggregate flow. This is a strict conditional unbounded extension to multiple even cycles.

For a single R, the sharper integer bound \(e_G(Q,R)\le2q-1\) yields the unconditional m>=8 result of §§2–4, which is stronger than the conservative specialization of (30.5).

## 7. Evidence comparison and first remaining obligation

Strict analytic:
- the one-R implication \(C_Q<2\Rightarrow e_G(Q,R)\le2q-1\);
- exhaustive I inverse identity for a one-R target;
- the three-part \(r_i\) bound and \(K_i\ge3/2\) for m>=8;
- the hybrid successful/deficient group allocation and row/column proof for one R;
- the multi-E sufficient condition (30.5), including the correct \(A_i=\Phi(E)\) normalization.

Conditional:
- the multi-E hybrid theorem under (30.5) for every target even cycle R;
- all results remain within the ROUND25 zero-domino source family and ROUND21 qualified I layer.

Comparison unresolved:
- deficient-group touched rows lie in ROUND25's high-margin domain;
- successful groups may contain genuine I/zero-domino collision columns, but ROUND30 leaves their I edges unchanged and the deficient-group \(K_k\ge3/2\) proof does not apply there;
- no proof currently shows that ROUND30's successful-group rows all satisfy ROUND27's exact row condition, and no strict counterexample separating the domains has been constructed. Hence equality versus strict inclusion is undetermined.

Not proved:
- for multiple E, a useful general condition weaker than (30.5), or a universal proof that the required \(K_i\) surplus follows from the aggregate deficit;
- a universal group-capacity-two theorem;
- recovery of every aggregate deficit below two without scaling;
- k=3 shared short-cycle columns and the arbitrary-n Narayanan inequality.
No finite graph-order enumeration was used. No Lean, Lake, or CI was run.

## 8. ROUND33 observation requires an extra ambient hypothesis

If the ambient graph F is additionally assumed triangle-free, an I inverse using an actual C4 would restore an old triangle from the singleton root and the complementary adjacent pair. Such an inverse is impossible under that extra assumption. Thus \(b_{C_4}(v)=0\), and a one-even-cycle C4 group is automatically aggregate-successful in that restricted setting.

ROUND25 does not impose ambient triangle-freeness; it excludes triangle cycles only from the selected zero-domino source cover. On its original domain C4 inverse rows are allowed, and the q=4 deficient branch cannot be discarded using the preceding restricted observation. The one-R proof in §§2–4 and its stated qualification conditions remain the actual coverage argument. The ROUND33 wording “ROUND25's triangle-free-F hypothesis” was incorrect and is withdrawn.
