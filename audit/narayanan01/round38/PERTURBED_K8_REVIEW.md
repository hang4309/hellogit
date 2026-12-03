# ROUND38: dense weak-neighbor traffic after deleting joins to every K8

This is an analytic extension of ROUND37, not a repetition of its fully
joined saturated family. It retains positive weak-neighbor traffic on dense
actual C8s, proves failure of direct placement using the **whole group**,
and repairs the complete selected table while keeping every weak-neighbor
edge unchanged. The arbitrary-n permanent/Hamilton inequality remains open.

References: [ROUND21](../../../research/NARAYANAN_01_ROUND21.md),
[ROUND25](../../../research/NARAYANAN_01_ROUND25.md),
[ROUND36 §§2–4](../../../research/NARAYANAN_01_ROUND36.md), and
[ROUND37 §§3–9](../../../research/NARAYANAN_01_ROUND37.md).
All inverses use the original K qualification and complete-row W
normalization. Rotation is identified and reversal is retained separately.

## 1. Family and precise result

For each integer t>=1 set

\[
B=5t+1,\qquad m=4t+1,\qquad N=2m-1=8t+1,
\qquad S=5m+4=20t+9=4B+5.
\tag{P1}
\]

Take an induced U=C_N with labels 0,...,N-1, B disjoint K8 blocks, no
inter-block edges, and four induced C5 satellites, each joined by a single
bridge to u0=0. Initially join every block completely to U. For any
1<=r<=B choose r blocks, choose one vertex z_i in each, and delete exactly
the r edges u0-z_i. There are n=48t+29 vertices. Labels of U precede all
other labels.

The theorem below holds simultaneously for all r in this interval, including
r=B. Its baseline is exactly **all originally qualified ROUND21 rows**,
each normalized once by its complete actual W. It jointly assigns both
actual rows of **every ROUND25 group**. Additional frozen traffic is not
silently omitted and is not covered by this baseline assertion.

At any Hamilton group, the total direct residual is

\[
\boxed{\mathcal R
=2-\frac{13}{S}
 +\frac{r(61S-44)}{5S(S-1)(2S-1)}<2.}
\tag{P2}
\]

Nevertheless, every dense collision edge whose old cyclic neighbor is not
matching-complete can remain at its normalized original weight. Withdraw
only the minimal necessary mass from the remaining dense edges; eight
explicit legal outputs restore each changed old row. Every actual column
includes all unchanged qualified competitors. This yields a joint table
for the stated full ROUND21/ROUND25 union.

For r=B the frozen weak-neighbor load at every v!=u0 is

\[
\frac{B}{S-1}=\frac{B}{4B+4}\longrightarrow\frac14.
\tag{P3}
\]

Thus the weak traffic is a positive fraction, even when every K8 is
defective. It is not disappearing with graph size.

## 2. The complete ROUND25 source family is unchanged

The only induced odd cycles of length at least five are U and the four
satellites. A cycle cannot cross a satellite bridge. To check the core,
let an induced cycle Q of length at least five have k vertices in U and
at least one block vertex.

* If k>=4, any block vertex sees at least k-1>=3 vertices of Q, impossible.
* If k=3, all its block vertices would have to be defective z_i, and the
  U vertices must be {u0,a,b}. Every such z_i sees a,b and misses u0.
  The two cycle neighbors of u0 must therefore be a,b. A block vertex
  then gives the four-cycle a-u0-b-z_i-a; two such vertices would give
  a and b degree at least three inside Q. A longer induced cycle is
  impossible.
* If k=2, each segment between the two U vertices lies in one clique and
  has at most two block vertices. A two-vertex segment a-x-y-b would
  require both nonconsecutive joins a-y and b-x to be missing. All missing
  joins have the same U endpoint u0, whereas a and b are distinct, so
  this is impossible. Both segments have at most one block vertex,
  giving length at most four.
* If k=1, the remaining connected segment lies in one clique, which gives
  a chord as soon as the cycle length exceeds three. For k=0 the whole
  cycle lies in one clique.

Every zero-domino cover must use the four satellites as odd cycles. Odd
k>=5 then forces U as its fifth odd cycle. These five odd supports exhaust
the eligible supports. The canonical selected support is U, since its
labels precede the satellites.

Once U and the satellites are used, the even cover in every K8 is either
one actual directed C8 or two actual directed C4s. These counts are

\[
7!=5040,\qquad \tfrac12\binom84(3!)^2=1260.
\]

Consequently there are exactly 6300^B 2^4 groups, including 5040^B 2^4
Hamilton groups. Each group has two U directions and N actual root
columns. Both directions of every retained cycle remain separate identities.

## 3. Every actual pool inverse: exact K, actual D, and exact W

Write D_v for the unique consecutive matching of the even path U-v.
Any actual inverse at root v consumes an actual even cycle R in one K8,
of length a in {4,8}, and an adjacent pair p of R. Its old odd cycle C
has v and the a-2 vertices of R-p, with the two possible directions.
Its old matching is D_v union {p}, of size m. Usability is exactly the
actual inverse adjacency test at the two endpoints of R-p.

Let Phi be the sum over **all actual even cycles of that target**, and put

\[
T_a=(a-3)m+4,\qquad Q_a=(a-1)\Phi,\qquad w_a=\frac1{4Q_a}.
\tag{P4}
\]

There is at most one deleted edge crossing C times its old matching. Let
e be its indicator. Let j=1 exactly if all of the following hold:

1. e=1 and v!=u0;
2. the defective vertex z_i occurs two steps from v in either direction
   in the actual old cyclic order;
3. the matching partner of u0 in D_v is not adjacent to v.

Otherwise j=0. In a triangle, “two steps” is a cyclic-order statement;
it includes either of its non-root vertices. It does not mean minimum
graph distance two.

For **every structurally usable actual inverse**, including those that
fail qualification, the exact formulas are

\[
\boxed{
r_C=2m-4+e,\qquad
K_5=\frac{T_a-e}{Q_a},\qquad
D=4(T_a-e)+2j,\qquad
W=\frac{T_a-e+j/2}{Q_a}.}
\tag{P5}
\]

Here r_C counts missing F joins, equivalently G cross edges. The other four
old odd channels are exactly inactive: each satellite has at most one F
edge to the old matching, so has neither a legal I output nor a positive
K contribution. Thus D is the complete row degree and W is the complete
original row mass. Qualification uses K>=1, never W>=1 as a substitute.

To prove the degree formula, start with a full-join old C. All roots except
the two cyclic neighbors of v have two matching-complete cyclic neighbors.
For a matching pair containing b root-v neighbors, the number of directed
outputs is 4(a-3)+4b. Since v has four old matching neighbors, summing gives
4T_a. A deleted cross edge z_i-u0 can remove one cross pattern at each of
the two cyclic neighbors of z_i, each pattern having two output directions.
Both are normally lost, giving a decrement of four. If the other cyclic
neighbor at one of those roots is v and v already misses the partner of
u0, that cross pattern was already illegal. Only two outputs are then lost.
These are precisely the j=1 cases. For a=4 the same argument uses the
triangle's cyclic positions and still gives exactly one possible saved
pattern. A deleted edge with v=u0 and z_i in p loses four outputs. Missing
edges internal to C, internal to the matching, or in retained cycles do
not change the row degree. This proves all cases in (P5).

The correction is essential: some rows have W>K. Merely adding one to
r_C and setting W=K would give the wrong normalized column loads.

### 3.1 All non-Hamilton pools fail the original K gate

If s>=1 K8 blocks are split into C4+C4, then

\[
\Phi=\frac{4B}{7}+\frac{16s}{21},\qquad
7\Phi=4B+\frac{16s}{3}>4B+5=S.
\tag{P6}
\]

For m>2 the quantity T_a/(a-1)=m-(2m-4)/(a-1) increases with a.
Every actual inverse in such a pool therefore has

\[
K_5\le\frac{T_8}{7\Phi}=\frac{S}{7\Phi}<1.
\]

This includes inverses through either C4, through every unchanged C8, and
the j=1 rows with W>K. The qualified old load is exactly zero in every
non-Hamilton pool, for all partitions and all directions.

## 4. Hamilton pools: full inverse inventory and normalized loads

Now Phi=4B/7 and w=1/(16B). There are three row types:

| Type | K | Complete D | Complete W | Normalized edge |
| --- | --- | ---: | --- | --- |
| Base | S/(4B) | 4S | S/(4B) | 1/(4S) |
| Low | (S-1)/(4B) | 4(S-1) | (S-1)/(4B) | 1/[4(S-1)] |
| Corrected | (S-1)/(4B) | 4S-2 | (S-1/2)/(4B) | 1/(4S-2) |

All three pass the original gate strictly since S=4B+5. Their normalized
weights use their own complete W, not an assumed uniform W.

For v!=u0 the partner of u0 in D_v is u_{N-1} when v is odd and u1 when
v is even. It is adjacent to v precisely for v=u2 or u_{N-2}. Call these
the two near roots; the other N-3 roots besides u0 are generic roots.

Every clean block contributes sixteen base inverse directions. In a
defective block, two adjacent pairs contain z_i, two have z_i two steps
from v in the reconstructed old cycle, and the other four pairs account
for the remaining positions. At v=u0 the two pairs whose complementary
path has z_i as an endpoint are unusable. The complete directed inventory
per defective block is therefore:

| Root type | Base | Low | Corrected | Unusable formal directions |
| --- | ---: | ---: | ---: | ---: |
| u0 | 8 | 4 | 0 | 4 |
| u2 or u_{N-2} | 4 | 12 | 0 | 0 |
| Generic v | 4 | 8 | 4 | 0 |

This holds for every actual directed C8 tour: permuting the seven
nondefective block labels fixes the graph and realizes every order of
those vertices around z_i. Alternatively, the counts follow directly by
the two endpoint positions and the two second-from-end positions in each
complementary six-vertex path. No orientation or tour is averaged away.

Let H_v be the complete normalized qualified old load at that pool column.
Summing the table gives

\[
\boxed{
\begin{aligned}
H_0&=1-\frac5S-\frac{r(S-2)}{S(S-1)},\\
H_{\rm near}&=1-\frac5S+\frac{3r}{S(S-1)},\\
H_{\rm gen}&=1-\frac5S+
 \frac{r(5S-3)}{S(S-1)(2S-1)}.
\end{aligned}}
\tag{P7}
\]

These loads are independent of every actual tour and spectator direction.
For example, the generic formula before simplification is

\[
H_{\rm gen}=\frac{4B-3r}{S}+
\frac{2r}{S-1}+\frac{r}{S-1/2}.
\]

There is one u0 column, two near columns, and N-3 generic columns in
each Hamilton group. Summing 1-H_v gives (P2). Since its r coefficient is
positive, its largest value occurs at r=B=(S-5)/4, where

\[
\boxed{
2-\mathcal R\big|_{r=B}
=\frac{459S^2-431S+40}{20S(S-1)(2S-1)}>0.}
\tag{P8}
\]

Every S>=29 satisfies this strict inequality. Consequently even a
nonuniform direct assignment of a whole group's two new unit rows is
impossible. A single overloaded column is not being used as a proxy for
this group deficiency. This is a failure of direct addition from the stated
normalized baseline, not a deficient unrestricted Hall cut.

## 5. Freeze the weak traffic, and compute only the needed withdrawal

Put h=2/N. At every v!=u0 each actual C8 has root word 11111111, so b_R=8
and is non-sparse under ROUND37. In every defective block, exactly two
borrowed pairs reconstruct an old C7 with z_i as an actual cyclic neighbor
of v. Their four directions are low rows. They have the missing matching
join z_i-u0 and so fail ROUND37's matching-complete-neighbor condition.
Their total load, over all r blocks, is exactly

\[
L_v=\frac{r}{S-1}\qquad(v\ne u0).
\tag{P9}
\]

Keep every such edge unchanged. The other dense inverse edges have both
actual cyclic neighbors matching-complete and constitute the good load

\[
A_v=H_v-\frac{r}{S-1}\qquad(v\ne u0).
\tag{P10}
\]

At u0 every defective C8 has one zero in its root word and b_R=6.
It is sparse because N>=9 and 6<8(1-2/N). Keep **all** that cycle's
traffic unchanged. Only the clean blocks are good dense traffic, so

\[
A_0=\frac{4(B-r)}{S},\qquad
H_0-A_0=r\left(\frac2S+\frac1{S-1}\right).
\tag{P11}
\]

For each actual pool column set

\[
\delta_v=(H_v+h-1)_+,\qquad
\lambda_v=\begin{cases}\delta_v/A_v,&A_v>0,\\0,&A_v=0.\end{cases}
\tag{P12}
\]

We now prove the needed bound delta_v<=h A_v, including A_v=0.

For v!=u0, H_v<=H_near. The slack in the proposed bound is

\[
1-H_v-h+hA_v=(1-h)(1-H_v)-h\frac{r}{S-1}.
\]

It is smallest for a near root and r=B. Substituting (P1) gives

\[
1-H_v-h+hA_v\ \ge\
\frac{24S^2-351S+115}{4S(S-1)(2S-13)}>0
\quad(S\ge29).
\tag{P13}
\]

The numerator is positive since 24S-351>0 for S>=29. Thus every positive
delta here is strictly less than hA.

At u0 use the actual ROUND37 sparse-cycle reserve. A clean C8 has formal
budget 16w and actual load at most 16w. A defective C8 has only twelve
usable inverse directions and load at most 12w<=16(1-h)w. Summing all B
actual cycles, with no duplicated resource, gives

\[
A_0+\frac{H_0-A_0}{1-h}\le1.
\]

This is equivalent to 1-H_0-h+hA_0>=0. If r=B then A_0=0, and the
same inequality gives delta_0=0. Thus 0<=lambda_v<=h everywhere.

At a Hamilton pool column multiply only its good old weights by
1-lambda_v and add the group mass h. Its final load is

\[
H_v-\lambda_v A_v+h
=H_v+h-\delta_v=\min\{H_v+h,1\}\le1.
\tag{P14}
\]

All weak and sparse weights are unchanged. A non-Hamilton pool has old
load zero and receives h directly. Every group sends Nh=2; split its
aggregate assignment equally between its two actual source directions.

## 6. Restore every changed row, once, on eight actual outside columns

An old row with a pool edge has a unique U vertex v in its old C7,
one K8 block, and the complementary block pair p in its matching. Since
every ROUND25 group selects U, its only possible pool operation releases
v and borrows p. The two cross patterns and two output directions give
exactly four pool edges, in four actual tour groups. Every other old root
has matching degree at least 2m-1>=9, and therefore cannot leave only the
two required matching neighbors after borrowing one pair. Satellite
channels are inactive.

A row is good on all four pool edges or on none: its cyclic neighbors are
fixed, and the root-word/sparsity classification is unchanged over its
four pool tours. By (P7), lambda_v is also the same for those tours. Each
normalized edge has weight 1/D_s=w/W_s. The complete row withdrawal is

\[
\ell_s=4\lambda_v/D_s.
\tag{P15}
\]

It is counted once over all four groups. Frozen rows have ell_s=0.

Every changed row has d_F(v,M)=4. The matching pairs containing the two
U neighbors of v are two distinct type-1 pairs q1,q2; the original block
pair p is type 2. Use both q1 and q2. For each, use both legal cross
patterns and both actual even-cycle directions. Their eight outputs exist
because both actual cyclic neighbors of v are matching-complete. The
remaining matching root degree is three, so every one lies outside
**every** ROUND25 pool, independently of the support classification above.

Add ell_s/8 to each of these eight actual edges. Then every old row stays
exactly one. The per-edge increment obeys the ROUND37 shared cap:

\[
\frac{\ell_s}{8}
=\frac{\lambda_v w}{2W_s}
\le\frac{hw}{2}\le\frac{w}{9}<\frac w2.
\tag{P16}
\]

The capacity w/2 is the established single-missing-endpoint capacity,
shared by actual target/cycle/invalid-block, including both old directions.
The proof below independently audits complete columns and gives an even
stronger bound for this family.

### 6.1 Full unchanged baseline and all simultaneous increments

Every chosen outside target has one mixed C8 consisting of six vertices
of one K8 and the two U vertices of q. Its root sees the six block
vertices and exactly one endpoint of q. Its root word has seven ones and
one zero; exactly two borrowed blocks are unusable. Thus the mixed cycle
has at most twelve actual inverse directions, while each of the other
B-1 C8 cycles has at most sixteen. All original edge weights are w, and
each qualified normalized weight is at most its original weight. Therefore
the baseline of **all** qualified original rows, including every unchanged
one, is bounded by

\[
H_{\rm outside}\le[12+16(B-1)]w=1-4w.
\tag{P17}
\]

To receive an increment an ancestor must be a changed pool-incident row.
It must consume the mixed C8: consuming any other C8 would leave a mixed
cycle in its retained E, whereas a pool-incident row retains only pure
block tours. It must borrow the mixed cycle's two U vertices together,
since its old C7 contains only the root v from U. That is the unique pair
q. Consequently exactly the two actual directions of the original old
C7 can be increased at this outside column. They have the same D_s and
the same lambda_v. Their total increment is

\[
2\frac{\ell_s}{8}
=\frac{\lambda_v}{D_s}
=\frac{\lambda_v w}{W_s}\le hw.
\tag{P18}
\]

The actual shared target therefore finishes below one:

\[
\boxed{H_{\rm outside}'\le1-4w+hw<1.}
\tag{P19}
\]

The four pool origins of each old row do not receive separate outside
budgets; both old directions share one actual target ledger. Every other
qualified inverse at that column was protected in (P17), without assuming
it fails K. All other columns are unchanged or decreased. This proves the
full simultaneous table claimed in §1 and hence its unrestricted legal-I
residual cuts, for the specified old/new source union.

## 7. Exact diagnostic scope and remaining boundary

[PERTURBED_focused_diagnostic.py](PERTURBED_focused_diagnostic.py) builds
two named 77-vertex graphs, t=1 with r=1 and r=B=6. It determines K from
actual G cross-edge counts, enumerates every legal I output of each
inspected actual source before computing W, and enumerates all inverse
identities of every inspected actual target. Its decisions do not use the
analytic K or D formulas; those formulas are checked afterward.

The diagnostic includes every one of the nine root columns of a fixed
Hamilton group, a separate nontrivial directed C8 tour, defective and
clean split-block targets where available, complete row conservation,
and all inverse competitors at each chosen shared outside column. All
arithmetic is rational. The analytic cyclic-position argument covers all
tours and all t,r; these finite checks are not the proof.

The recorded execution completed with exit code zero. Its exact named
results are:

| Defective blocks r | Whole group direct residual | Strict gap below 2 | Fully audited shared outside columns | Largest final outside load in the audit |
| --- | --- | --- | ---: | --- |
| 1 | 24055/15428 | 6801/15428 | 48 | 101/5472 |
| 6=B | 12315/7714 | 3113/7714 | 40 | 701/37152 |

Every inspected split pool has qualified normalized load zero. At r=6,
the u0 column has H=255/406, A=0, delta=0, while the near-root columns
have H=345/406, frozen bad load 3/14, A=129/203, and
lambda=263/2322<2/9. These are actual graph computations, not values
substituted to bypass inverse qualification or row normalization.

The separate [JSON evidence](PERTURBED_focused_diagnostic.json) records
the graph edge lists, hashes, actual K/W/D histograms, complete normalized
loads, minimal withdrawal coefficients, group deficiency, and shared
outside-column loads. Lean, Lake, and CI are not run.

The result adds an unbounded family with dense, nonzero, weak-neighbor
competition and genuine group-level failure of direct addition. It does
not prove a universal frozen-bad-edge theorem; (P13) is an exact inequality
for this family. It also does not imply the main permanent/Hamilton
inequality: arbitrary F, k=3, and the other uncovered negative sources
remain open. No deficient unrestricted all-legal-I Hall cut is claimed.
