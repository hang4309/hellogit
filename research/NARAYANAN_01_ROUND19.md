# Narayanan round 19: multi-fiber D transport criterion and the surviving V-column obstruction

Date: 2026-12-02 (UTC+8). Research branch only. The arbitrary-n symmetric 0/1 Narayanan inequality remains open. No Lean/Lake/CI run, no main/CRIM/PR #5 change, no issue comment, and no external contact.

## 1. Remote baseline

Round-19 started from verified HEAD
`0f7e0133a2717c3a58a80174fd2f2ebacdf4f550`.
HANDOFF, ROUND18, the round-9 T2 rule, and issues #20/#21 were read.
Both issues remain open; no newer relevant issue was returned. PR #5
remains open, Draft, and unmerged.

## 2. Multi-fiber D-row transport: a structural sufficient condition

Consider any collection of K5 fibers \((S,R)\), with \(|S|=5\),
\(|R|=e\) even, and a local D source row specified by root \(v\in S\),
a fixed matching
\[
M=\{\{x,y\},\{a,b\},\{c,d\}\},
\]
where the first pair is the removed R pair and the other two are the
fixed S-pairs on \(S\setminus\{v\}\). Suppose one endpoint y of the
removed pair is F-adjacent to all four vertices of \(S\setminus\{v\}\).
Then the forward P definition allows releasing x and forming either
triangle \(\{y,a,b\}\) or \(\{y,c,d\}\), in either direction. It does
not require x to be adjacent to the triangle vertices. Thus every
fixed D row has four distinct legal P outputs, regardless of the
other endpoint's cross-edge status.

For one such target t, let A be its mixed triangle and B its long
\((e-1)\)-cycle. Set
\[
d_A=|N_F(x)\cap A|,\quad d_B=|N_F(x)\cap B|,
\quad c_A=\#\{uv\in E(A):x u,x v\in E(F)\},
\]
and define \(c_B\) analogously on B. Always \(d_A\le3\),
\(c_A\le3\), and \(c_B\le d_B\), since the edges of B induced by
\(N_F(x)\cap B\) form a subgraph of a cycle. There are at most three
P inverse pairings, one is the selected D row, so at most two external
P inverses. The exact inverse-slot formulas therefore give
\[
m_{\rm ext}(t)
\le 2d_A d_B+c_A+c_B+2
\le 7d_B+5.
\]
The external S inverse signature is \((e+3)\)-odd + one 2-cycle,
not a local V/D I-ancestor signature. An external C inverse has
\((e-1)\)-odd + 4-cycle + one 2-cycle; an external P inverse has
\((e-1)\)-odd + three 2-cycles. The C/P rows are subject to the
round-9 old-I-to-S whole-row rule: if selected, their old C/P edge is
removed; if not selected, their old edge has not been T2-amplified.
No such source can also be an S inverse identity for the same target,
because the odd-cycle/even-skeleton signatures differ. The recorded
round-9 execution applied the old-I-to-S transfer of §3.2; §3.1 is a
general residual-flow lemma, not an additional applied row replacement.

The count gives an **old S/C/P-only** bound, provided every counted old source is either unselected by the recorded T2 whole-row transfer (so its edge is not amplified) or selected (so its old C/P edge is removed):
\[
h_{\rm old}(t)\le\frac{7d_B+5}{7e-1}.
\]
Thus \(4(7d_B+5)\le7e-1\) bounds this old-only part by \(1/4\). It does **not** by itself bound the full external current occupation: modern A/P/B rows and cross-fiber rows must be counted separately in the actual ledger. The multi-fiber theorem below assumes the full external current load directly.

For a union Z of complete D rows across multiple fibers, suppose:
1. every row has a common retained endpoint y adjacent in F to all
   four S-pair vertices, giving four distinct P outputs within that row (not necessarily private across rows);
2. every used target satisfies \(4(7d_B+5)\le7e-1\);
3. each target has at most three P inverse rows in Z (the exact
   three-pairing bound);
4. the **full actual current external load** on every used target, from all outside rows including old V, all other old S/C/P rows, modern A/P/B and cross-fiber sources, is at most \(1/4\); no target or outside row is double-booked. The local degree estimate in §2 is only a sub-bound for old S/C/P under its stated T2 condition and does not establish this full-load hypothesis by itself.

Assign \(1/4\) to the four P outputs of each selected row. Selected
load per target is at most \(3/4\); external load is at most \(1/4\).
This is a common full-row flow across the union, not separate
per-fiber matchings. It is a genuine graph-structural sufficient
criterion because the retained-endpoint condition and \(d_B\) are
read directly from F. It is not a theorem for arbitrary K5 fibers.

## 3. The V-ancestor problem: why the D criterion does not finish the K5 pool

A local V column has an old I-inverse family of type
\[
(e-1)\text{-odd}+C_4+\text{one 2-cycle}.
\]
Such a source can also have a C output into a mixed P target by
inserting the singleton root into an edge of the mixed triangle.
Thus the C and D/P families can share the same mixed target. The
correct combined inverse count is not “three P slots plus a separate
C budget”: it is
\[
d_{C\cup P}(t)=c_A+c_B+d_P^{\rm ext}(t),
\qquad d_P^{\rm ext}(t)\le2
\]
after excluding the selected D predecessor. The C and P identities
must be counted once in this same target ledger. The bound above
includes both in \(7d_B+5\) when they remain external; if a C/P old-I
row was selected by the round-9 whole-row T2 transfer, its old edge
has been removed and it is not an external current edge.

However, moving the D rows does not itself remove the I edges of
qualified V ancestors from the 30 local V columns. Those rows may
have been moved by T2 already; otherwise their actual current I
weights remain and must be charged to the same 45-column K5 budget.
For the round-5 I normalization, the V source retains an old 4-cycle in its even skeleton. Thus
\[
\Phi=\frac23+\frac{e}{2(e-1)}=\frac{7e-4}{6(e-1)},
\qquad
w_I=\frac1{4(e-1)\Phi}=\frac3{2(7e-4)}.
\]
Round-8 non-I priority can only decrease this I edge. Let \(N_V^{\rm surv}\) be the number of original-\(\Gamma\)-qualified V I-ancestor identities whose I edge to a local V column survives the actual round-9 whole-row transfer. Then
\[
H_V\le \frac{3N_V^{\rm surv}}{2(7e-4)}.
\]
A sufficient count condition for local K5 completion is
\[
\boxed{N_V^{\rm surv}\le\frac{2(7e-4)}3}
\]
(or a sharper direct bound on their actual total current weight).
This is a concrete, checkable ledger condition, not a consequence of
the D-target estimate. No general proof of it has been obtained for
arbitrary high-z K5 fibers.

This identifies the first genuine obstruction in the proposed
multi-fiber extension: qualified V I-ancestors with insufficient
round-9 S-transfer budget may survive on local V columns, while their
C outputs also compete for mixed P targets. Their C/P edges and their
local V I edges must be treated in one global current table; one may
not separately reserve the P-target capacity for D and the V-column
capacity for V.

For the special round-14 Hamilton-path carrier, ROUND26 / ROUND18 §4.1 now proves that both possible V I-inverse types fail original \(\Gamma\ge1\). Hence \(N_V^{\rm surv}=0\) for this carrier, and the round-18 \(e\ge18\) local-completion conclusion is restored as a strict result for this carrier. This does not imply \(N_V^{\rm surv}=0\) for arbitrary high-z K5 fibers; the general multi-fiber condition remains.

## 4. A precise combined sufficient theorem

For a selected union of K5 fibers, the following is now proved:
- the four-P-output and \(d_B\) conditions of §2 hold for every
  selected D row;
- the exact external current occupation on each used P target is
  at most \(1/4\), including every old C/P/S identity and every
  modern/cross-fiber source;
- \(N_V^{\rm surv}\le2(7e-4)/3\) per fiber (or the sum of surviving V I
  weights is at most one);
- all local D columns are covered by the selected D rows, and no
  other old D I edge remains.

Then the D rows move by the \(1/4\) common flow, the residual
occupation of the local 45 K5 columns is at most one, and the
established K5 fractional Hall theorem completes all 44 P/B rows.

This is a useful sufficient structural criterion for multi-fiber
collections. It does not yet establish a new unconditional graph
class beyond the already solved round-14 carrier, because the V
survivor condition has not been derived from a broad graph hypothesis.

## 5. Pivot: the first unresolved multi-odd negative layer

The one-odd source domain in the round-5 S/C/P theorem is not the
whole negative side of the sign identity. The next odd-support layer
has three odd cycles:
\[
Q_1\sqcup Q_2\sqcup Q_3\sqcup E\sqcup M
\]
with total support odd. A first positive target can be obtained by
applying the existing I operation to one odd cycle and one 2-cycle,
leaving two odd cycles and replacing that odd-cycle-plus-2-cycle
pair by a singleton root plus an even cycle. This creates a
T2-plus-even-skeleton target.

The old two-odd inverse formula \(D_*(a,b)\) does not by itself
control this target: it has an additional retained odd cycle, and
inverse identities can choose which of the three odd cycles was
consumed by I. The next reusable proof obligation is to derive the
complete inverse taxonomy with all three choices and all retained
even skeletons, then obtain a shared column denominator that includes
the existing one-odd S/C/P traffic. Until that is done, no new
three-odd source row is claimed covered.

A second route is nonempty residual paths. The current one-odd
joint-Hall manuscript assumes empty residual path; the \(K_4\)+bridge+
triangle benchmark contains a nonempty residual-path competitor and
remains open. No finite graph-order sweep was used to infer either
extension.

## 6. Evidence status and next obligation

Strict analytic results:
- forward P legality needs no root-to-triangle adjacency;
- the \(7d_B+5\) external inverse bound follows from the exact
  S/C/P inverse formulas;
- \(4(7d_B+5)\le7e-1\) gives external load at most \(1/4\), under
  the stated current-row/T2 and modern-spectrum exclusions;
- four P outputs per fixed D row give the common \(1/4\) transport
  across multiple fibers when each target has at most three selected
  P inverses;
- the corrected V survivor ledger \(H_V\le3N_V^{\rm surv}/[2(7e-4)]\) is a strict
  bound, and \(N_V^{\rm surv}\le2(7e-4)/3\) is sufficient for the local
  K5 completion.

Conditional:
- the multi-fiber K5 theorem requires the retained-endpoint,
  \(d_B\), external-spectrum, no-double-booking, and V-survivor
  hypotheses. It is not an arbitrary high-z K5 theorem.

Not proved:
- a broad graph condition forcing the corrected V-survivor capacity condition for arbitrary high-z K5 fibers;
- compatibility of V C-outputs and D P-outputs when their shared
  inverse load exceeds the \(1/4\) budget;
- a complete three-odd-layer inverse taxonomy/flow;
- the nonempty-residual-path benchmark;
- the arbitrary-n Narayanan inequality.

No Lean, Lake, or CI was run. No new result was formalized.