# ROUND38 selective withdrawal and actual-output ledger

## Status, scope, and source snapshot

This is an independent derivation for the ROUND38 drafter, not a fresh-context
verification of the eventual ROUND38 text. The adversarial-spec-verification
skill is used to separate proved statements, diagnostic checks, and remaining
obligations. The assigned task explicitly includes deriving the extension.

The starting commit inspected was
`eabf2d633bbf2084b5e18d83377278a647925631`, on
`narayanan-01-20261201`. Relevant source hashes were:

| Source | SHA-256 |
| --- | --- |
| `research/NARAYANAN_01_ROUND21.md` | `32d36e812c8459f394f013cad0dae6d17d09833884f46c6b4e6d1185b226d25c` |
| `research/NARAYANAN_01_ROUND25.md` | `fe4d83b02653843b5836b34bbf829b78f066acd35deefc0bab1f28e274cf703d` |
| `research/NARAYANAN_01_ROUND35.md` | `880f94064298a8f3e36108e4fc5873147aac85bfd311fd104a46ec81c9972255` |
| `research/NARAYANAN_01_ROUND36.md` | `fee706fcdc15583e79548846d4e54c6d4222935cace7e763a93a5e86b698196a` |
| `research/NARAYANAN_01_ROUND37.md` | `b959cf1e39643eb8d3c81a19d8dcc75b6e82f5b120c7d77fd0769a9c87c84e86` |

The fixed problem is still
\(\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G)\), with directed
Hamilton vertex orderings counted separately from their reversals and no
last-to-first condition. Here \(F=\overline G\). None of the following proves
that arbitrary-\(n\) conjecture or covers every negative source.

The main new result is an explicit selective-repair theorem. It retains every
uncertified old pool edge, withdraws only the exact overload, and restores all
withdrawn mass using one actual shared column ledger. The exit criterion is
strictly weaker than requiring both cyclic neighbors to be matching-complete.

## 1. Fix the table before deciding what can move

For each selected original ROUND21 actual source row \(s\), retain the original
qualification \(K_k(s)\ge1\). Write its original edge weights as
\(\beta_{st}\), its complete mass as \(W_s\), and normalize exactly once:

\[
 f_{st}=\beta_{st}/W_s,\qquad \sum_t f_{st}=1,\qquad f_{st}\le\beta_{st}.
 \tag{S1}
\]

All channels, roots, actual old directions, and legal actual outputs belong to
this same normalization. No further \(W_s-1\) reservoir remains.

Select actual ROUND25 groups, retaining their actual directed spectator data
and original selector. Their pools \(P_g\) are pairwise disjoint: the target's
singleton, all matching endpoints, induced-cycle test, alternating matching,
and selector reconstruct the group. This does not make its old ancestors or
outside replacement columns private.

Let \(d_g\in\{0,1,2\}\) be the number of genuinely new directions in group
\(g\), after removing any already admitted actual source. Specify actual new
aggregate weights

\[
 0\le h_t\le1,\qquad \sum_{t\in P_g}h_t=d_g.
 \tag{S2}
\]

For two new directions, each receives \(h_t/2\). For one new direction, that
direction receives \(h_t\). ROUND21 has \(m\ge1\); original ROUND25 has
\(m=0\), so those original source families are disjoint. Previously admitted
ROUND25 rows are still counted once in the current table and are not demanded
again.

At every pool column \(t\), define \(H_t\) to be its **full current load**,
including all frozen rows and all other same-column traffic. Assume the
current table is feasible, so \(0\le H_t\le1\). Designate a set of actual
old pool edges as good only after certifying their joint exits below. Put

\[
 A_t=\sum_{s:(s,t)\text{ good}} f_{st},\qquad B_t=H_t-A_t.
 \tag{S3}
\]

Thus \(B_t\) is all frozen mass, including any weak-neighbor edge without an
independent exit proof. Neither \(H_t\) nor \(B_t\) is only the load of the
rows one would like to move.

## 2. Exact minimal withdrawal at a pool column

Restrict each good withdrawal to

\[
 0\le x_{st}\le h_t f_{st},
 \qquad x_{st}=0\text{ on every nongood edge}.
 \tag{S4}
\]

For the prescribed insertion \(h_t\), the minimum possible withdrawal is

\[
 \delta_t=(H_t+h_t-1)_+.
 \tag{S5}
\]

The exact local criterion is

\[
 \boxed{\delta_t\le h_t A_t.}
 \tag{S6}
\]

Necessity follows by summing (S4). For sufficiency, if \(\delta_t=0\), take
all withdrawals zero. Otherwise \(A_t>0\), and set

\[
 x_{st}=\frac{\delta_t}{A_t}f_{st}\quad\text{on good edges}.
 \tag{S7}
\]

Then \(\delta_t/A_t\le h_t\le1\), so no edge is withdrawn beyond its
current mass. The final load is

\[
 H_t+h_t-\delta_t=\min\{H_t+h_t,1\}.
 \tag{S8}
\]

This minimizes total withdrawn mass for the fixed \(h_t\), column by column.
In residual-flow language the column sends exactly \(\delta_t\) back to
old rows and exactly

\[
 h_t-\delta_t=\min\{h_t,1-H_t\}
 \tag{S9}
\]

directly to its existing residual. The direct part is paid from current
slack; it is never paid from capacity that restoration is supposed to create.

Since \(A_t\le H_t\le1\), (S6) has useful equivalent forms:

\[
 H_t+h_t-1\le h_tA_t,
 \qquad B_t+(1-h_t)A_t+h_t\le1,
 \tag{S10}
\]

\[
 \boxed{(1-h_t)(1-H_t)\ge h_t B_t.}
 \tag{S11}
\]

The last form says exactly how much genuine current slack is needed to keep
the bad mass untouched. If \(H_t=1\) and \(B_t>0\), every positive insertion
fails this particular restricted design. This observation is not a Hall
obstruction and does not prove that the bad mass has no legal rerouting.

ROUND37's sparse/dense theorem is a special case: take sparse-cycle load to
be \(B_t\), and all certified nonsparse load to be \(A_t\). Its inequality
\(A_t+B_t/(1-h_t)\le1\) is exactly (S10). The present test can also hold
with dense frozen edges when normalization or other actual missing inverse
slots supply enough full-column slack.

## 3. Structural exit capacities at one actual root

Fix an old row \(s\), operated actual odd cycle \(C_i\), root \(v\), and
its two neighbors \(x,y\) in that actual cyclic order. Let

\[
 w_i=\frac1{4L_iA_i},\qquad d=|N_F(v)\cap V(M)|.
\]

Only the root/channel label \(r=(s,i,v)\) is used below; one old row may
have many such labels. A genuine ROUND25 collision forces \(d\in\{2,3,4\}\).
Let \(c_r\) be the number of matching pairs that actually produce one or
more selected pool outputs at that root. The actual collision argument in
ROUND37 §4 gives:

| \(d\) | Matching pair types forced by a collision | Bound on \(c_r\) |
| --- | --- | --- |
| 2 | two type-1 pairs and \(m-2\) type-0 pairs | \(c_r\le2\), and \(c_r\le1\) if \(m=3\) |
| 3 | three type-1 pairs and \(m-3\) type-0 pairs | \(c_r\le3\) |
| 4 | one type-2 pair, two type-1 pairs, \(m-3\) type-0 pairs | \(c_r\le1\) |

A type-\(j\) pair has exactly \(j\) root neighbors. The two root neighbors
left by a genuine collision are the endpoints of an induced even path and
belong to different matching pairs. For \(d=3\), the borrowed pair has type
1; a surviving type-2 pair would put both endpoints in the same pair, which
is impossible. For \(d=4\), the collision must borrow the unique type-2
pair. The \(d=2\) two-candidate bound is the fixed-endpoint induced-path
lemma already used in ROUND37; the \(m=3\) improvement also follows because
there is only one type-0 pair.

For a candidate exit pair \(q=\{a,b\}\), define the **actual legal pattern
count**

\[
 \kappa_r(q)=\mathbf1_{xa,yb\in F}+\mathbf1_{xb,ya\in F}\in\{0,1,2\}.
 \tag{S12}
\]

Each legal pattern gives two distinct actual directed even-cycle outputs.
The two patterns, when both legal, give different actual cycles. No graph
automorphism or reversal identifies those columns.

If \(q\) has type \(j\), the remaining matching gives root degree \(d-j\).
Consequently every such output is outside **all** ROUND25 pools whenever

\[
 d-j\ne2.
 \tag{S13}
\]

Indeed, the uniquely recovered root-plus-matching support cannot be an
induced cycle unless the root has degree two in it. For pairs failing (S13),
one may still establish an exit by the full actual induced-support and
selector test; it must not be assumed.

Choose any deterministic collection \(Q_r\) of pairs with independently
proved outside outputs. Use only type-0 and type-1 pairs for the following
guaranteed missing-block capacities. Let

\[
 P_{r,j}=\sum_{q\in Q_r:\,q\text{ has type }j}\kappa_r(q)
 \quad(j=0,1).
\]

Then the root has the simultaneous safe restoration supply

\[
 \boxed{C_r=w_iP_{r,1}+4w_iP_{r,0}.}
 \tag{S14}
\]

This is an actual-edge statement: a type-1 pattern contributes two actual
edges with cap \(w_i/2\) each; a type-0 pattern contributes two actual edges
with cap \(2w_i\) each. The proof that these caps are shared safely appears
in §4. It does not assume matching-complete cyclic neighbors.

Let \(G_r\) be the good pool edges at this root, all groups combined. Certify
the root before withdrawal by checking

\[
 L_r^{\max}:=\sum_{(s,t)\in G_r}h_tf_{st}\le C_r.
 \tag{S15}
\]

The actual loss is
\(\ell_r=\sum_{(s,t)\in G_r}x_{st}\le L_r^{\max}\). Restore \(\ell_r\)
by assigning each chosen actual output the fraction \(\ell_r/C_r\) of its
certified cap. A zero-cap root can only certify zero possible loss. This
restoration rule is explicit and uses no search over Hall cuts.

For uniform full-group insertion
\(h_m=2/(2m-1)\), every collision pair contributes at most four actual pool
edges, each of normalized mass \(w_i/W_s\), so

\[
 L_r^{\max}\le\frac{4c_rh_mw_i}{W_s}.
 \tag{S16}
\]

It is enough to check the concrete structural inequality

\[
 \boxed{P_{r,1}+4P_{r,0}\ge\frac{4c_rh_m}{W_s}.}
 \tag{S17}
\]

The complete-neighbor theorem of ROUND37 follows immediately: two type-1
pairs with both patterns yield \(P_{r,1}=4\), hence capacity \(4w_i\),
for \(d=2,4\); one type-0 pair with both patterns yields capacity \(8w_i\)
for \(d=3,m\ge4\). Those are generous sufficient supplies, not minimum
requirements.

### 3.1 Weak-neighbor safe-pair corollaries

These consequences hold without both neighbors being complete to \(M\).

* **\(d=4\), every \(m\ge3\):** one type-1 pair with both legal cross
  patterns gives four actual outside outputs and capacity \(2w_i\).
  Since \(c_r\le1\), its required loss is at most
  \(4h_mw_i/W_s\le8w_i/5<2w_i\). Equal restoration puts at most
  \(h_mw_i/W_s<w_i/2\) on each output.
* **\(d=3,m\ge4\):** one type-0 pair with even one legal cross pattern
  gives two actual outside outputs and capacity \(4w_i\). The required
  loss is at most \(4\cdot3\cdot(2/7)w_i=24w_i/7<4w_i\).
* **\(d=2\):** one type-1 pair with both legal cross patterns gives
  capacity \(2w_i\). It suffices whenever \(c_rh_m\le W_s/2\), hence
  for \(m=3\), for every \(m\ge5\), or for \(m=4\) if \(c_r\le1\).
  The generic \(m=4,c_r=2,W_s=1\) bound is \(16w_i/7>2w_i\), so one
  must not state the same corollary there. Three legal type-1 patterns
  supply \(3w_i\) and suffice; alternatively \(W_s\ge8/7\) suffices
  with two patterns.
* A single type-1 pattern already suffices when
  \(4c_rh_m\le W_s\). In particular, it suffices for \(d=2,m\ge9\),
  or \(d=4,m\ge5\), without a complete pair of cross patterns.

The common-fault-vertex situation proposed by the ROUND38 drafter is covered
by the first corollary. At \(v\ne u_0\), suppose all deficits of the two
cyclic neighbors occur only at matching vertex \(u_0\), and \(d=4\).
Of the two type-1 matching pairs, at most one contains \(u_0\). The other
has both cross patterns, and all four resulting columns have remaining root
degree three. Thus these weak-neighbor edges have an independently proved
exit and may be added to the good set. This corollary is local; it does not
claim the complete inverse classification for the proposed graph family.

In particular, if a narrower good set fails (S6), it is legitimate to enlarge
it only after this exit proof. It is not legitimate simply to declare the
formerly frozen weak mass movable because more capacity is needed.

### 3.2 An unbounded local-deficit criterion

For \(d=3\) or \(d=4\), there are \(n_0=m-3\) type-0 pairs, and every
output borrowing one is automatically outside all R25 pools. Let \(D_0\)
count the missing F cross edges from the two actual cyclic neighbors
\(x,y\) to the \(2n_0\) endpoints of these pairs. There are \(2n_0\)
potential cross patterns. Each missing cross edge invalidates exactly one
of those patterns; two missing edges may invalidate the same pattern.
Therefore

\[
 P_{r,0}\ge(2n_0-D_0)_+.
 \tag{S17a}
\]

For every \(m\ge4\), the concrete graph condition

\[
 D_0\le2(m-3)-1=2m-7
 \tag{S17b}
\]

guarantees one legal type-0 pattern, hence capacity \(4w_i\). This is
enough for every \(d=3\) collision root by the \(24w_i/7\) bound and
for every \(d=4\) root because \(c_r\le1\). Neither neighbor is required
to be matching-complete. The condition permits both to be nonuniversal
when the type-0 family is sufficiently large.

More generally, over any \(n_j\) chosen safe type-\(j\) pairs, a missing
cross-edge count \(D_j\) gives \(P_{r,j}\ge(2n_j-D_j)_+\). Substituting
these lower bounds into (S17) yields further explicit sufficient criteria.
The actual pattern count (S12) can be better when two deficits destroy the
same pattern. No degree lower bound is used as a substitute for checking
which pairs are outside the entire pool union.

## 4. The actual shared missing-block ledger

Fix an actual outside target \(z\), an actual directed retained even cycle
\(R=(r_0,\ldots,r_{q-1})\), and its singleton root \(v\). Put

\[
 \epsilon_j=\mathbf1_{vr_j\in F},\quad
 b_j=\{r_j,r_{j+1}\},\quad
 a_j=\epsilon_{j-1}\epsilon_{j+2},\quad
 w_R=\frac1{4(q-1)\Phi(E_z)}.
 \tag{S18}
\]

Indices are cyclic. A usable block has \(a_j=1\) and at most two actual
old directions, each with original baseline cap \(w_R\). The old operated
cycle and the other retained data are reconstructed by the block; there is
no multiplicative factor for the retained odd-cycle count.

If \(\epsilon_j=0\), usable \(b_j\) claims invalid \(b_{j+1}\); if
\(\epsilon_{j+1}=0\), it claims invalid \(b_{j-1}\). An invalid block
\(b_k\) has at most two structurally usable claimant blocks. If their
number is \(c_k\), allot \(w_R/c_k\) to each actual old direction of
each claimant. The total charge is at most

\[
 c_k\cdot2\cdot(w_R/c_k)=2w_R.
 \tag{S19}
\]

This allotment is fixed by the actual target and actual cyclic word before
deciding which pools withdraw anything. Thus every one-missing-endpoint
output has at least \(w_R/2\) safe increment capacity per old direction.

When both borrowed endpoints are missing, the two claimed invalid blocks
are distinct and exclusive. The alternative claimant would itself be
unusable because of the other zero. Each actual old direction therefore
has cap \(w_R+w_R=2w_R\), and its two old directions together consume
\(4w_R\), exactly the two resources' total. These claims also hold on
actual C4 and C6 cyclic indices.

For a source-output edge in §3, \(w_R=w_i\). Hence (S14) is obtained
by adding genuinely available actual-edge allotments. Multiple origins,
groups, old rows, and both old directions use the same resource

\[
 (z,\text{actual }R,\text{actual invalid block}).
 \tag{S20}
\]

They never receive copies indexed by their pool of origin. Different
root/channel recipes in a fixed old row cannot create the same actual
edge: the singleton distinguishes roots, and the retained odd family
distinguishes operated cycles. Different pairs or cross patterns produce
different actual outputs. If two different old rows share a column, (S19)
already accounts for them together.

Every unchanged normalized I edge stays below its original baseline.
Consequently, if the current same-spectrum table consists of such I
baselines and the missing-block allotments have not previously been spent,
then at every actual outside column

\[
 \begin{aligned}
 \text{all current I load}+\text{all selected increments}
 &\le\sum_{R\in E_z}2|R|w_R\\
 &=1.
 \end{aligned}
 \tag{S21}
\]

All formal inverse slots are protected, including unchanged qualified
competitors not used by a replacement recipe. Qualification can delete
slots but never add them. Thus the proof does not depend on quietly
discarding a competitor whose gate was not checked.

For a previously modified table, **do not reissue this allotment**. Subtract
prior actual claims and verify the remaining actual residual. Additional
frozen non-I traffic must also be included. One sufficient general
certificate is to allot reduced actual-edge caps \(\widehat c_{rz}\) such
that each missing-block resource is used at most once and

\[
 H_z+\sum_r\widehat c_{rz}\le1
 \quad\text{at every outside column }z,
 \tag{S22}
\]

then use \(C_r=\sum_z\widehat c_{rz}\) in (S15). This is an honest full
current-table extension. Equation (S21) makes (S22) automatic for the
unspent normalized-I baseline; it does not make arbitrary additional
traffic disappear. Existing ROUND25 traffic cannot enter these exits,
because they lie outside all ROUND25 pools.

If a selected old row itself has already been rerouted, use its actual
current unit-row weights everywhere in (S3)–(S15), (S22), and (S26a).
The original qualification is unchanged. Bounds such as (S16) and (S26)
may then be used only if their stated domination and normalization bounds
still hold for those current weights. A historical \(w_i/W_s\) value is
not a substitute for an actual current edge weight.

## 5. Simultaneous structural selective-repair theorem

**Theorem.** Work with the original qualified actual I rows, their once
normalized table, and actual ROUND25 groups as in §1. Use full current pool
loads \(H_t\), actual proposed insertions \(h_t\), and a fixed good edge
set. Suppose every good root/channel has the structural outside-output
certificate (S12)–(S15), and the actual shared outside ledger is justified
by (S21), or more generally by (S22). Then the following are equivalent:

1. Every selected pool column can accept its prescribed \(h_t\) by
   withdrawing at most \(h_tf_{st}\) on each good edge, freezing every
   other pool edge, and restoring old rows through the certified outputs.
2. Every selected pool column satisfies (S6).

For sufficiency use (S7). At each root restore its full aggregate loss
proportionally to its actual-edge allotments. At a pool, (S8) proves the
column bound. At an outside column, (S21) or (S22) proves the column bound.
At every old row,

\[
 \sum_{t\text{ pools}}x_{st}
 =\sum_{i,v}\ell_{s,i,v}
 =\text{its total restoration}.
 \tag{S23}
\]

Thus each old row remains exactly one, every new actual direction has
mass one, and every actual column has load at most one. Necessity is the
sum of the prescribed withdrawal caps, independently of how restoration
is done.

This is a structural theorem, not only a restatement of max-flow/min-cut.
The graph supplies the actual exit pairs, their cross-pattern legality,
their nonlanding in every R25 pool, and their simultaneously shared output
capacities. The complete mass lost across all groups and all roots of an
old row is restored exactly once. The residual paths have the explicit form
new group → actual pool column → old row → certified outside column → sink,
plus the direct current-slack contribution (S9).

For the original ROUND21/25 layers, retain their target-spectrum exclusions:
at least four retained odd cycles, singleton residual path, and a long even
cycle exclude the recorded one-odd/modern, triangle-split, and nonempty-path
layers; connected \(F\) excludes independent-component extension. Any
genuinely additional same-spectrum traffic must be included in the current
ledger. This theorem does not silently grant a second column capacity.

## 6. Sharper tests available before a general Hall argument

### 6.1 Exact maximum insertion for a fixed good/frozen split

At one pool column, (S6) is equivalent to

\[
 h_t(1-A_t)\le1-H_t.
\]

The maximum insertion permitted by that local restricted design is

\[
 c_t^{\rm ins}=
 \begin{cases}
 (1-H_t)/(1-A_t),&A_t<1,\\
 1,&A_t=H_t=1.
 \end{cases}
 \tag{S24}
\]

The quantity lies in \([0,1]\). At \(A_t=H_t=1\), interpreting \(0/0\)
as zero would be wrong: all old mass is certified, so it can be displaced.
At \(H_t=1>A_t\), the maximum is zero.

Therefore \(\sum_{t\in P_g}c_t^{\rm ins}<d_g\) rules out **every**
uniform or nonuniform insertion for this fixed good/frozen design. It still
does not rule out adding newly proved exits, changing the design, using
other roots, or using intermediate pools.

There is also an explicit sufficient nonuniform version. Put
\(F_r=\sum_{(s,t)\in G_r}f_{st}\) over every selected group, and
\(\eta_r=\min\{1,C_r/F_r\}\) for \(F_r>0\). For a pool column take
\(\eta_t\) to be the minimum of the incident \(\eta_r\), or one if
there is no good incident root. Define

\[
 \nu_t=\min\{c_t^{\rm ins},\eta_t\}.
 \tag{S25}
\]

If \(\sum_{t\in P_g}\nu_t\ge d_g\) for every group, choose
\(h_t=d_g\nu_t/\sum_{z\in P_g}\nu_z\) for \(d_g>0\), and zero for
zero-demand groups. Then (S6) holds, and every root has
\(\sum h_tf_{st}\le\eta_rF_r\le C_r\). The same shared structural
restoration works. No unproved assumption that a group must be uniform is
needed.

### 6.2 Normalization slack can protect dense weak edges

For the baseline consisting only of normalized I rows, let
\(\rho_t=\sum_{(s,t)\text{ frozen}}\beta_{st}\) be the original formal
weight of the actual frozen I ancestors. Suppose all actual I ancestors
of this column have \(W_s\ge\kappa_t\ge1\). The full inverse-slot
budget is one, hence

\[
 H_t\le1/\kappa_t,\qquad B_t\le\rho_t/\kappa_t.
\]

A concrete sufficient condition for (S6) is

\[
 \boxed{(1-h_t)(\kappa_t-1)\ge h_t\rho_t.}
 \tag{S26}
\]

This allows small dense weak-neighbor traffic to remain frozen using a
modest actual normalization margin. It is weaker than insisting on enough
margin to retain every old edge. It is only sufficient; heterogeneous
normalizations and absent formal slots can make the exact test much better.
The margin is already in \(1-H_t\); (S26) does not spend \(W_s-1\) a
second time.

### 6.3 When the maximum root-loss certificate is too strong

The simple theorem requires every root to support every possible withdrawal
up to its incident caps. Actual minimal withdrawal can be much smaller.
After fixing \(h_t\), independently preallocate the genuine shared outside
resources as in §4, giving one capacity \(C_r\) to each root/channel, but
do not require (S15). Give each actual good pool edge its withdrawal cap
\(h_tf_{st}\), exactly once.

Then a simultaneous withdrawal of the prescribed column deficits
\(\delta_t\), followed by restoration within these root caps, exists
exactly when

\[
 \boxed{
 \sum_{t\in Z}\delta_t
 \le
 \sum_r\min\!\left\{C_r,
        \sum_{t\in Z:\,(s,t)\in G_r}h_tf_{st}\right\}
 \quad\text{for every actual pool-column set }Z.
 }
 \tag{S26a}
\]

For completeness, use a source-to-column arc of capacity \(\delta_t\),
one column-to-root arc of capacity \(h_tf_{st}\) for each actual good
edge, and one root-to-sink arc of capacity \(C_r\). Minimizing a cut over
each root's side gives (S26a). The total required flow is
\(\sum_t\delta_t\). A saturating flow supplies the withdrawals; restore
each root's received loss proportionally to its already divided actual
outside-edge allotments. Since the allotments were divided before forming
the root network, this reduction does not duplicate shared target capacity.

Under (S15), every minimum on the right chooses its second argument;
(S26a) reduces exactly to the singleton column inequalities (S6). Thus
the explicit theorem supplies a structural domain in which every joint
root-cap cut is automatically verified. Outside that domain, (S26a) is
the first additional joint capacity condition for this chosen recipe.
Its failure is not failure of the unrestricted legal-I Hall condition:
the chosen root exits, fixed resource division, withdrawal fraction, and
frozen edges are still restrictions.

## 7. Exact remaining boundary and adversarial findings

No defect is asserted in ROUND37's stated theorem: it explicitly assumes
complete neighbors where needed and scopes out arbitrary frozen traffic.
The dangerous proposed extensions have the following status.

| Proposed inference | Finding |
| --- | --- |
| Use only movable load in place of full \(H_t\) | P0 if asserted as a column-safety proof: frozen mass can make the final column exceed one. |
| Give each originating pool its own missing-block cap | P0 if asserted: the actual resource (S20) is shared, with total \(2w_R\). |
| A weak cyclic neighbor automatically prevents a same-root repair | False as a structural assertion: §3.1 gives explicit legal safe-pair repairs. |
| A failure of (S6), or even \(\sum c_t^{\rm ins}<d_g\), is an unrestricted Hall failure | P0 if asserted: these only exclude the declared frozen design. |
| One type-1 pair always suffices for \(d=2\) | Missing hypothesis: \(m=4,c=2,W=1\) has demand bound \(16w/7\) versus cap \(2w\). |
| The finite diagnostics prove the unbounded theorem | P0 if asserted: the unbounded proof is §§2–5; diagnostics only inspect named failure modes. |

For a fixed certified good class the first real capacity obligation is
exactly (S6), with (S15) and the shared actual-output ledger established
independently. If it fails, retain the bad edges and either certify more
actual exits, choose a valid nonuniform allocation, or move to the more
general joint residual construction. Merely knowing \(K\ge1\) does not
complete any of those steps; ROUND37 §5 already gives actual counterexamples
to the supposed same-root implication.

After these local mechanisms are exhausted, the genuine unrestricted
remaining obligation is still ROUND36 (36.4), or, on the all-legal-I
relation with no frozen external traffic,

\[
 \#\{s:N_I(s)\subseteq Z\}
 +\sum_{g:P_g\subseteq Z}d_g\le |Z|
 \quad\text{for every actual target set }Z.
 \tag{S27}
\]

All old rows and actual new directions must be deduplicated. With frozen
external traffic, replace \(|Z|\) by actual available capacity. A deficient
cut after freezing other movable rows is not a counterexample after those
rows are allowed to move. No unrestricted deficient cut is proved here.

## 8. Diagnostic boundary

`SELECTIVE_LEDGER_DIAGNOSTIC.py` checks the two-dangerous-claimant cyclic
resource case, the lower caps used in (S14) over short actual cyclic words,
the weak-pair threshold including the exceptional \(m=4,d=2\) calculation,
and exact rational boundary examples for (S24). These are focused local
identity diagnostics, not a graph-order sweep, a full inverse inventory,
or a proof of the conjecture. The analytic arguments above do not depend
on extrapolating their finite range.

No main/HANDOFF, protected theorem, Lean, Lake, CI, issue, PR, or remote
state is changed by this report.
