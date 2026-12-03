# Narayanan round 32: collision-edge budget flow and an unbounded family beyond ROUND31's uniform truncation

Date: 2026-12-03 (UTC+8). Every write in this round explicitly targets `narayanan-01-20261201`. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 write, no issue comment, and no external contact.

## 1. Remote baseline, issue audit, and protected refs

Starting research HEAD was verified as `465fc31d5da59b2bebf81748bf6d5bf9db814cf8`. Read HANDOFF, ROUND31, ROUND30, ROUND27, ROUND21 and the ROUND25 exact inverse test. Issues #20–#25 were fetched directly, including full bodies and all comment pages; all six remain open with zero comments. Issue #26 does not exist. No new comment or appended audit material was present. PR #5 remains open, Draft, unmerged. main was read-only checked at `f82d7321cad795548e12c22adcfe503092250e91`. CRIM untouched. All writes explicitly name the research branch. No reset, force-push, ref update, PR edit, issue comment/closure, or external contact.

## 2. General collision-edge budget flow

Let \(\mathcal G\) be a family of pairwise target-disjoint zero-domino groups. For a group g, let its two orientation source rows each have demand one, and let its target columns be \(t_{g,v}\). Put
\[
C_g=\sum_v(1-H_I(t_{g,v})),\qquad d_g=(2-C_g)_+.
\]
Only groups with \(d_g>0\) need old-I reduction.

For each qualified old-I source row s, let \(W_s=W_I(s)\ge1\), and let its row surplus be
\[
a_s=W_s-1.
\]
For each group g define the **actual collision-edge mass**
\[
B_{sg}=\sum_{v}\sum_{\substack{e:s\to t_{g,v}\\ e\text{ is a genuine zero-domino inverse collision}}}w(e).
\]
This counts only actual qualified old-I edges entering columns of g that also have a valid zero-domino inverse. Set \(B_s(X)=\sum_{g\in X}B_{sg}\).

Construct a capacitated network:
- source to each old-I row s, capacity \(a_s\);
- row s to group g, capacity \(B_{sg}\);
- group g to sink, demand \(d_g\).

A flow saturating every group demand exists if and only if, for every subset \(X\subseteq\mathcal G\),
\[
\boxed{
\sum_{g\in X}d_g
\le
\sum_s\min\{a_s,B_s(X)\}.
}
\tag{32.1}
\]
This is the exact max-flow/min-cut condition: in a cut associated with X, each row contributes the smaller of its source-row budget and its total collision-edge capacity into X.

Given such a flow \(f_{sg}\), distribute \(f_{sg}\) over the actual collision edges from s into g, never reducing an edge by more than its weight. Let \(a_{g,v}\) be the total reduction at target \(t_{g,v}\). Then
\[
\sum_v a_{g,v}=\sum_s f_{sg}\ge d_g.
\]
The residual group capacity is
\[
\sum_v\bigl(1-H_I(t_{g,v})+a_{g,v}\bigr)
=C_g+\sum_v a_{g,v}\ge2.
\]
Send
\[
x_{g,v}=
\frac{1-H_I(t_{g,v})+a_{g,v}}
{\sum_u(1-H_I(t_{g,u})+a_{g,u})}
\]
from each of the two orientation rows. Each new source row has total one, and the combined new load at a column is at most its residual capacity.

For every old-I row s, the total removed mass is at most
\[
\sum_g f_{sg}\le a_s=W_s-1,
\]
so its remaining row mass is at least one. Successful groups \(C_g\ge2\) have \(d_g=0\) and need no old-I reduction.

Different zero-domino groups have disjoint target columns by recovery of the singleton, all domino endpoints, retained directed cycles, and the canonical selected-cycle rule. A source row can be shared across groups, but its budget is shared only once in the network. It can enter only groups with the same target domino count m, since an I inverse restores one borrowed pair to the target's \(m-1\) dominoes.

Condition (32.1) is a concrete row-budgeted collision-flow criterion. It is not automatic for arbitrary groups; the next section supplies an unbounded family where the cut can be evaluated exactly.

## 3. b-C4 complete-F-join construction: source admissibility restored

**ROUND35 re-audit:** the source-domain withdrawal is revoked, and the actual inverse identities, triangle-channel degree, qualification, exact two-edge collision support and simultaneous cuts below have been independently rechecked. The statement includes both actual directions of each induced C4 and both directions of every retained odd cycle; their visible directed identities distinguish the groups. See [ROUND35](NARAYANAN_01_ROUND35.md).

Fix any integer \(b\ge4\), and put
\[
m=2b-2,\qquad N=2m-1=4b-5.
\]
Construct:
- \(F[Q]=C_N\), an induced chordless odd cycle;
- \(b\) vertex-disjoint induced C4 cycles \(R_1,\ldots,R_b\);
- four further vertex-disjoint induced odd cycles \(S_1,\ldots,S_4\), with arbitrary odd lengths at least five.

Make every Q-to-R_j cross pair an F-edge (complete F-join). Each S_i has exactly one F bridge to the core \(Q\cup\bigcup_jR_j\), no F edges to the other S_h, and all its other cross pairs to the core / other S_h are G-edges. Choose the fixed vertex order so Q is the lexicographically least odd-cycle support. F is connected. The family is unbounded both as b grows and as the S_i lengths grow.

Fix one directed-orientation assignment of the b C4s. Its zero-domino group has two Q-orientation source rows and N targets \(t_v\).

### 3.1 Every old-I target column is exactly saturated

For every root v and every R_j, all four indexed directed three-edge arcs are legal, so \(b_{R_j}(v)=4\). Here
\[
\Phi(E)=b\cdot\frac23=\frac{2b}{3}.
\]
A fixed R_j contributes four arcs times two old-triangle orientations, i.e. eight inverse identities, each of weight
\[
w=\frac1{4\cdot3\cdot(2b/3)}=\frac1{8b}.
\]
Thus R_j contributes \(8w=1/b\) to each target column. Summing over b cycles gives
\[
\boxed{H_I(t_v)=1,\quad C_g=0,\quad d_g=2.}
\]
All these inverse identities are genuine ROUND21 rows; the exact row calculation is below. No other I inverse type exists because the target's only even cycles are the b actual C4s. Old one-odd S/C/P and modern A/P/B outputs have at most two odd cycles, while the target has four retained odd cycles; F-connectedness excludes independent-component extension.

### 3.2 Exact old-I source row mass

Fix one inverse source row s: it has an old triangle \(T=\{v,a,b'\}\), where \(a,b'\) are the two vertices of \(R_j\setminus p\), with p an adjacent pair in R_j; it has m matching pairs (p plus the \(m-1\) dominoes of Q-v), and b-1 retained C4s. Its channel normalization is
\[
A=\frac{2(b-1)}3+\frac23=\frac{2b}{3},
\]
so every I edge in this row has weight \(w=1/(8b)\).

The exact I output count from the triangle channel is:
- root v, borrowing any of the \(m-1\) Q-dominoes: both cross-pairings are legal because a,b' are F-joined to all of Q; two orientations per pairing, giving \(4(m-1)\);
- either root a or b', borrowing one of the two distinct endpoint dominoes of the Q-v path (the domino containing one of v's two Q-neighbors): one cross-pairing and two orientations, giving \(2\) per endpoint domino per root, hence \(8\) total;
- borrowing p itself: each of the three triangle roots has exactly one legal cross-pairing in the C4 / Q-R F-join configuration, with two orientations, giving \(6\).

No other Q-v domino can be used from root a or b', because v is F-adjacent in Q only to its two Q-neighbors, which lie in two distinct endpoint dominoes. The four S_i channels produce no I outputs: each S_i has only one F bridge to the matching support, whereas an I move requires two F reconnection edges from the operated odd cycle to the borrowed pair.

Therefore
\[
\boxed{
W_I(s)=\frac{4(m-1)+8+6}{8b}
=\frac{4m+10}{8b}
=1+\frac1{4b}.
}
\tag{32.2}
\]
The ROUND21 row lower bound from the operated triangle is exactly
\[
r_i=e_G(T,V(M))=(2m-4)+2=2m-2,
\quad A=\frac{2b}{3},
\]
so
\[
\boxed{
K_i=\frac{m-(2m-2)/3}{2b/3}
=\frac{m+2}{2b}=1.
}
\tag{32.3}
\]
Thus the row is just qualified by its triangle channel, while its actual total I row mass has surplus
\[
\boxed{W_I(s)-1=\frac1{4b}.}
\]

### 3.3 Exactly two collision edges per old-I row

The only outputs of s entering a zero-domino group whose selected cycle is Q are the two outputs obtained by:
- using root v of the old triangle;
- borrowing p in R_j.

The C4 supplies one legal cross-pairing and two orientations of the newly created R_j, giving two distinct outputs. They enter two distinct zero-domino target groups whose directed R_j orientation is opposite; each edge has weight \(w=1/(8b)\).

All other I outputs fail the exact selected-induced-cycle inverse test:
- root v borrowing a Q-domino leaves both endpoints of p in the recovered support and v is F-adjacent to both, while one of v's two Q-neighbors remains because those neighbors lie in distinct Q-v dominoes; the recovered support is not an induced cycle;
- root a or b' has F-neighbors to all remaining Q vertices under the complete F-join, so its recovered support cannot be an induced cycle, whether it borrows p or a Q-domino.

Hence the true collision-edge mass of s across all groups is exactly
\[
\boxed{B_s=2w=\frac1{4b}=W_I(s)-1.}
\tag{32.4}
\]
For a fixed group g, \(B_{sg}=w\) for rows whose R_j orientation is the one specified by g, and zero otherwise. Each row is incident to exactly two groups, differing only by reversal of the newly created R_j.

### 3.4 Exact common-cut verification and simultaneous flow

For every group g, there are N target columns, each with total collision mass one. Therefore
\[
\sum_sB_{sg}=N.
\]
For every row s, \(B_s= a_s=W_I(s)-1\), so for every group subset X,
\[
\min(a_s,B_s(X))=B_s(X).
\]
Consequently
\[
\sum_s\min(a_s,B_s(X))
=\sum_sB_s(X)
=\sum_{g\in X}\sum_sB_{sg}
=N|X|
\ge2|X|
=\sum_{g\in X}d_g.
\]
Thus every cut (32.1) holds, simultaneously for all orientation groups.

An explicit saturating flow is
\[
f_{sg}=h_0B_{sg},\qquad h_0=\frac2N.
\]
For each group, \(\sum_sf_{sg}=h_0N=2=d_g\). For each old-I row,
\[
\sum_gf_{sg}=h_0B_s
=\frac2N\cdot\frac1{4b}
<\frac1{4b}=a_s.
\]
Distribute each \(f_{sg}\) proportionally over that row's actual collision edges into g. This removes fraction h_0 of each collision edge. Every target column loses exactly h_0 of its old load one, leaving \(1-h_0\); the two Q-orientation rows each send \(1/N\) to every root target, adding \(2/N=h_0\). Every target column ends at load one, every old-I row remains strictly above one, and every zero-domino row has mass one.

This is a strict unbounded joint matching construction for the stated family.

## 4. Why this exceeds ROUND31's uniform per-edge truncation but not ROUND27

### 4.1 ROUND31 uniform truncation fails on this family

ROUND31 uses
\[
\sigma_s=\min\left(h_0,1-\frac1{W_I(s)}\right).
\]
By (32.2),
\[
1-\frac1{W_I(s)}=\frac1{4b+1}.
\]
Since \(h_0=2/(4b-5)\),
\[
\sigma_s=\frac1{4b+1}<h_0.
\]
If this fraction is applied uniformly to every old-I edge, each target column releases only \(\sigma_s\) from its unit old-I load. The aggregate release over N roots is
\[
N\sigma_s=\frac{4b-5}{4b+1}<1<2,
\]
so ROUND31's uniform per-edge truncation cannot supply the group demand two.

The collision-edge budget flow instead reduces only the two genuine collision edges per row, by fraction h_0. Its row loss is
\[
h_0B_s=\frac2{4b-5}\cdot\frac1{4b}
<\frac1{4b}=W_I(s)-1.
\]
The other old-I edges are untouched. Thus the new targeted allocation strictly improves on ROUND31's uniform truncation for this unbounded family.

### 4.2 ROUND27 already covers this family

This is **not** a counterexample to ROUND27. ROUND27's exact target-local rule scales the genuine collision columns by h_0. In this family every old-I edge entering the group targets is a genuine collision edge, and each row loses exactly \(h_0B_s\), which is below its surplus. Thus the ROUND27 exact row condition holds. The new contribution is the explicit row-to-group common-cut formulation and its simultaneous multi-group realization, not a source-domain expansion beyond ROUND27.

## 5. Original-domain obligation was not closed by ROUND33

ROUND33 does not exclude a qualified old row that fails ROUND27's exact row test. Its surplus proof assumes an additional local ban on matching triangles \(x-a-b-x\); that ban forces \(K_k=0\), so its qualified-row consequence is vacuous. ROUND25 itself only forbids selected triangle cycles in the zero-domino source cover.

The §3 C4 family is admissible, and ROUND35 independently rechecks its displayed identity and shared-cut calculation. It is already covered by ROUND27. It is not the requested separation. The remaining task after ROUND34 is to find a genuine ROUND27-failing row and determine whether shared collision-edge deletion or a broader legal replacement can handle all its actual columns. The pure deletion network (32.1) cannot spend more than \(W_s-1\) from a shared old row. If \(W_s=1\), it has no deletion budget even when it has positive collision mass. A replacement that increases other legal edges is a different network and must verify its increased columns separately. See [ROUND35](NARAYANAN_01_ROUND35.md).

## 6. Evidence status

Strict analytic:
- the exact row-budgeted collision-flow network and its min-cut criterion (32.1).

Explicit family claims independently re-audited in ROUND35:
- the unbounded \(b\ge4,\ m=2b-2\) C_{2m-1} plus b C4 family;
- exact old-I column saturation, row mass \(W_I=1+1/(4b)\), qualification \(K_i=1\), and collision mass \(B_s=W_I-1\);
- exact simultaneous group-cut verification and explicit flow;
- strict failure of ROUND31's uniform per-edge truncation and success of collision-targeted reduction.

Comparison:
- this family is not beyond ROUND27's exact row test; no source-domain expansion beyond ROUND27 is claimed.

Still open:
- a true ROUND27-failing but (32.1)-feasible source family;
- a general legal replacement theorem when the deletion-only cut fails;
- k=3 shared short-cycle columns and the arbitrary-n Narayanan inequality.

Refuted by ROUND35:
- universal feasibility of (32.1): its K4 family has group demand two and zero total incident surplus;
- the universal ROUND27 local row condition: the same family has \(W_I=K_5=1,\ B_s>0\). Its successful repair increases other legal edges; it does not make (32.1) feasible.

No finite graph-order enumeration was used. No Lean, Lake, or CI was run.

## 7. Historical ROUND33 withdrawal revoked by ROUND34

The explicit \(Q=C_{4b-5}\) plus b C4 complete-F-join family in §3 is admissible under ROUND25's original source-cover hypotheses. Ambient F-triangles do not violate the ban on selected 3-cycles. ROUND33's withdrawal of the family as inadmissible is revoked.

ROUND35 additionally rechecks the all-orientation inverse counts, exact collision support and shared-row flow in §3. Its calculation confirms \(r_i=(2m-4)+2\), \(D=4(m-1)+8+6\), \(K_i=1\), and \(B_s=2w=W_I-1\). This is the mathematical basis for restoring the example as a coverage witness; admissibility alone was not used as certification.
