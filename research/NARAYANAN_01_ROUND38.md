# Narayanan round 38: exact selective withdrawal and dense weak-neighbor augmentation

Date: 2026-12-04 (UTC+8). Research branch:
narayanan-01-20261201. Actual local and remote starting HEAD:
eabf2d633bbf2084b5e18d83377278a647925631.

The only active target remains
\[
\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G)
\]
for every \(n\ge1\) and simple undirected G, in the symmetric 0/1 case.
Here \(F=\overline G\); H counts directed Hamilton vertex orderings,
reversal separately, without a last-to-first condition.
**The main conjecture remains open.**

## 1. Results, baseline, and exact scope

The actual HEAD, HANDOFF, ROUND37 §§3–9, ROUND36 §§2–5 and ROUND21/25
were read before continuation. No later remote round was present.

This round establishes three connected results.

1. The exact local condition for withdrawing only the necessary overload
   from independently certified old edges is
   \(\delta_t=(H_t+h_t-1)_+\le h_tA_t\). It is combined with explicit
   legal-pair exit capacities, one complete-row normalization, and actual
   shared output resources. It is not assumed that withdrawal is safe.
2. In an unbounded family with one deleted join in each of any positive
   fraction of K8 blocks, the full normalized direct residual of each
   Hamilton group is less than two. All dense weak-neighbor edges can
   nevertheless stay frozen while the certified edges repair the overload.
3. In a stronger unbounded family with four deleted joins in **every**
   block, some complete groups have no matching-complete-neighbor old
   edge anywhere in their occupied columns. Freezing those weak edges
   fails for every direct allocation. A newly proved, concrete same-root
   exit repairs them: one of two end matching pairs avoids the common
   missing-join vertex. All shared mixed columns are audited.

The third result handles actual dense weak-neighbor competition beyond
ROUND37's structural hypothesis; it is neither a full-join K8 repetition
nor a direct-slack C5 example. It does not establish that a change of root
or an intermediate-pool relay is necessary. Those harder cases remain
explicitly open in §10.

Both displayed graph families have a common table for **all originally
qualified ROUND21 rows and all ROUND25 rows on that graph**, including
every actual even tour, partition and retained direction. This enlarges
a particular source union; it does not prove the permanent inequality,
even on those graphs, because other negative-source classes remain.

Full derivations and actual-F diagnostics are in the
[selective ledger](../audit/narayanan01/round38/SELECTIVE_LEDGER_REVIEW.md),
[one-fault family](../audit/narayanan01/round38/PERTURBED_K8_REVIEW.md), and
[four-fault family](../audit/narayanan01/round38/MANY_FAULTS_REVIEW.md).
The [evidence index](../audit/narayanan01/round38/README.md) distinguishes
author calculations, independent review, and formalization.

## 2. The exact overload ledger

Keep the original ROUND21 gate. For an actual old row s with odd cycles
\(C_i\), retained even family E, and m matching pairs, put
\[
A_i=\Phi(E)+\frac{L_i+1}{2L_i},\qquad
w_i=\frac1{4L_iA_i},\qquad
K(s)=\sum_i\frac{(m-r_i/L_i)_+}{A_i}\ge1,
\]
where \(r_i=e_G(C_i,V(M))\) counts **missing F cross edges**.
Let \(\beta_{st}\) be its actual original I edge weights. Normalize the
complete actual row, over all its channels and roots, once:
\[
W_s=\sum_t\beta_{st},\qquad
f_{st}=\beta_{st}/W_s,\qquad
\sum_t f_{st}=1,\qquad f_{st}\le\beta_{st}.
\tag{38.1}
\]
The removed excess is already reflected in current column slack.
There is no second \(W_s-1\) budget.

An actual ROUND25 group fixes its selected induced odd support U and
every retained directed cycle. Its two actual U directions have the
same pool \(P_g\). The target's singleton plus all matching endpoints,
the induced-path/alternating-matching test and the selector recover
the group uniquely. Thus distinct pools are disjoint; old rows and
replacement columns need not be. An already admitted source direction
is counted once. Original R21 and R25 rows are disjoint by \(m\ge1\)
versus \(m=0\).

Let \(h_t\) be the proposed **new** aggregate flow, with
\(0\le h_t\le1\) and \(\sum_{t\in P_g}h_t=d_g\), where
\(d_g\in\{0,1,2\}\) is the number of
missing actual directions. For \(d_g=2\), assign \(h_t/2\) to each.
Let \(H_t\le1\) be the complete current load, including every frozen
competitor. After independently proving a joint exit certificate for
some actual old edges, put
\[
A_t=\sum_{\text{certified }(s,t)}f_{st},\qquad
B_t=H_t-A_t,\qquad
\delta_t=(H_t+h_t-1)_+ .
\tag{38.2}
\]
B includes every edge that is to stay frozen, not just a selected part
of the weak traffic.

Restrict withdrawal from a certified edge to \(0\le x_{st}\le h_tf_{st}\),
and freeze the other edges. Then the **exact local condition** is
\[
\boxed{\delta_t\le h_tA_t.}
\tag{38.3}
\]
Necessity is the sum of these actual reverse capacities. For sufficiency,
if \(\delta_t>0\), use
\[
x_{st}=\lambda_tf_{st},\qquad
\lambda_t=\delta_t/A_t\le h_t;
\]
if \(\delta_t=0\), withdraw nothing. The column finishes at
\[
H_t+h_t-\delta_t=\min\{H_t+h_t,1\}.
\tag{38.4}
\]
Its direct-to-sink part is \(h_t-\delta_t=\min\{h_t,1-H_t\}\), paid
from its original current residual.

Equivalent forms, useful for actual occupancy rather than formal slots, are
\[
B_t+(1-h_t)A_t+h_t\le1,
\qquad
(1-h_t)(1-H_t)\ge h_tB_t.
\tag{38.5}
\]
For a fixed good/frozen split the maximum locally allowed insertion is
\[
c_t^{\rm ins}=
\begin{cases}
(1-H_t)/(1-A_t),&A_t<1,\\
1,&A_t=H_t=1.
\end{cases}
\tag{38.6}
\]
A whole group with \(\sum_{t\in P_g}c_t^{\rm ins}<d_g\) defeats every
uniform or nonuniform allocation **under that frozen design**.
It is not an unrestricted Hall counterexample.

## 3. Structural exits are proved before withdrawals are chosen

Fix an actual old row, channel and root \(\rho=(s,i,v)\). Let x,y be
the two neighbors of v in its actual old cyclic order, and put
\(d=|N_F(v)\cap V(M)|\). A collision has \(d\in\{2,3,4\}\).
A type-j matching pair has j root neighbors.

The exact induced-path test gives the following pair types and true
collision-pair bound c:
\[
\begin{array}{c|c|c}
d&\text{pair types}&c\\ \hline
2&n_1=2,\ n_0=m-2&\le2\\
3&n_1=3,\ n_0=m-3&\le3\\
4&n_2=1,\ n_1=2,\ n_0=m-3&\le1 .
\end{array}
\tag{38.7}
\]
For \(d=2,m=3\), c is at most one. The two surviving root neighbors
are endpoints of an even induced path in different matching pairs;
this explains the d=3 and d=4 restrictions. The d=2 bound is the
ROUND28 fixed-endpoint lemma.

For an independently chosen candidate exit \(q=\{a,b\}\), count actual
legal cross patterns:
\[
\kappa_\rho(q)=
\mathbf1_{\{xa,yb\in F\}}+
\mathbf1_{\{xb,ya\in F\}}\in\{0,1,2\}.
\tag{38.8}
\]
Each gives two actual output directions. A type-j choice is outside
**every** R25 pool whenever \(d-j\ne2\), because the reconstructed
root-plus-matching support has the wrong root degree. If equality holds,
a separate full induced-support/selector proof is needed.

For type-1 exits the conservative shared increment cap is \(w_i/2\)
per actual edge. For type-0 exits it is \(2w_i\). Thus a selected set
of independently outside pairs supplies
\[
C_\rho=w_i\!\!\sum_{q\ {\rm type}\ 1}\kappa_\rho(q)
       +4w_i\!\!\sum_{q\ {\rm type}\ 0}\kappa_\rho(q).
\tag{38.9}
\]
This is a cap on the total loss at this root/channel, over **all** pools.
A sufficient certificate, checked before any withdrawal, is
\[
\sum_{t\ {\rm certified\ at}\ \rho}h_tf_{st}\le C_\rho.
\tag{38.10}
\]
Restore the eventual smaller loss proportionally to the selected
actual-edge caps. Summing the losses over all \((i,v)\) restores one
actual row exactly once.

Here is the shared-column justification. At an actual output z, actual
even cycle R of length q, and singleton v, write
\[
\epsilon_j=\mathbf1_{\{vr_j\in F\}},\qquad
a_j=\epsilon_{j-1}\epsilon_{j+2},\qquad
w_R=\frac1{4(q-1)\Phi(E_z)}.
\]
A usable adjacent block has at most two old directions, of baseline
\(w_R\) each. A missing borrowed endpoint claims an adjacent invalid
block. That invalid block has at most two usable claimants; divide its
total resource \(2w_R\) across the actual claimants and both old
directions. This gives at least \(w_R/2\) per edge. Two missing borrowed
endpoints claim two distinct exclusive invalid blocks, giving \(2w_R\)
per old direction. Summing over actual cycles gives
\[
\text{all unchanged I baselines}+\text{all allocated increments}
 \le\sum_{R\in E_z}2|R|w_R=1.
\tag{38.11}
\]
The resource is indexed by the actual column, actual cycle and actual
invalid block, never by the originating pool. Different roots in one
row have different singletons; different channels retain different odd
families. Hence its restoration recipes cannot spend one actual edge
twice.

This cap proof assumes normalized I baselines below their original
weights and unspent resources. For already modified tables, subtract
previous claims and include all frozen non-I load in the actual output
ledger. Existing R25 traffic cannot enter the proved outside columns;
it cannot be silently dropped at pool columns. The graph-family
theorems below jointly recompute the entire R25 family once, starting
with the full normalized original-I table.

The recorded target-spectrum exclusions are unchanged: singleton residual
path, at least four retained odd cycles and a long even cycle separate this
layer from the old one-odd/modern rows, triangle-split outputs and the
recorded nonempty-path extensions. Connected F excludes the independent
odd-component extension. Any genuinely additional same-spectrum traffic
must be put into the full current ledger; these graph-family theorems do
not assert safety after adding an unspecified frozen table.

For uniform two-direction groups,
\[
h_m=\frac2{2m-1},\qquad
\ell_\rho\le \frac{4c h_m w_i}{W_s}.
\tag{38.12}
\]
In particular, for d=4 one type-1 pair with **both** legal patterns
already suffices: its four outputs supply \(2w_i\), while
\(4h_mw_i/W_s\le8w_i/5<2w_i\). Matching-complete cyclic neighbors are
not necessary. For d=3,m≥4, one legal pattern on one type-0 pair
supplies \(4w_i>24w_i/7\). A useful structural sufficient condition
for that one pattern is fewer than \(2n_0\) missing x/y-to-type-0
cross edges: two patterns per pair are killed at most once per missing
edge. For d=3 or 4 this is ensured by a total at most \(2m-7\).

The general d=2 single-pair statement needs care:
m=4,c=2,W=1 gives loss bound \(16w_i/7>2w_i\).
No such unsupported corollary is used below.

## 4. A common missing-join vertex does not create hidden odd supports

Both families below have the following architecture. Take an induced
\(U=C_N\), B disjoint K8 blocks, and four induced C5 satellites, each
attached to \(u_0\in U\) by one bridge. There are no edges between blocks.
Every block is F-joined to U except for an arbitrary specified set of
edges \(u_0z\). Give U labels before all satellite labels.

**Support lemma.** The only induced odd cycles of length at least five
are U and the four satellites, regardless of which joins incident with
\(u_0\) were deleted.

A bridge belongs to no cycle. For an induced core cycle Q containing a
block vertex, let a be its number of U vertices. If a≥4, each block
vertex sees at least a−1≥3 vertices of Q, impossible. If a=3, the
U vertices must be \(u_0,x,y\), and every block vertex must miss \(u_0\)
and see x,y. The root \(u_0\) must have x,y as its two cycle neighbors.
One block vertex then closes a C4; a second makes x,y have degree at
least three. If a=2, a segment between the two U vertices lies in one
clique and has at most two block vertices. A segment \(x-a-b-y\) with
two requires both nonconsecutive joins xb and ya to be missing.
That would require the distinct U vertices x and y both to equal
\(u_0\), impossible. The cycle therefore has at most four vertices.
With a=1 the remaining segment lies in one clique, forcing a chord in
length at least four; with a=0 it lies entirely in a clique.

A full R25 cover must use all four C5 satellites as odd cycles; no even
cover can fill a satellite and no cycle crosses its bridge. Odd k≥5
then forces U as the fifth induced odd support. The selector chooses U.
The remaining cover in each K8 is C8 or C4+C4. Hence there are exactly
\[
\bigl(7!+\tfrac12\binom84(3!)^2\bigr)^B2^4
 =6300^B2^4
\tag{38.13}
\]
two-row groups, of which \(5040^B2^4\) use one Hamilton C8 per block.
This counts every directed tour and every satellite direction separately.

At a Hamilton pool column with root v, let \(D_v\) be the unique
consecutive matching of U−v. Every I inverse chooses an actual block
C8, one adjacent pair p, and one of the two directions of the old
C7 consisting of v and the complementary six-vertex path. Its matching
is \(D_v\cup\{p\}\). The four satellite channels have at most one F edge
to that matching. Their actual I degrees and positive K contributions
are zero, including when a bridge ends at a matching U vertex.

Every pool-incident row has exactly four pool outputs, all releasing
that unique U root v and borrowing that complementary block pair p.
All four are legal because its two cyclic neighbors lie in the same
clique as p. Any other borrow changes the reconstructed support away
from U. Every other old K8 root has matching degree at least 2m−1 in
the families below, greater than four; satellite channels are inactive.
The two cross patterns and two output directions yield four different
tour groups. The row is still one row, not four accounts.

## 5. One deleted join per defective block: exact occupancy and selective success

For integers t≥1 and \(1\le r\le B\), put
\[
B=5t+1,\quad m=4t+1,\quad N=8t+1,\quad
S=5m+4=20t+9=4B+5.
\tag{38.14}
\]
In r chosen blocks delete one edge \(u_0z_i\). This has \(48t+29\)
vertices. In a Hamilton pool
\[
\Phi=4B/7,\qquad w=1/(16B).
\]

The complete inverse computation gives three kinds of qualified actual
rows. The edge in the last column has already been normalized by the
complete W:
\[
\begin{array}{c|c|c|c|c}
 &K&D&W&f\\ \hline
\text{base}&S/(4B)&4S&S/(4B)&1/(4S)\\
\text{low}&(S-1)/(4B)&4(S-1)&(S-1)/(4B)&1/[4(S-1)]\\
\text{corrected}&(S-1)/(4B)&4S-2&(S-\tfrac12)/(4B)&1/(4S-2).
\end{array}
\tag{38.15}
\]
A deleted join crossing old C×M adds one to the G count. Normally it
removes four actual I outputs. If z is two cyclic steps from v in the
old C7 and the matching partner of \(u_0\) is already a G-neighbor of v,
one lost pattern was already illegal; only two outputs disappear.
This is the corrected W>K row, not extra unspent mass.

At roots \(v\ne u_0\), the partner of \(u_0\) in \(D_v\) is adjacent
to v exactly when \(v=u_0\pm2\). A defective block has the following
complete inverse-direction inventory:
\[
\begin{array}{c|r|r|r|r}
v&\text{base}&\text{low}&\text{corrected}&\text{unusable}\\ \hline
u_0&8&4&0&4\\
u_0\pm2&4&12&0&0\\
\text{other }v&4&8&4&0.
\end{array}
\tag{38.16}
\]
A clean block contributes sixteen base rows. These counts follow from
the positions of the unique defective vertex among adjacent blocks,
path endpoints and second-from-end positions. They hold for every
actual C8 tour and both directions, without an averaging convention.

Summing all qualified normalized inverses gives
\[
\begin{aligned}
H_0&=1-\frac5S-\frac{r(S-2)}{S(S-1)},\\
H_{\pm2}&=1-\frac5S+\frac{3r}{S(S-1)},\\
H_{\rm gen}&=1-\frac5S+
 \frac{r(5S-3)}{S(S-1)(2S-1)}.
\end{aligned}
\tag{38.17}
\]
If at least s≥1 blocks split into C4+C4, then
\(7\Phi=4B+16s/3>S\). An inverse through a cycle of length
a∈{4,8} has
\[
K\le \frac{(a-3)m+4}{(a-1)\Phi}
 \le\frac{S}{7\Phi}<1.
\]
Every split-pool inverse fails the **original** gate, even when W>K.
There is no qualified I load in any split pool.

There is one center root, two exceptional roots and N−3 generic roots.
The **entire** Hamilton group's direct residual is
\[
\boxed{\mathcal R_1
=2-\frac{13}{S}
 +\frac{r(61S-44)}{5S(S-1)(2S-1)}<2.}
\tag{38.18}
\]
The largest value over r occurs at \(r=B=(S-5)/4\), where
\[
2-\mathcal R_1=
\frac{459S^2-431S+40}{20S(S-1)(2S-1)}>0.
\tag{38.19}
\]
Thus a nonuniform direct placement fails too.

At every \(v\ne u_0\), the actual C8 word is all ones, hence
\(b_R=8>(1-h)8\), where h=2/N. Exactly four old directions per
defective block have z as an actual cyclic neighbor of v. That z misses
matching vertex \(u_0\). Freeze all these dense weak-neighbor edges:
\[
B_v=\frac r{S-1},\qquad A_v=H_v-\frac r{S-1}.
\tag{38.20}
\]
For r=B this frozen load tends to 1/4, so it is a positive fraction.

At \(u_0\), a defective C8 has one zero and six usable blocks; it is
sparse because N≥9. Freeze that entire channel, and put
\(A_0=4(B-r)/S\). The actual sparse reserve proves
\(A_0+(H_0-A_0)/(1-h)\le1\).
For \(v\ne u_0\), the worst case is \(v=u_0\pm2,r=B\), and
\[
1-H_v-h+hA_v
\ge
\frac{24S^2-351S+115}{4S(S-1)(2S-13)}>0.
\tag{38.21}
\]
The numerator is positive for S≥29. Equations (38.3)–(38.4) therefore
give the minimal selective withdrawal; when \(r=B,A_0=0\), also
\(\delta_0=0\).

Every changed row has d=4 and matching-complete cyclic neighbors.
Its two type-1 U pairs give eight legal directed outside outputs.
Its complete loss over its four groups is
\(\ell_s=4\lambda_v/D_s\); restore \(\ell_s/8\) to each output.
Every output's remaining root degree is three. The increment is at most
\(hw/(2W_s)\le w/9<w/2\).

There is also a direct full-column audit. An increased column has one
mixed C8 with six block vertices and two U vertices. Its word has seven
ones and one zero, hence at most twelve inverse directions. All other
B−1 cycles contribute at most sixteen each. The full unchanged normalized
I load is at most \(1-4w\). An increased ancestor must consume this mixed
cycle and borrow its unique two-U pair; otherwise it is not a pool-incident
row. Only the two original old C7 directions can increase this column,
together by at most hw. Thus its complete final load is at most
\[
1-4w+hw<1.
\tag{38.22}
\]
This proves simultaneous coverage of all groups and all original qualified
I rows while freezing every weak edge. No outside competitor is discarded
on an unverified K assertion.

The stronger construction below shows why this successful frozen design
must not be mistaken for a universal theorem.

## 6. Four missing joins in every block: all original gates and all tours

Take a different parameter choice:
\[
m=4t,\quad B=5t,\quad N=8t-1,\quad
S=5m+4=20t+4=4B+4,\qquad t\ge1.
\tag{38.23}
\]
In **each** block choose four vertices \(Z_i\), and delete exactly its
four joins \(u_0z\), \(z\in Z_i\). Keep the common architecture of §4.
There are \(n=48t+19\) vertices. The support lemma applies unchanged,
so all \(6300^B2^4\) groups and all source directions are known.

For a Hamilton-pool actual inverse at \(v\ne u_0\), let p be its
adjacent borrowed pair and define
\[
e=4-|p\cap Z_i|,\qquad
\kappa=\#\{\text{vertices of }Z_i\text{ two cyclic steps from v in old C7}\}.
\]
Let \(\eta=1\) when the partner of \(u_0\) in \(D_v\) is not F-adjacent
to v, and zero otherwise. Then, on **every actual tour**,
\[
\boxed{
r_C=2m-4+e,\quad
K=\frac{S-e}{S-4}\ge1,\quad
D=4(S-e)+2\eta\kappa,\quad
W=\frac{D}{4(S-4)},\quad f=\frac1D.
}
\tag{38.24}
\]
Here \(2\le e\le4\), \(0\le\kappa\le2\), and \(\eta=0\) exactly
at \(v=u_0\pm2\). All sixteen inverse directions per block exist.
Original qualification uses K, not the possibly larger W.

The complete G-cross-edge count is transparent. Root v misses 2m−4
matching vertices. Each of the e defective block vertices in old C
misses just matching vertex \(u_0\). No other old vertex misses a
matching vertex. A double-G pattern can therefore only use one such
defective vertex and v as the two cyclic neighbors of its released
root, with the pair containing \(u_0\). It occurs exactly when the
defective vertex is two cyclic steps from v and v misses the other
end of that pair. Thus \(H_{GG}=\eta\kappa\), and
\(D=4(7m-r_C)+2H_{GG}\), proving the actual full degree in (38.24).

At \(v=u_0\), an adjacent block p is usable exactly when the two
endpoints of its complementary path lie outside \(Z_i\). Put
\(a=|p\cap Z_i|\). Every such usable inverse instead has
\[
r_C=2m-4+a,\quad
K=\frac{S-a}{S-4}\ge1,\quad
D=4(S-a),\quad W=\frac{S-a}{S-4}.
\tag{38.25}
\]
All missing C-to-M edges are now incident with the old root \(u_0\);
the other old vertices see the entire matching. Hence no double-G
correction occurs. Both old directions remain distinct.

These equations include every root of each old row in D. The four
satellite channels are inactive, rather than being dropped before
normalization. A split pool has
\[
7\Phi=4B+16s/3=S-4+16s/3>S\qquad(s\ge1).
\]
As in §5, every inverse through either C4 or C8 then has \(K<1\).
No split pool has qualified I load. These statements cover every
partition and every directed tour, not only the witness chosen next.

## 7. A genuine group deficit with no old complete-neighbor edge

In each block select any actual C8 that alternates its four Z vertices
with its four other vertices. There are \(3!\,4!=144\) such actual
directed tours per block, rotation identified and reversal separate.
Thus the following calculation applies to \(144^B2^4\) complete groups.

At \(v=u_0\), the root word alternates zero and one. The two endpoints
of a complementary three-edge arc are in opposite parity classes,
so \(b_R=0\) in every block. The complete qualified load is zero.

At every \(v\ne u_0\), the root word is all ones: \(b_R=8\) is dense.
Every adjacent pair p has exactly one Z endpoint, so e=3; exactly one
of the two old distance-two positions belongs to Z, so \(\kappa=1\).
Each old C7 has exactly one defective cyclic neighbor of v.
Since \(u_0\) is a matching endpoint, **none** of these actual incoming
old edges has two matching-complete cyclic neighbors.

All \(16B\) actual inverse directions pass the original gate:
\[
K=\frac{S-3}{S-4}>1.
\]
Their exact normalized column loads are
\[
H_0=0,\qquad
H_{\pm2}=\frac{16B}{4S-12}=\frac{S-4}{S-3},\qquad
H_{\rm gen}=\frac{16B}{4S-10}=\frac{2S-8}{2S-5}.
\tag{38.26}
\]
They are close to one, but their nonzero normalization losses have not
been ignored.

The entire group's direct residual is
\[
\boxed{
\mathcal R_4
=1+\frac{3(N-3)}{2S-5}+\frac2{S-3}<2,
}
\tag{38.27}
\]
because
\[
\boxed{
2-\mathcal R_4
=\frac{4S^2+27S-127}{5(S-3)(2S-5)}>0
\quad(S\ge24).
}
\tag{38.28}
\]
In fact \(\mathcal R_4\to8/5\), so the group deficit does not disappear
with graph size.

If the good class contains only ROUND37's matching-complete-neighbor
edges, then \(A_t=0\) at **every** column of this group. Its maximum
restricted insertion sum (38.6) is precisely \(\mathcal R_4<2\).
Thus freezing all weak edges fails even after a nonuniform reassignment
of the two new rows. This is a real graph and a real normalized
group-capacity deficit for that restricted design; it is not a
counterexample to unrestricted legal-I Hall.

For the named t=1 graph, n=67 and N=7:
\[
(H_0,\ldots,H_6)
=(0,\ 40/43,\ 20/21,\ 40/43,\ 40/43,\ 20/21,\ 40/43),
\]
\[
\mathcal R_4=1241/903,\qquad 2-\mathcal R_4=565/903.
\tag{38.29}
\]
All visible roots are included, including the entirely free center column.

## 8. Strict repair of the weak edges, with one actual column ledger

The missing-join pattern supplies an exit even though the cyclic
neighbors are not matching-complete.

### 8.1 Deterministic four-output choice for every affected actual row

At \(v\ne u_0\), its old matching contains exactly two type-1 U pairs,
one at each endpoint of U−v, and the block pair p is type 2. At most
one of these two U pairs contains \(u_0\). Choose the least of those
that do not contain \(u_0\), under the fixed vertex order.

Every block vertex is F-adjacent to both endpoints of this q. Hence
both cross patterns using the actual old cyclic neighbors x,y are
legal, and each has two distinct directions: four actual outputs.
The remaining root degree is \(4-1=3\), so these outputs lie outside
every R25 pool. This proves the exit independently of the overload.

At \(v=u_0\), the usable old cyclic neighbors x,y are outside \(Z_i\)
and are matching-complete. If \(d=2\) or 4, choose one of the two
type-1 U pairs. If \(d=3\), choose an interior type-0 U pair;
there are m−3≥1 such pairs. Again both patterns and both directions
are legal. The remaining degree is respectively 1 or 3, never two.
Every affected row has its one collision pair p and exactly four pool
outputs, including these center-root cases.

The choices depend on the actual undirected support/matching data,
not on the orientation of the old C7 or the name of an originating
pool. The four outputs themselves retain both actual directions.

### 8.2 Withdraw only the actual overload

Now every pool-incident old edge has the proved certificate above.
At every Hamilton pool column set
\[
h=2/N,\qquad
\delta_t=(H_t+h-1)_+,\qquad
\lambda_t=
\begin{cases}\delta_t/H_t,&H_t>0,\\0,&H_t=0.\end{cases}
\tag{38.30}
\]
Since \(H_t\le1\), automatically \(0\le\lambda_t\le h\).
Withdraw \(x_{st}=\lambda_tf_{st}\) from its actual old edges and
insert h. This uses (38.3) with the **newly proved** good class
\(A_t=H_t\), not a circular declaration that weak edges can move.

For an affected old row s its four pool targets may have different
tour words and different \(\lambda_t\). Sum them before restoring:
\[
\ell_s=\sum_{t\in P(s)}\lambda_t f_{st}
 \le \frac{4h}{D_s}
 =\frac{4hw}{W_s}.
\tag{38.31}
\]
Add \(\ell_s/4\) to each of its four chosen outside outputs.
The actual row remains exactly one. The per-edge increment is
\[
\ell_s/4\le hw/W_s\le2w/7<w/2,
\tag{38.32}
\]
since m≥4. Type-0 outputs have the larger \(2w\) cap.
Nothing assumes that the four originating groups have separate row
or output reserves.

### 8.3 Exhaust all increased ancestors and protect every unchanged one

Each increased actual column contains one mixed C8 with six vertices
from one block and two U vertices from q. It has at least one root
nonneighbor on this cycle, since q is type 0 or 1. One zero invalidates
two distinct adjacent blocks. Consequently, with the same
\(w=1/(16B)\),
\[
H_{\rm base}
\le [12+16(B-1)]w=1-4w.
\tag{38.33}
\]
This bounds the full normalized load of **all** original qualified I
ancestors. It includes every unchanged even-cycle channel and both
directions; no extra K exclusion is assumed.

An ancestor receiving an increment must itself have a pool edge.
It must therefore consume the unique mixed cycle: consuming any
other cycle would leave a mixed cycle in its retained even family,
which is impossible for a pool-incident row in §4. Its old C7 has
only v from U, so the borrowed block must be the mixed cycle's unique
two-U pair q. The remaining actual path reconstructs precisely the
two old C7 directions. No other row can receive an increment here.

Both of these actual rows may indeed increase the same column.
Their combined increase is at most \(2hw\), charged once, so
\[
\boxed{H_{\rm final}\le1-4w+2hw<1.}
\tag{38.34}
\]
Every missing-block resource, every original baseline, and the two
increased directions belong to this one actual target.

All Hamilton pool columns finish at \(\min\{H_t+h,1\}\).
All split pool columns have old load zero and receive h directly.
Every other column is unchanged or is one of the audited mixed columns.
Every old row remains one; each group sends Nh=2 and divides it equally
between its two actual source rows.

**Theorem.** On every four-fault graph (38.23), all original
\(K\ge1\) ROUND21 rows and all ROUND25 rows have a simultaneous
unit-row, at-most-unit-column table on their actual legal edges.
This covers all \(6300^B2^4\) groups, every actual tour and partition,
and all retained directions. Its explicit residual paths verify the
unrestricted legal-I cuts for this source union. The theorem is not
the arbitrary-G permanent inequality.

## 9. Evidence, failed routes, and formalization boundary

The analytic arguments above cover all parameter values and actual
directed identities. Finite diagnostics are separate evidence:

| Actual-F diagnostic | Named scope | Observed exact result |
| --- | --- | --- |
| One-fault, t=1,r=1 | n=77, all nine roots of a group, an additional actual tour, split pools, full I rows and shared outside columns | direct residual 24055/15428; deficit 6801/15428; 48 outside columns audited |
| One-fault, t=1,r=6 | n=77, every block defective, the same complete inverse/row checks | direct residual 12315/7714; deficit 3113/7714; 40 outside columns audited |
| Four-fault, t=1 | n=67; all 70 local four-mark words on one block, four root cases, all seven roots of an alternating group | 3,600 old-direction row records, 31 local signatures (11 distinct K/D/W triples); residual 1241/903 |
| Four-fault shared outputs | 124 actual replacement columns, all their qualified original inverses, complete actual row normalizations | exactly two increased old directions per column; largest observed final load 5503/176060 |

The 70 local words are fixed finite checks of the symbolic tour-position
formula, not a sweep over graph order or evidence from which the
unbounded theorem is extrapolated. The scripts construct actual F edge
sets, recover actual inverse sources, evaluate K from G cross counts,
and compute W by the complete legal I output set before comparing the
analytic formulas. Root independently expanded the rational identities.
A fresh verifier uses independent code rather than importing the author
checker; its exact inputs, verdict and execution records are retained
in the [audit directory](../audit/narayanan01/round38/README.md).

The following routes are recorded with their limits.

- **One-fault perturbation as a route requiring weak-edge movement:**
  it fails to force such movement. Even a limiting quarter of dense weak
  load can remain frozen by (38.21). It remains a valid strict extension
  of the previously stated hypothesis, with real group-level competition.
- **Freeze all weak edges universally:** disproved for the selected
  allocation design by (38.27)–(38.29), on an unbounded real graph family.
  The counterexample concerns that design, not unrestricted Hall.
- **Use K as the complete normalization W:** invalid. The explicit
  \(\eta\kappa\) double-G term changes D and hence the normalized
  column load. It is already spent inside W, not a second reserve.
- **Demand matching-complete neighbors for any same-root repair:** too
  strong. Avoiding the one common fault vertex gives a legal safe pair
  even when every competing incoming edge is weak.
- **Infer necessary cross-pool relays or other-root operations from
  the four-fault example:** not established. Its proved repair still
  uses the same root and shared mixed outside columns. No claim of
  necessary intermediate-pool routing is made.
- **Treat an output cap once per pool, or add row excess after
  normalization:** invalid. Equations (38.31)–(38.34) show exactly
  where the single actual row and column accounts are used.

No new Lean statement or compiled result is claimed. Neither lean nor
lake was available on the execution PATH. **Lean, Lake, and CI were not
run.** Narayanan01.lean and the existing build/workflow files are unchanged.
These finite Python diagnostics are not Lean proofs.

## 10. First remaining mathematical obligation

The complete-neighbor condition is no longer the right boundary:
some dense weak edges can be frozen using actual normalization slack,
and other dense weak edges have proved legal pairs despite failing that
condition. What remains is the actual shared capacity beyond those
certificates.

For a proposed current-table allocation, let \(\mathcal P\) be the
union of actual selected pool columns. Independently choose outside
outputs and divide their shared actual resources first. Let \(C_\rho\)
be the resulting remaining capacity for root/channel
\(\rho=(s,i,v)\), and let \(f_{\rho t}\) be that root's actual old
edge weight at t (zero if absent). Permit withdrawal
\(x_{\rho t}\le h_tf_{\rho t}\). If the advance bound (38.10) is
unavailable, the exact condition for these **chosen root capacities**
is
\[
\boxed{
\sum_{t\in Z}\delta_t
\le
\sum_\rho
\min\!\left\{
 C_\rho,\ \sum_{t\in Z}h_tf_{\rho t}
\right\}
\quad\text{for every }Z\subseteq\mathcal P.
}
\tag{38.35}
\]
This follows from the network with pool demand \(\delta_t\), pool-to-root
capacity \(h_tf_{\rho t}\), and one root-to-sink capacity \(C_\rho\).
It uses every actual row/root loss and every already divided output
resource once. With (38.10), (38.3) supplies a concrete solution;
the graph families above establish the capacities structurally.

The first still unproved universal step is to obtain enough **actual**
qualified, normalized, jointly usable exits to satisfy (38.3) and
(38.10), or the sharper (38.35), on dense weak-neighbor configurations
not controlled by the common-fault-vertex or local-deficit arguments.
Original K≥1 does not itself force even one such same-root pair:
ROUND37's exact dense C5 obstruction remains relevant to that inference.
Its direct slack does not settle the competitive case.

Failure of (38.35) is still only failure of the specified root-output
certificate. Mass might move to another root/channel of the same row,
use other legal output columns, or pass through an intermediate pool.
The true unrestricted obligation is the deduplicated all-legal-I cut
\[
\#\{s:N_I(s)\subseteq Z\}
 +\sum_{g:P_g\subseteq Z}d_g\le |Z|
\quad\text{for every actual target set }Z,
\tag{38.36}
\]
or (36.4) with the complete current/frozen ledger. No genuine deficient
cut with u=1 is produced in this round. Neither restricted failure above
is represented as a counterexample to (38.36), much less to the main
permanent/Hamilton inequality.

General F, the remaining m=3 boundary cases, k=3 competition, other
negative sources, and unhandled nonempty residual paths remain open.

## 11. Issues and protected publication boundary

The primary agent personally fetched and read the full current bodies,
appendices and complete comment collections of #20–#26 and checked the
repository collection for newer items. No newer issue or comment was
present at the initial check. The
[issue audit](../audit/narayanan01/round38/ISSUE_AUDIT.md) records the
independent arithmetic, source-domain and formatting checks and the
final prepublication refresh.

The five-C5/three-domino issue-26 example remains correctly identified
as an old ROUND21 row; its R25 inverse is a different zero-domino row.
No old scope correction is counted as the mathematical endpoint here.
The existing mutable repairs were retained; historical/frozen originals
were not silently rewritten. Issue #20's Lake/CI integration gap remains
open and no new verification claim hides it.

Only the designated research branch is published. main, CRIM, Draft
PR #5, issues and frozen evidence are unchanged. There is no reset,
force-push, issue reply or closure, or unrelated external contact.
