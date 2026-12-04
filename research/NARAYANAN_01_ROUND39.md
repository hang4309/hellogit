# Narayanan ROUND39: missing-edge duality, shared other-channel supply, and a genuine other-root repair

Date: 2026-12-04 (UTC+8). Research branch only:
narayanan-01-20261201. Actual remote and local starting HEAD:
1f1b3e2072350f69f9d57633bca91e120fc52372.

The sole target remains
\[
\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G)
\]
for every \(n\ge1\) and simple undirected G, in the symmetric 0/1 case,
with \(F=\overline G\). H counts directed Hamilton vertex orderings;
reversal is separate, and there is no last-to-first condition.
**The main conjecture remains open.**

This round proves three structural advances for the selected ROUND21 /
ROUND25 source union:

- an exact missing-edge/pattern identity and a same-actual-cycle
  normalization reserve that proves (38.35) on a stated unbounded domain;
- an actual shared output budget on other induced odd channels: for
  \(m\ge4\), any positive other original K channel pays all assigned
  degree-four collision losses of one row, across every root and pool;
- an unbounded seven-center graph family with whole-group direct
  residual below \(7/8<2\), dense true collisions having no legal
  same-root outside edge, and a complete different-root repair.

The third result has \(n=7q+27\), every even \(q\ge28\), and includes
all originally qualified R21 rows and all R25 rows on those graphs.
Its new replacement columns have full baseline at most \(1/7\) and
full final load at most \(9/49\). It is not a common-fault-vertex
example or a counterexample to unrestricted Hall.

The derivations and named diagnostics are preserved in
[the ROUND39 audit](../audit/narayanan01/round39/README.md).
The main text is self-contained about its new mathematical claims;
ROUND21/25 define the unchanged auxiliary source relation.

## 1. One actual identity and one complete normalization

The read gate included the real HEAD, HANDOFF, ROUND38 §§2–3,8–10,
ROUND37/36/21/25, and the current issue bodies, appendices and comments.
No later remote commit was present at the start.

For an actual R21 row s, with odd cycles \(C_i\), even skeleton E,
and m matching pairs, retain
\[
A_i=\Phi(E)+\frac{L_i+1}{2L_i},\qquad
w_i=\frac1{4L_iA_i},\qquad
K(s)=\sum_i\frac{(L_im-r_i)_+}{L_iA_i}\ge1,
\quad r_i=e_G(C_i,V(M)).
\tag{39.1}
\]
Thus r counts missing F cross edges. Each channel keeps its own
positive part. Let \(\beta_{st}\) be the original actual I edge
weight. Normalize every complete actual row once:
\[
W_s=\sum_t\beta_{st}\ge K(s)\ge1,\qquad
f_{st}=\beta_{st}/W_s,\qquad\sum_t f_{st}=1.
\tag{39.2}
\]
Every root and other channel is included in W. The removed excess
is already in column slack; it is not another budget.

An R25 group fixes its selected induced odd support, retained actual
directed cycles, and its two source directions. The singleton plus
all matching endpoints, exact alternating-path test, and original
lexicographic selector recover the group from a target. Distinct
group pools are disjoint; old rows and restoration columns need not
be. R21 and R25 sources themselves are disjoint by \(m\ge1\) versus
\(m=0\). Previously admitted directions must be deduplicated.

At an actual pool column t write H_t for the complete current load,
A_t for independently certified movable old load and B_t=H_t−A_t.
With new insertion \(0\le h_t\le1\), only
\[
\delta_t=(H_t+h_t-1)_+
\tag{39.3}
\]
must be withdrawn. Under \(x_{st}\le h_tf_{st}\) on the certified
edges and zero withdrawal on the others, the exact local condition is
\[
\delta_t\le h_tA_t.
\tag{39.4}
\]
Use \(x_{st}=(\delta_t/A_t)f_{st}\), with zero if delta=0.
The old-plus-new column finishes at \(\min(H_t+h_t,1)\).

The theorems below begin with normalized original-qualified I rows
and jointly insert the stated R25 rows. They do not silently reuse
spent increment resources or omit frozen same-spectrum traffic.
For any additional such traffic, subtract it in the full current
ledger before applying a reserve. The recorded spectrum exclusions
and connectivity condition are the same as ROUND21/25.

## 2. Exact missing-edge / legal-pattern duality

Fix a true collision \(\rho=(s,C,v)\) with \(d_F(v,M)=4\), and let
x,y be the actual cyclic neighbors of v in C. Its collision pair p
is the unique type-2 pair. In \(D=M\setminus\{p\}\) there are exactly
two type-1 pairs and m−3 type-0 pairs. For \(q=\{a,b\}\in D\), set
\[
\kappa(q)=\mathbf1_{\{xa,yb\in F\}}
          +\mathbf1_{\{xb,ya\in F\}},\qquad
P=\sum_{q\in D}\kappa(q).
\tag{39.5}
\]
Each legal pattern gives two actual output directions. It leaves
root degree three or four, so its outputs lie outside every R25
pool. This is independent of any proposed withdrawal.

The two patterns at a pair use four distinct F-edge positions.
Let J count patterns whose two required edges are both missing.
Pattern by pattern,
\[
e_G(\{x,y\},V(D))=2(m-1)-P+J.
\]
Since v has exactly \(2m-4\) missing matching edges, partitioning
the missing edges by their old-cycle endpoint gives the exact identity
\[
\boxed{
r_C=4m-6-P+J+
 e_G(\{x,y\},V(p))+
 e_G(C\setminus\{v,x,y\},V(M)).
}
\tag{39.6}
\]
Thus \(P=0\) implies \(r_C\ge4m-6\). The correction P counts patterns,
not pairs. Keeping all original channels,
\[
K(s)\le
\frac{((L-4)m+6+P)_+}{LA_C}+K_{\rm other}(s).
\tag{39.7}
\]
Neither a large L nor a positive other-channel contribution may be
discarded to conclude that every qualified dense root has an exit.

Write \(P_1,P_0\) for the legal patterns on the type-1/type-0 pairs.
The true shared missing-block allocation from ROUND35/38 gives
\[
C_\rho=w_C(P_1+4P_0).
\tag{39.8}
\]
A type-1 pattern has two directed outputs, each allocated \(w_C/2\);
a type-0 pattern has two, each allocated \(2w_C\). All claimants and
both old source directions share each actual target/cycle/invalid
block once.

Let \(n_\rho\le4\) be the number of selected actual pool outputs
at this root, all using p. For \(h=2/(2m-1)\), its combined maximum
withdrawal is \(n_\rho h w_C/W_s\). Hence
\[
W_s(P_1+4P_0)\ge n_\rho h
\tag{39.9}
\]
is a sufficient preallocation test. The worst-case \(n_\rho=4\)
thresholds are explicit:

| Matching size | One type-1 pattern | Sufficient without extra W information |
| --- | --- | --- |
| m=3 | Needs \(W_s\ge8/5\) | Two type-1 patterns; no type-0 pair exists |
| m=4 | Needs \(W_s\ge8/7\) | Two type-1 patterns, or one type-0 pattern |
| m≥5 | Always enough since \(W_s\ge1\) and \(4h<1\) | Any one legal pattern |

These are capacities for the actual two directions and the total
four-output root loss. They are not separate budgets per pool.

## 3. A structural reserve in neighboring inverse blocks of one actual cycle

This is a sufficient unbounded domain for (38.35), derived from
missing edges and complete normalization, without assuming an exit
for the no-exit ancestors.

Fix a pool column t with root v, matching D, and induced selected
support of size \(2m-1\). Let
\(R=(r_0,\ldots,r_{q-1})\) be an actual even cycle, \(q\ge6\), whose
root word is all ones. Put
\[
\begin{aligned}
d_i&=e_G(\{r_i\},V(D)),& T&=\sum_i d_i,\\
p_j&=\{r_j,r_{j+1}\},&
\chi_j&=e_G(p_j,V(R)\setminus p_j),\\
\chi_*&=\max_j\chi_j,&
a&=(q-1)\Phi(E_t),\qquad s_j=d_j+d_{j+1}.
\end{aligned}
\tag{39.10}
\]
Indices are cyclic. No clique hypothesis on R's support is needed.

The old inverse through p_j has cyclic root neighbors
\(r_{j-1},r_{j+2}\). Its exact operated-channel missing count and
original K term are
\[
r_{C_j}=2m-4+T-s_j+\chi_j,\qquad
K_C(j)=\frac{((q-3)m+4-T+s_j-\chi_j)_+}{a}.
\tag{39.11}
\]
Other channels remain in both K and W.

Let \(\mathcal B=\{j:P_j=0\}\). Equation (39.6), applied on D,
implies
\[
d_{j-1}+d_{j+2}\ge2m-2\quad(j\in\mathcal B).
\]
Each d_i appears at most twice, so
\[
|\mathcal B|\le T/(m-1).
\tag{39.12}
\]

Assume the graph budget
\[
(q-3)m+4-T-\chi_*\ge a.
\tag{39.13}
\]
Then every actual inverse passes the original gate and satisfies
\(W_{j,\pm}\ge K_{j,\pm}\ge1+s_j/a\). With \(w=1/(4a)\), define
\[
b_j=\frac{f_{j,+}+f_{j,-}}{2w}.
\]
Absent selected rows contribute zero. Both directions are explicitly
included, and \(0\le b_j\le a/(a+s_j)\).

Since \(\sum_js_j=2T\) and
\(s_j\le\min(T,4m-4)\),
\[
\sum_j(1-b_j)\ge
\frac{2T}{a+\min(T,4m-4)},\qquad
\sum_{j\in\mathcal B}b_j\le\frac{T}{m-1}.
\tag{39.14}
\]
The left side is actual normalization/empty-slot slack in this very
cycle, not another copy of \(W_s-1\).

If
\[
a+\min(T,4m-4)\le(m-1)(2m-3),
\tag{39.15}
\]
then, for the movable and frozen parts A_R and B_R of its load,
\[
\boxed{A_R+\frac{B_R}{1-h}\le2q w.}
\tag{39.16}
\]
Here precisely the \(P_j=0\) ancestors are frozen. Indeed,
\(h/(1-h)=2/(2m-3)\), so (39.14) bounds their required reserve
by the actual slack. If T=0, there are no such ancestors and
(39.16) holds without (39.15).

A simple unbounded range makes (39.15) automatic:
\[
m\ge5,\qquad 6\le q\le2m-4,
\tag{39.17}
\]
together with (39.13). In that range
\[
a+\min(T,4m-4)\le(q-3)m+4-\chi_*
\le(2m-7)m+4<(m-1)(2m-3).
\]
If an independently proved uniform lower bound
\(K_{\rm other}(s_{j,\pm})\ge\nu\), \(0\le\nu\le1\), is available,
(39.13) may instead have right side \(a(1-\nu)\).
The positive part is then still handled correctly, but (39.15)
must be checked separately.

### 3.1 Concrete common-flow consequence

Suppose every actual pool cycle is either ROUND37-sparse, or has
all-one word, \(m\ge5\), and the two proved budgets (39.13)/(39.15)
(or their precise other-channel variant). Freeze all sparse
traffic and the no-exit ancestors in the second class. Every remaining
inverse has \(P>0\), hence an independent outside pattern whose
capacity is at least w. Its loss across all selected pools is at most
\(4hw/W_s<w\).

Sum (39.16) and the sparse-cycle analog over every actual even
cycle, whose formal budgets sum to one. With full movable A_t and
frozen B_t,
\[
A_t+\frac{B_t}{1-h}\le1.
\tag{39.18}
\]
This proves (39.4). Use the minimum withdrawals (39.3)/(39.4),
sum all losses at each actual root/channel, and restore them on the
chosen patterns with the shared cap (39.8). Every actual row is
restored once, and all unchanged baselines and simultaneous increments
are protected by the actual-target missing-block allocation.
Consequently, for every selected pool subset Z,
\[
\sum_{t\in Z}\delta_t
\le\sum_\rho\min\left\{C_\rho,\sum_{t\in Z}h_tf_{\rho t}\right\}.
\tag{39.19}
\]
This proves (38.35) on the stated structural domain by an explicit
allocation; it does not assume that cut.

This is not merely the earlier high-margin filter. There is a real
local realization \(m=5,q=6,T=8,\chi_*=0,a=11\): take R on a K6,
one R vertex missing all D endpoints, every other R vertex complete
to D, \(U=C_9\), and retained three C16s plus four odd satellites,
each attached by one bridge. Then
\(\Phi(E_t)=3/5+3(8/15)=11/5\).
A no-exit inverse with the deficient vertex adjacent to v has
\(r_C=14\), \(D_C=44\), \(K=W=1\).
Adjacent inverse blocks that remove that vertex have \(K_C\ge19/11\)
and supply the normalization slack. This boundary example has direct
slack elsewhere; it is nonvacuity, not the competition endpoint below.

## 4. Other original K channels supply actual common exits

An odd cycle is ineligible for R25 if it is a triangle or is not
induced. A row with two ineligible odd cycles cannot enter any R25
pool. A row with none has only induced-long collision channels,
already sparse by ROUND37. Hence a nonsparse pool-incident row has
one unique ineligible cycle C, and all its other odd cycles are
induced of length at least five.

Every output that operates on another channel retains C, so it lies
outside every R25 pool. Such targets contain an ineligible retained
odd cycle. Targets of same-C-channel repairs retain only eligible
odd cycles. These are disjoint actual target classes; this is why
their full independently proved reserves can coexist.

### 4.1 A stronger shared cap on induced-channel outputs

At an actual target z and actual even cycle R, a marked inverse that
consumed an induced old cycle of length \(\ell=|R|-1\ge5\) forces the
root word
\[
(1,0,\ldots,0,1,\eta,\theta).
\]
The complete usable-block count is two for \(|R|=6\), and one for
\(|R|\ge8\). Define
\[
\gamma_5=2,\qquad \gamma_\ell=\ell\quad(\ell\ge7).
\tag{39.20}
\]
Give each marked actual directed edge the increment cap
\(\gamma_\ell w_R\). Including every unchanged formal inverse,
\[
2b_Rw_R+2b_R\gamma_\ell w_R=2|R|w_R.
\tag{39.21}
\]
For C6 this is \(4(1+2)w_R=12w_R\); for longer R it is
\(2(1+|R|-1)w_R=2|R|w_R\).
Summing actual cycles gives a full column bound one. Both old
directions, all actual cycles and all unchanged qualified competitors
are included. No cap is copied per originating pool.

For one row let \(W_j=D_jw_j\) be the complete raw mass of another
channel, and put
\[
\mathcal C_s=\sum_{j\ne C}\gamma_{L_j}W_j.
\tag{39.22}
\]
This is a proved jointly available capacity on its actual outside
edges, subject to the starting-table convention in §1.

### 4.2 Positive integer numerator pays all degree-four roots together

Let \(B_{4,s}\) be the raw collision mass assigned to this repair,
over every degree-four root of C and every group. The unique
type-2 pair gives at most four such edges per root, so
\[
B_{4,s}\le4L_Cw_C=\frac1{A_C},\qquad
\ell_s\le\frac{h_mB_{4,s}}{W_s}\le\frac{h_m}{A_C}.
\tag{39.23}
\]
If any other original \(K_j>0\), its integer numerator obeys
\(L_jm-r_j\ge1\). Thus \(D_j\ge4\) and
\[
W_j\ge\frac1{L_jA_j}.
\tag{39.24}
\]

For a positive C5 channel, \(\mathcal C_s\ge2/(5A_5)\).
If \(m\ge4\), \(N=2m-1\ge7\), and \(\Phi=\Phi(E_s)\), then
\[
NA_C-5A_5\ge(N-5)\Phi+N/2-3>0.
\]
Hence \(\mathcal C_s>h_m/A_C\ge\ell_s\).
For a positive channel of length at least seven,
\(\mathcal C_s\ge1/A_j\); already for \(m\ge3\),
\[
NA_C-2A_j\ge(N-2)\Phi+N/2-8/7>0.
\]
In fact any actual output of such a long channel gives \(D_j\ge2\)
and suffices by \(NA_C>4A_j\), even if its K term is zero.

**Theorem.** For \(m\ge4\), any positive other original K channel
can restore all assigned degree-four collision losses of one
qualified row, simultaneously over every root and pool.
Use the actual increments
\[
\Delta_{sz}=\frac{\ell_s}{\mathcal C_s}
           \gamma_{L_j}\beta_{sz}
\tag{39.25}
\]
on its other-channel edges, with zero if \(\ell_s=0\).
Their total is \(\ell_s\); each obeys its shared cap. The actual
target-class separation above permits combination with same-channel
repairs, provided each withdrawn edge is assigned once.

Combining (39.7) with the original gate now proves a useful
missing-edge subdomain. If \(P=0\) and
\[
LA_C>((L-4)m+6)_+,
\tag{39.26}
\]
then \(K_C<1\), so some other \(K_j>0\). For \(m\ge4\), that
channel pays all assigned degree-four losses. No fixed margin
below one and no assumed same-root exit are needed.

For m=3 a positive long channel still works. A positive C5 channel
works when \(L_C\le5\); two positive C5 channels also suffice.
For one positive C5 and \(L_C\ge7\), retain the actual test
\(\ell_s\le\mathcal C_s\). The extension is not automatic.

### 4.3 Nonvacuity and the small-m boundary

The [channel worksheet](../audit/narayanan01/round39/CHANNEL_COMPENSATION_REVIEW.md)
gives an unbounded real family with \(m=3e-4\), \(e\ge3\), one dense
old C5, and one minimally positive other induced C5:
\[
K_C=W_C=\frac{m+6}{m+7},\qquad
K_Q=W_Q=\frac1{m+7},\qquad K=W=1.
\]
Its four genuine collision outputs have no same-root outside edge.
The other Q channel supplies actual shared outputs, and their full
competing baselines satisfy the cap proof. The named n=53 check has
\(D_C=44,D_Q=4\), loss \(1/54\), cap \(1/6\).
Its group direct residual is \(215/24>2\); it is explicitly not the
round's competition endpoint.

The same worksheet gives a real m=3 boundary for the chosen
full-withdrawal cap schedule. For odd \(L\ge7\),
\[
A_C=\frac{11}{10}+\frac1{2L},\quad
W_C=K_C=1/A_C,\quad W_Q=K_Q=1/6,
\]
and every C-channel edge is a genuine collision. Full uniform
withdrawal after complete normalization costs
\[
\ell=\frac{2/5}{1+A_C/6}>\frac13=\mathcal C_s,\qquad
\ell-\mathcal C_s=\frac{L-5}{3(71L+5)}.
\]
At L=7 the gap is \(1/753\). This only limits that mandatory
withdrawal/cap schedule. It does not show necessary overload,
group deficit, or unrestricted Hall failure.

## 5. A new unbounded family with seven different defect centers

For every even \(q\ge28\), take
\[
U=(u_0,\ldots,u_6)=C_7,\qquad m=4,
\]
seven disjoint blocks \(B_i=K_q\), and four singly bridged C5
satellites attached to u_0. There are no edges between distinct
blocks. In each B_i mark y_i. Every ordinary block vertex is
F-complete to U, whereas y_i sees exactly u_i in U.
All U labels precede all satellite labels.

Thus there are 42 missing joins distributed over all seven U
positions and seven distinct block vertices; there is no common
missing-join vertex. F is connected and
\[
n=7q+27.
\tag{39.27}
\]

### 5.1 All induced odd supports and the original selector

Each y_i is simplicial: its neighborhood
\((B_i\setminus\{y_i\})\cup\{u_i\}\) is a clique. It cannot occur
in an induced cycle of length at least four.

After removing all y_i, any block vertex on an induced cycle sees
every selected U vertex. Three or more U vertices therefore give
a chord. With no U vertex the cycle lies in one clique. With exactly
one U vertex, the remaining path lies in one clique, so a cycle of
length at least four has a chord. With exactly two U vertices, each
intervening block segment has at most one vertex; hence the cycle
has length at most four. The satellite bridges belong to no cycle.

The only induced odd supports of length at least five are U and
the four satellites. Every R25 cover consequently uses all five,
and the original lexicographic selector chooses U. The remaining
vertices form arbitrary directed even covers of the separate blocks,
with every cycle length at least four. There are no omitted supports
created by the multiple defect centers.

If \(E_q=q![z^q]\exp(\sum_{r\ge4,\ r\ {\rm even}}z^r/r)\),
all actual groups number \(E_q^7\,2^4\).
The Hamilton groups, with one directed C_q per block, number
\(((q-1)!)^7\,2^4\). Rotation is identified and reversal separate.
No enumeration of these groups is used in the proof.

### 5.2 Every actual pool inverse and its original K

At a Hamilton pool target rooted at v in U, let D_v be the unique
consecutive matching of U−v. Every inverse chooses one of the
seven actual C_q tours, one of its adjacent pairs p, and one of
the two old C_{q−1} directions. It has matching \(D_v\cup\{p\}\).
The common edge weight is
\[
\Phi_H=\frac{7q}{2(q-1)},\qquad w=\frac1{14q}.
\tag{39.28}
\]
Each retained satellite has at most one matching F edge, so both
its positive-part K term and all its I operations vanish.

In the operated channel, only v and possibly y_i miss matching
vertices. The exact possibilities give \(r_C\le10\). Therefore
every structurally usable Hamilton-pool inverse qualifies:
\[
K(s)=\frac{[4-r_C/(q-1)]_+}{\Phi_H}
\ge\frac{8q-28}{7q}\ge1.
\tag{39.29}
\]

If any block is split, the pool's even cover has at least eight
cycles and \(\Phi>4=m\). For every inverse cycle of length a,
the only active old channel has
\[
K(s)=\frac{[4-r_C/(a-1)]_+}{\Phi}<1.
\tag{39.30}
\]
Thus every split pool has zero qualified old I load, for every
even partition, actual tour and retained direction.

## 6. Complete normalization and genuine direct-augmentation failure

For a Hamilton-pool ancestor let D_s be its full I degree, including
all roots, all four pairs, both legal patterns and both directions.
Its satellite channels are zero, so
\[
W_s=D_sw,\qquad f_{st}=1/D_s.
\tag{39.31}
\]
The exact table is as follows; multiplicities count adjacent pairs
before multiplying by two old directions.

| Root and marked-vertex position | \(r_C\) | \(D_s\) | Multiplicity |
| --- | ---: | ---: | ---: |
| v=u_i; p contains y_i | 4 | \(16q-32\) | 2 |
| v=u_i; y_i two old cyclic steps from v | 10 | \(16q-48\) | 2 |
| v=u_i; other positions, p excludes y_i | 10 | \(16q-56\) | q−4 |
| v≠u_i; p contains y_i | 5 | \(16q-36\) | 2 |
| v=u_i±2; y_i two old cyclic steps from v | 9 | \(16q-44\) | 2 |
| v≠u_i,u_i±2; y_i two old cyclic steps from v | 9 | \(16q-46\) | 2 |
| v≠u_i; other usable positions, p excludes y_i | 9 | \(16q-52\) | q−6 |

To derive it, use the exact operation identity
\[
D_s=4((q-1)m-r_C)+2H_{GG}.
\tag{39.32}
\]
Only v and y_i can be cross-noncomplete. The double-G count vanishes
unless they are two actual cyclic steps apart. It is four for
v=u_i, and \(4-\eta\) otherwise, where eta records whether v misses
the D_v-partner of u_i. The C7 matching gives eta=0 exactly for
\(v=u_i\pm2\). Hence the extra eight or six in the table.
Several rows have W>K; that correction is inside W, not fresh supply.

At v=u_i all q pairs are usable; otherwise the root word has one
zero and exactly q−2 pairs are usable. These slot counts do not
depend on a special representative tour.

Set
\[
\begin{aligned}
A_q&=\frac4{16q-32}+\frac{2(q-4)}{16q-56}+\frac4{16q-48},\\
B_q&=\frac4{16q-36}+\frac{2(q-6)}{16q-52}+\frac4{16q-44},\\
C_q&=\frac4{16q-36}+\frac{2(q-6)}{16q-52}+\frac4{16q-46}.
\end{aligned}
\]
At every actual Hamilton pool column, exactly one center equals v,
two centers are at distance two, and four are generic. The complete
normalized load is
\[
H(q)=A_q+2B_q+4C_q.
\tag{39.33}
\]
It includes all qualified inverses, both directions, all seven
cycles, and each source's full W.

In particular \(D_s\le16q-32\), either by the table or by restoring
the missing joins and counting the complete-join operations.
Consequently
\[
H(q)\ge\frac{14q-24}{16q-32}
=\frac78+\frac1{4(q-2)}>\frac78.
\]
The original inverse-column bound gives \(H(q)\le1\). Every
Hamilton group's full direct residual therefore obeys
\[
\boxed{\mathcal R(q)=7(1-H(q))<\frac78<2.}
\tag{39.34}
\]
Direct addition fails for any uniform or nonuniform placement of
the two new rows. This is after complete normalization.

### 6.1 A dense root with genuinely no same-root exit

Fix v=u_i and an inverse whose actual old cyclic neighbor is y_i.
There are two such p blocks and two old directions for every tour.
The target root word is all ones, so \(b_R=q\).
The root has d=4; p is its unique type-2 pair. The three U pairs
have types 1,1,0. Since y_i misses every endpoint of D_v, neither
pattern is legal on any of them.

All legal outputs at this old root are therefore exactly its four
pool outputs. There is no same-root outside edge even with
unrestricted legal-edge ceiling u=1. The exact row quantities are
\[
r_C=10=4m-6,\qquad D_s=16q-56,\qquad
K=W=\frac{8q-28}{7q}.
\tag{39.35}
\]
At q=28 this gives actual \(K=W=1\) rows. All other channels have
zero actual degree, so the other-channel theorem alone does not
repair them. This is the genuinely competing case for which a
different root will supply the exit.

## 7. Other-root outputs and their full competing-column budget

Every pool-incident old row has one U vertex v in its old cycle,
q−2 vertices from a unique block B_i, matching \(D_v\cup\{p\}\),
and six pure C_q tours from the other blocks. Since every R25
source selects U, a pool operation must release v and remove p.
Both patterns are legal in the clique and both directions remain:
the row has exactly four actual pool outputs, in four directed-tour
groups. No other root or channel can yield a pool target.

Choose the least ordinary block vertex z in the old cycle whose
two actual cyclic neighbors are ordinary block vertices. There
are at least q−3 ordinary vertices, at most four neighboring v
or y_i, leaving at least q−7 choices. Choose the least matching
pair a in D_v. At root z borrow a and use both patterns and both
directions. These are four distinct actual legal outputs.

Root z sees all eight old matching vertices and all six remaining
ones after a is borrowed. Its recovered support has root degree
six, so each output is outside every R25 pool, independently of
the originating group. Reversing the old cycle leaves the same
four chosen columns while retaining two distinct old rows.

A replacement column contains singleton z, one mixed C_q with
three U vertices and q−3 vertices from B_i, and six pure C_q
cycles from other blocks. Root z has no F-neighbor in those other
blocks. Therefore none of their six cycles has any usable I
inverse block. The sole possible consumed cycle is the mixed one.

It has at most 2q old inverse directions, each of original weight
\(w=1/(14q)\). Every normalized qualified baseline is at most w.
Thus, including every unchanged ancestor and all even-cycle choices,
\[
H_{\rm outside}\le2qw=\frac17.
\tag{39.36}
\]
Preallocate increment hw to every actual eligible incoming edge
at that column, where h=2/7. At most 2q can claim it, so
\[
\boxed{H_{\rm final}\le(1+h)/7=9/49<1.}
\tag{39.37}
\]
This is one actual-column budget, not a private budget per row
or pool. The mixed-cycle root word is itself all ones, so this
reserve is not obtained from a fixed missing-block cap. It comes
from the rigorously absent six other inverse channels.

## 8. Minimal withdrawal and the complete simultaneous theorem

Insert every R25 group once, giving aggregate h=2/7 at each of
its seven pool columns, and h/2=1/7 from each actual source
direction. At a Hamilton pool column let
\[
\delta=H+h-1>0,\qquad\lambda=\delta/H\in(0,h].
\tag{39.38}
\]
Positivity follows from \(H>7/8>5/7\).
The independently proved other-root capacities permit all old
incoming edges to move. Withdraw \(\lambda f_{st}\).
The column ends at \(H-\delta+h=1\), with direct residual
\(1-H\) used exactly once.

For an actual old row s, add its losses over its four distinct
pool outputs before restoring:
\[
\ell_s=\frac{4\lambda}{D_s}
=\frac{4\lambda w}{W_s}\le\frac{4hw}{W_s}.
\tag{39.39}
\]
Add \(\ell_s/4\) on each of its four chosen other-root outputs.
Since \(W_s\ge1\), each increment is at most hw and fits (39.37).
The old row remains one. Its four originating groups have not
created four row allowances.

In particular the no-same-root-exit rows of §6.1 lose positive
mass under the minimum-overload rule and are repaired at the new
root. Split pools have no old qualified load and receive h
directly. Every other column is unchanged or is an audited mixed
column. Every actual new row sums to one.

**Theorem.** For every even \(q\ge28\), all originally qualified
ROUND21 rows and all ROUND25 rows on the seven-center graph F
admit a simultaneous unit-row, at-most-unit-column table on their
actual legal edges. This includes every even partition, actual
tour, and retained direction.

Its residual path is group → pool column → actual old row →
the same row's different-root column → sink. Thus the unrestricted
u=1 cuts hold for this selected source union by an explicit flow.
The theorem does not claim that every possible allocation must
move those obstructed rows, or that every selective-freezing
strategy fails. It establishes real group competition and a full
legal repair beyond same-root supply.

For q=28, n=223, the exact values are
\[
H=\frac{246836864497}{266393782200},\quad
\mathcal R=\frac{19556917703}{38056254600},\quad
\lambda=\frac{56555591497}{246836864497}.
\tag{39.40}
\]

## 9. Evidence, revisions, issues, and failed routes

The proofs above are analytic. Finite scripts inspect named actual
graphs and are not substitutes for the unbounded arguments.

| Evidence | Named scope and exact finding |
| --- | --- |
| Seven-center author diagnostic | One q=28 graph, n=223; two actual tour/spectator contexts, 5,152 distinct pool-source directions, seven exact r/D/K/W signatures, all seven roots |
| Full split/other-root inventory | 2,576 actual split inverse directions all fail K; 160 selected mixed columns audited against every actual inverse and complete W |
| Shared mixed outputs | Exactly two increased directions at each diagnosed mixed column; proof protects up to 2q and gives full bound 9/49 |
| Fresh independent actual-F execution | One q=28 Hamilton column: 368 qualified directions, all seven signatures, exact H; one shared replacement column: 56 actual inverse directions, four qualified, two modified and two unchanged; one split control: 368 actual inverses, all fail K |
| Other-channel nonvacuity | Named n=53 graph: K=W=1, loss 1/54, capacity 1/6; eight shared columns, largest final load 11/216; group residual 215/24>2 |
| m=3 schedule boundary | Named n=39 graph: all 28 C outputs collide, complete W=251/246, full-withdrawal cap deficit 1/753; no Hall claim |
| Root algebra and issue checks | Exact rational identities, the q=28 values, positive-part/channel thresholds, mutable-format scan, frozen snapshots and protected Lean hash |

The fresh actual-F check derives and runs its own code before reading
the author's code. At its genuinely shared replacement column the full
baseline is 1/98, including the two unchanged competitors. Its total
increase is 56555591497/48380025441412 and its final load is
550229320491/48380025441412<9/49. This tests the complete baseline,
not only the two rows selected for restoration. The exact scope,
input hashes and execution are in
[FRESH_VERIFICATION.md](../audit/narayanan01/round39/FRESH_VERIFICATION.md).

A separate
[fresh structural review](../audit/narayanan01/round39/FRESH_STRUCTURAL_REVIEW.md)
independently checks the two structural certificates and runs exact
rational checks. It does not claim an independent execution of the
author's n=53/n=39 inverse inventories; the root separately reexecuted
those unchanged named diagnostics, with identical result hashes.
Neither fresh review found a P0/P1 mathematical defect on its stated
scope. No diagnostic enumerates graph orders, and the all-tour
conclusions follow from the symbolic inverse inventories.

The family reviewer did find a P2 proof-compression error in the first
main-text support classification: the one-U case must be separated
from the exactly-two-U segment argument. Section5.1 now does so.
The full first draft and finding are preserved in
REVIEWED_MANUSCRIPT_v1.json, and both reviewers checked the exact
corrective diff. The induced-support theorem was unchanged.

Two unreleased root algebra-check attempts used syntactic SymPy
equality on differently written equal expressions. The same check
draft also had an extra factor two in the m=3 gap before publication;
the correct gap is \((L-5)/(3(71L+5))\).
The failed script, logs and correction are preserved in
ROOT_symbolic_revision_record.json. The final symbolic check passes.
No issued mathematical claim relied on those failed assertions.

The following limits are part of the result:

- The missing-edge identity alone does not exclude a qualified
  no-exit row. Equations (39.35) attain its sharp threshold.
- The cyclic reserve needs (39.13)/(39.15). Failure of its estimate
  is not a demonstrated actual-column deficit, much less Hall failure.
- A positive other channel pays degree-four losses in the stated
  ranges, not arbitrary losses from every possible source class.
- The m=3 fixed-cap/full-withdrawal failure is only a boundary check;
  it is not the mathematical endpoint of this round.
- The seven-center result repairs the selected source union. It
  does not solve arbitrary F, k=3 competition, other negative
  sources, or unhandled nonempty residual paths.

The primary agent personally read #20–#26, all appendices and their
comment collections, and checked the issue collection for new items.
The latest remained #26 and all seven had zero comments at the read.
A still-live false ROUND28 §11 copy of the ROUND33 closure/scope
claim was found and corrected, with evidence in ISSUE_AUDIT.md.
Historical marked records are preserved. The Issue #26 object
with five C5s and three dominoes is an old R21 row; its target
recovers a different zero-domino R25 row.

Issue #20's build/CI gap remains genuine. Neither lean nor lake
is on PATH. **Lean, Lake, and CI were not run.** No new Lean
declaration or compiled theorem is claimed. Main.lean,
Narayanan01.lean, build/workflow files, protected main/CRIM refs
and Draft PR #5 are unchanged. No issue reply, closure, reset,
force-push or unrelated external contact was made.

## 10. First remaining mathematical obligation

The exact identity, cyclic reserve and positive-other-channel
theorem now cover explicit parts of R38's missing capacity problem.
The seven-center family also resolves a real no-exit root with
\(K_C=W=1\), zero other-channel degree and insufficient group
direct residual, by a complete different-root column inventory.

The first universal step still missing is a comparable **shared**
inventory for general dense weak-neighbor rows when:

- no-exit or insufficient-pattern roots are not paid by the proved
  same-actual-cycle normalization reserve;
- the operated channel already has \(K_C\ge1\), while the actual
  other-channel capacity \(\sum_{j\ne C}\gamma_{L_j}W_j\) is too
  small for the assigned combined loss;
- moving to another root can create mixed columns with several
  genuinely occupied inverse-cycle channels, or can land in
  another selected pool.

The seven-center proof used the very specific fact that the
new singleton has no neighbor in six retained blocks. That
exclusion is not true for arbitrary F. It cannot be replaced
by the formal \(1/7\) bound without a new inverse proof.

For independently divided residual outside capacities \(C_\rho\),
the still-required sufficient inequality is
\[
\sum_{t\in Z}\delta_t
\le\sum_\rho
\min\left\{C_\rho,\sum_{t\in Z}h_tf_{\rho t}\right\}
\quad\text{for every actual pool subset }Z.
\tag{39.41}
\]
This is already proved in §3's structural domain; elsewhere the
unproved part is obtaining the genuine shared capacities, not
writing the cut.

If a repair needs another root/channel or an intermediate pool,
use the complete joint residual network (36.4), with the same
actual row counted once. With all legal I edges allowed, the
unrestricted obligation remains
\[
\#\{s:N_I(s)\subseteq Z\}
+\sum_{g:P_g\subseteq Z}d_g\le |Z|.
\tag{39.42}
\]
No deficient actual u=1 cut is produced here. Failure of a chosen
root-cap scheme or mandatory preclear scheme does not imply
failure of (39.42); even such a failure would concern this
auxiliary source union, not automatically the main inequality.

General F, the remaining m=3 boundary, k=3, other negative
sources, and unhandled nonempty residual paths remain open.
