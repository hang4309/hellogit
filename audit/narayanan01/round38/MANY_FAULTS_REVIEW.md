# ROUND38 exploratory review: four deleted joins per K8 block

Status: independent symbolic construction and focused actual-F diagnostic for
the primary author to check. This report is not an independent certification
of the combined ROUND38 manuscript. Starting repository HEAD:
`eabf2d633bbf2084b5e18d83377278a647925631`.

The construction below has a positive proportion of missing joins in every
block. In a named family of actual directed Hamilton pools **every incident
qualified old edge has a cyclic neighbor that is not matching-complete**.
The entire group's normalized direct residual is strictly below two. Thus a
strategy that freezes every such edge fails, even with nonuniform placement
of the two new source units. An explicit legal-I augmentation nevertheless
preserves every original qualified ROUND21 row and admits all ROUND25 rows.

No graph-order search, Lean/Lake/CI run, main-file modification, or remote
mutation is part of this contribution.

## 1. Graph and parameters

For every integer \(t\ge1\), let

\[
m=4t,\qquad B=5t,\qquad N=2m-1=8t-1,\qquad
S=5m+4=20t+4.
\tag{MF.1}
\]

Take an induced \(U=C_N\), with a fixed vertex \(u_0\). Take disjoint
clique blocks \(V_i=K_8\), \(1\le i\le B\), and choose four marked vertices
\(Z_i\subset V_i\) in each block. Join each U vertex to every block vertex,
except for the four edges \(u_0z\), \(z\in Z_i\), in every block. Distinct
blocks have no edges between them. Add four induced C5 satellites, each
attached to \(u_0\) by one bridge. There are no other edges. F is connected,
and

\[
n=N+8B+20=48t+19.
\]

Put the U labels first in the fixed vertex order. Every directed cycle is
an actual cyclic ordering, rotation identified and reversal retained. The
complete original ROUND21 K gate is used; actual degree is not substituted
for qualification. Normalize each qualified complete original I row once,
\(f_{st}=\beta_{st}/W_s\), so \(f_{st}\le\beta_{st}\).

## 2. No new induced long odd support after these deletions

The following proof is stronger than needed: in any number of blocks one
may delete **any** subset of the joins incident to the same \(u_0\), and the
only induced odd cycles of length at least five remain U and the four
satellites. Thus it also supplies the source audit for the one-fault and
positive-fraction one-fault families.

A bridge lies on no cycle. Consider an induced cycle containing a block
vertex, and let r be its number of U vertices.

* If \(r\ge4\), each block vertex sees at least \(r-1\ge3\) U vertices
  on the cycle, contradicting induced cycle degree two.
* If \(r=3\), the U vertices must be \(u_0,a,b\); every block vertex
  on the cycle must miss \(u_0\) and see both a and b. The degree of
  \(u_0\) in the induced cycle forces both edges \(u_0a,u_0b\). With one
  block vertex this is exactly C4. With two or more block vertices, a and b
  have degree at least three. No long induced cycle occurs.
* If \(r=2\), call the U vertices a and b. Each a-to-b segment with block
  interiors lies in one clique, since distinct cliques have no edges between
  them. It has at most two block vertices, or it has a clique chord. But a
  segment \(a-x-y-b\) with two block vertices would require both missing
  joins \(ay\) and \(bx\) to avoid chords. Since all missing joins have U
  endpoint \(u_0\) and \(a\ne b\), this is impossible. Each segment has at
  most one block vertex, so the whole cycle has length at most four.
* If \(r=1\), removing the one U vertex leaves a path wholly inside one
  clique. Three block vertices already give a chord, so the cycle has length
  at most three. If \(r=0\), the cycle is contained in one clique.

With no block vertices, the only induced odd cycles of length at least five
are U and the satellites. This completes the classification, including the
case of several marked vertices in different blocks sharing the same missing
U endpoint; no cross-block C5 is omitted.

Every ROUND25 full cover must use each satellite as its entire C5, since no
cycle crosses its bridge and an odd satellite cannot be covered by even
cycles without 2-cycles. With at least five induced odd cycles, it must use
U as the fifth. U is the canonical lexicographically selected support. The
remaining even cover of each K8 is either one actual C8 or two actual C4s.
Therefore the complete ROUND25 source domain is unchanged:

\[
\#\text{groups}=6300^B2^4,\qquad
\#\text{Hamilton-only groups}=5040^B2^4.
\tag{MF.2}
\]

Here a group fixes all block tours or partitions and all satellite directions,
and contains the two U directions. Its N distinct columns have singleton root
\(v\in U\) and the consecutive matching \(D_v\) of U-v. Distinct groups have
disjoint actual columns by the ROUND25/27 inverse recovery and selector test.

## 3. Exact all-tour Hamilton-pool inverse qualifications and degrees

For an all-Hamilton pool,

\[
\Phi_H=\frac{4B}{7},\qquad w=\frac1{16B}=\frac1{4(S-4)}.
\tag{MF.3}
\]

Choose one actual C8 tour R and an adjacent borrowed pair p. If the two
endpoints of the complementary six-vertex path see the singleton v, closing
that path with v yields two actual old C7 directions. The old matching is
\(D_v\cup\{p\}\), of size m. Its other four odd cycles are the satellites.
Each satellite has at most one F edge to the matching; its original K term
and actual I degree are zero. Defects in other retained blocks do not enter
this row's C-to-M adjacency.

### 3.1 Roots different from \(u_0\)

All eight borrowed pairs and both old directions are structurally legal.
Let

\[
j=|p\cap Z_i|,\qquad e=4-j\in\{2,3,4\}.
\]

Exactly e marked vertices lie in the old C7. Each misses only \(u_0\) in
the matching. The old U vertex v has exactly four matching F neighbors.
Thus

\[
r_C=2m-4+e,\qquad
K=\frac{S-e}{S-4}\ge1.
\tag{MF.4}
\]

For exact degree, let \(q_0\in D_v\) contain \(u_0\), let \(u_*\) be its
other endpoint, and define

\[
\eta=\mathbf1_{\{vu_*\notin F\}},\qquad
\kappa=\#\{z\in Z_i\cap C:\ z\text{ is two steps from v in the actual C7}\}.
\]

There are exactly two such two-step positions, so \(0\le\kappa\le2\).
The complete directed I degree and row mass are

\[
\boxed{D=4(S-e)+2\eta\kappa,\qquad W=Dw.}
\tag{MF.5}
\]

To derive this, before deletions the degree is \(4S\). Only operations
borrowing \(q_0\) can lose an edge. Each missing \(u_0z\) normally removes
one cross pattern at each of the two roots adjacent to z, hence four directed
outputs. If z is two steps from v, one of those two roots has cyclic neighbors
v and z. Its loss is only two directed outputs when \(vu_*\in F\), and zero
when \(vu_*\notin F\): the latter cross pattern was already forbidden by v.
Equivalently the total loss is \(4e-2\eta\kappa\). When two marked vertices
affect the same root, their cross-pattern losses add: both can only connect
to \(u_*\), so neither cross pattern remains. There is no uncounted overlap.

For the consecutive matching \(D_v\), \(\eta=0\) exactly at
\(v=u_0\pm2\); otherwise \(\eta=1\). This statement uses U's cyclic order,
not the block tour. Formula (MF.5) includes every root in the complete old
row, both cross patterns, and both output directions. Reversal has the same
actual output set and the same degree, but remains a separate source row.

### 3.2 Root \(u_0\)

A borrowed pair is usable exactly when the complementary path's two endpoints
are in \(A_i=V_i\setminus Z_i\). In an actual tour written cyclically as
\((r_0,\ldots,r_7)\), its usable blocks are

\[
(r_j,r_{j+1})\quad\text{with}\quad r_{j-1},r_{j+2}\in A_i.
\tag{MF.6}
\]

For a usable pair let \(a=|p\cap Z_i|\in\{0,1,2\}\). All six old block
vertices are matching-complete, since \(u_0\) is not in the matching. Only
the old root misses its a marked borrowed endpoints. Consequently

\[
r_C=2m-4+a,\quad
K=W=\frac{S-a}{S-4}>1,\quad D=4(S-a).
\tag{MF.7}
\]

In particular every **actual usable** Hamilton-pool inverse qualifies for
every actual block tour. Unusable formal slots are not called qualified.

### 3.3 All split-block pools have zero qualified I load

If s blocks are split into C4+C4, then

\[
\Phi=\frac{4B}{7}+\frac{16s}{21},\qquad s\ge1.
\]

For an inverse through length \(a\in\{4,8\}\), deletions only increase its
missing-edge count relative to \(2m-4\). Hence its entire K is at most

\[
\frac{m-(2m-4)/(a-1)}{\Phi}
\le \frac{S}{7\Phi}
=\frac{S}{S-4+16s/3}<1.
\tag{MF.8}
\]

The middle comparison uses \(m>2\), so the numerator increases with a.
This treats inverses through **every** actual retained even cycle, not just
the split block. All original K-qualified ROUND21 rows are therefore protected
while no old load enters any split-block pool.

## 4. A whole group with dense weak-neighbor traffic and direct residual below two

In every block choose any actual Hamilton tour alternating its four marked
and four unmarked vertices. Keep all those actual directions and the satellite
directions fixed to form one ROUND25 group. There are many such groups; the
calculation is independent of the identities within the two sets.

At \(v=u_0\), condition (MF.6) is never satisfied: its tested endpoint
positions are three steps apart, hence of opposite mark type. Thus H=0.

At every \(v\ne u_0\), all \(16B\) old inverses exist and qualify. Every
borrowed pair contains one marked vertex, so e=3. Each old C7 has one marked
vertex among its two two-step positions, so \(\kappa=1\). Its two cyclic
neighbors of v also have opposite mark types. Thus **one cyclic neighbor
misses the matching endpoint \(u_0\) in every single inverse**. There is
no matching-complete-neighbor inverse to adjust at any occupied column of
this group. The root's actual C8 word is nevertheless all ones, so
\(b_R(v)=8\); no sparse-cycle reserve applies there.

Using the actual complete-row normalization, the pool loads are

\[
H_{u_0}=0,\qquad
H_{u_0\pm2}=\frac{16B}{4S-12},\qquad
H_v=\frac{16B}{4S-10}\quad(v\notin\{u_0,u_0\pm2\}).
\tag{MF.9}
\]

The corresponding whole-group direct residual is

\[
\boxed{\mathcal R
=1+\frac{3(N-3)}{2S-5}+\frac2{S-3}<2.}
\tag{MF.10}
\]

Indeed \(N=(2S-13)/5\), so

\[
2-\mathcal R
=\frac{4S^2+27S-127}{5(S-3)(2S-5)}>0
\qquad(S\ge24).
\tag{MF.11}
\]

The residual tends to \(8/5\). In the smallest named member, n=67,
the four generic root columns have load \(40/43\), the two exceptional
ones load \(20/21\), and the \(u_0\) column load zero. Its exact residual is
\(1241/903\), with deficit \(565/903\) from the two-unit group demand.

Consequences are deliberately separated:

1. Arbitrary nonuniform direct addition of this group is impossible while
   the complete original normalized I table is fixed.
2. Freezing every weak-neighbor edge and changing only edges whose two cyclic
   neighbors are matching-complete is also impossible: this group has no such
   adjustable incident edge at all. Some weak-neighbor traffic must move.
3. Neither fact is an unrestricted Hall obstruction. The next section gives
   legal replacements for precisely those weak-neighbor rows, all actual tours
   and directions, and the complete common table.

## 5. Four actual replacement outputs for every affected row

An affected row is an original K-qualified I row incident to a ROUND25 pool.
By §§2–3 it has one U vertex v and six vertices of one block in its old C7,
matching \(D_v\cup\{p\}\), pure Hamilton tours in every other block, and the
four satellite cycles. Its data recover v and p uniquely.

Every ROUND25 pool selects U. To reach any pool this row must release v and
borrow p, which has two legal cross patterns and two output directions.
Thus it has exactly four actual pool outputs, across four actual groups.
All other old roots lie in the block and have matching degree at least
\(2m-1\ge7\); satellite channels are inactive. More directly, no other
released root can belong to the only available selected support U. Borrowing
a U pair retains p and therefore does not recover U. There is no uncounted
collision with another induced support.

Choose one matching pair q of \(D_v\) as follows, by a fixed deterministic
order independent of the old C7 direction.

* If \(v\ne u_0\), the two U neighbors of v lie in two distinct matching
  pairs of \(D_v\), both of type 1 relative to v. At most one such pair
  contains \(u_0\). Choose the first type-1 pair not containing \(u_0\).
  Every block vertex, including a marked cyclic neighbor, sees both endpoints
  of q. Both cross patterns are legal. The old root has four matching
  neighbors and retains exactly three after borrowing q.
* If \(v=u_0\), both actual cyclic neighbors of v are unmarked and
  matching-complete. Put \(d=d_F(v,M)\in\{2,3,4\}\). For d=2 or4 choose
  the first of the two type-1 U pairs. The remaining root degree is one or
  three. For d=3 choose the first type-0 U pair. There are
  \(m-3\ge1\) such pairs; the remaining root degree is three.

Use **both** legal cross patterns and **both** output directions at this
single q. These are four distinct actual replacement columns. Their root has
one or three remaining matching neighbors, so they lie outside every ROUND25
pool. At least one endpoint of the borrowed q is not F-adjacent to v.

This explicitly supplies an escape for the weak-neighbor rows. It does not
infer a universal escape from K. The construction uses their specific common
missing endpoint and the two separate type-1 U pairs.

## 6. One simultaneous residual flow, with every original column baseline protected

Let \(h=2/N\). For every Hamilton-pool actual column t let \(H_t\) be its
**complete normalized qualified I load**, summing every actual even-cycle
inverse. Define

\[
\delta_t=(H_t+h-1)_+,\qquad
\lambda_t=\begin{cases}\delta_t/H_t,&H_t>0,\\0,&H_t=0.\end{cases}
\tag{MF.12}
\]

Since \(H_t\le1\), one has \(0\le\lambda_t\le h\). Insert h group units
and withdraw \(\lambda_t f_{st}\) on every old edge at t. Its final load is
\(H_t-\delta_t+h\le1\). The direct-to-sink amount \(h-\delta_t\) fits
the actual residual \(1-H_t\). At a split-block pool the baseline is zero
and the entire h goes directly to the sink.

For an affected row, every original active edge has the same weight w and
the same normalized weight \(f_s=w/W_s\le w\). Its four pool edges are
counted together, once. Its total loss therefore satisfies

\[
\ell_s=\sum_{t\in N_I(s)\cap P}\lambda_t f_s
\le4h f_s\le4h w.
\tag{MF.13}
\]

Add exactly \(\ell_s/4\) to each of its four chosen replacement outputs.
The whole old row remains one; the four losses are not reissued separately
for each originating group.

### 6.1 Full baseline at an increased actual target

An increased target has one mixed C8 containing six vertices of one block
and two consecutive U vertices q; all its other B-1 even cycles are pure
Hamilton block tours. All its formal I inverse slots have original weight
w. On the mixed C8, at least one of q's endpoints is a root nonneighbor.
One zero in an actual eight-position root word destroys two distinct adjacent
inverse blocks. Hence that cycle has at most six usable blocks, or twelve
actual old directions. Every other retained C8 contributes at most sixteen.
Since every normalized qualified edge is at most its original weight,

\[
\boxed{H_{\rm base}(t)\le[16(B-1)+12]w=1-4w.}
\tag{MF.14}
\]

This protects every originally qualified inverse through every retained
cycle, including rows that are never increased. No exclusion of an unchanged
competitor is guessed from its similarity to an affected row.

### 6.2 Exactly the actual old-direction multiplicity, not a per-group budget

An inverse can receive an increase only if its old C7 has one U vertex and
six vertices of one block, with a pure Hamilton retained skeleton. Therefore
its newly created cycle must be the target's unique mixed C8. Its borrowed
pair must be that cycle's unique pair of U vertices. The actual old path and
root recover only the two old C7 directions. No inverse through an unchanged
pure C8 can be increased, because it would retain the mixed cycle in its
even skeleton and would not be an affected pool ancestor.

Thus at most two actual old rows receive an increase at a fixed replacement
column. Their **combined** increment is at most

\[
\frac{\ell_{s^+}+\ell_{s^-}}4\le2h w.
\]

The complete post-change load consequently obeys

\[
\boxed{H'(t)\le1-4w+2h w<1.}
\tag{MF.15}
\]

This is a direct all-formal-slot protection proof. It does not rely on
copying a missing-block cap across groups. It also fits the more restrictive
ROUND35 per-direction cap: \(\ell_s/4\le h w\le2w/7<w/2\) for a single
missing endpoint; a double-missing pair has still more allowance. The
direction-multiplicity proof above supplies one shared target ledger.

Every group supplies Nh=2 and splits h equally between its two U directions.
Every old row is conserved; all other columns are unchanged or decreased.
The residual paths are actual

\[
g\longrightarrow t_{\rm pool}\longrightarrow s
\longrightarrow t_{\rm mixed}\longrightarrow\tau,
\]

together with the allowed direct-to-sink portions. This proves a common
unit-row/unit-column table for **all original K-qualified ROUND21 rows and
all ROUND25 rows** on the graph family, over every actual tour, partition,
and spectator direction. The usual spectrum and connectivity exclusions
remain those of ROUND21/25: four retained odd cycles, singleton path, long
even skeleton, and connected F exclude the specified one-odd, modern,
triangle-split, component-extension, and nonempty-path traffic.

The statement concerns this selected source union. General F and the
arbitrary-n Narayanan inequality remain open. Additional frozen same-spectrum
traffic would require its actual capacity ledger; none is silently added.

## 7. Focused actual-F diagnostic and its scope

`MANY_FAULTS_diagnostic.py` independently constructs the actual n=67 graph,
including its full F-edge list, canonical directed rows and columns, every
original K term, and complete I output sets. It imports no previous-round
diagnostic. It checks all 70 local words with four marked positions in one
K8 at four U-root classes; this is a local finite case check on one graph,
not graph-order enumeration or the proof of the unbounded statement.

The script also checks every actual column of one alternating-tour group,
named split-block pools, and the complete qualified inverse baseline of every
replacement column from representatives of the local K/D/W types. Its
minimal per-column withdrawal uses (MF.12), so the diagnostic records actual
normalized row losses, two shared old directions, and final replacement
loads, rather than just formal slot ceilings. The adjacent JSON records the
observed exact rational results. The all-parameter and all-actual-tour
conclusions rest on §§2–6, not extrapolation from this finite run.

Observed execution: `python audit/narayanan01/round38/MANY_FAULTS_diagnostic.py`
completed with exit code 0. The output JSON was written at
2026-12-03 20:45:37.372142 UTC; exact process duration was not instrumented.

| Focused observation | Exact result |
| --- | --- |
| Actual local old-direction rows checked | 3,600, covering all 70 four-mark words and four U-root cases |
| Distinct local K/D/W and weak-neighbor signatures represented | 31 |
| Alternating group | Four roots with H=40/43; two roots with H=20/21; one root with H=0 |
| Matching-complete-neighbor inverses in that group | Zero at all seven columns |
| Whole-group direct residual / deficit | 1241/903 / 565/903 |
| Named split-pool original K histogram | 14/19: 32; 21/38: 24; 63/76: 192; all below one |
| Replacement columns with complete original inverse audit | 124 |
| Actual increased old directions at every audited replacement column | Exactly two |
| Maximum observed final replacement load under minimal withdrawal | 5503/176060 |

The 124 columns are the four actual replacement outputs of one old-row
representative for each of the 31 local signatures. All unchanged original
K-qualified inverse traffic is included at each of those columns. This is
not a claim that the finite run expands every global R25 group or every
spectator context; arbitrary tours, labels and directions are handled by
the analytic identities and uniqueness proof above.
