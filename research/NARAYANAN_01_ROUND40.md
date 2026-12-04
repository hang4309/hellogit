# Narayanan ROUND40: actual occupied-slot donors and connected interface covers

Date: 2026-12-04 (UTC+8). Research branch only:
narayanan-01-20261201. Actual remote and local starting HEAD:
c8f93757e0701681de8bf0407746680a8428fd46.

The sole target remains, for every n>=1 and simple undirected G,
\[
\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G),\qquad F=\overline G.
\]
H counts directed Hamilton vertex orderings, with reversal counted
separately and no last-to-first condition. **The main conjecture is open.**

This round goes beyond the six empty inverse channels in ROUND39.
It proves two different unbounded results.

1. On a graph connecting all seven blocks through ordinary ports,
   selected replacement columns have **seven actual positive-flow
   inverse-cycle channels**, all with all-one root words. Two marked
   old directions are paid by ten distinct, already occupied inverse
   slots in another actual channel. This inserts all pure-Hamilton
   R25 groups while retaining every original-qualified R21 row.
2. On graphs connecting any two through five blocks by a small clique
   separator, **all R25 groups**, including every mixed even cover,
   can be inserted with all original-qualified R21 rows. The complete
   shared column bound reaches 90/91 for five joined blocks.

Both graph families retain entire groups with direct residual below
two and real K=W=1 rows having no legal same-root outside edge.
Neither result is a proof of the permanent inequality even on those
graphs: the auxiliary source union does not exhaust all negative sources.

The analytic author worksheets, actual-graph diagnostics, fresh independent
reviews, execution records, issues and hashes are in the
[ROUND40 audit](../audit/narayanan01/round40/README.md).

## 1. Read gate and one complete current table

The real branch HEAD matched the supplied c8f937 commit. HANDOFF,
ROUND39 §§3–4,6–10, ROUND38/36 and the original ROUND21/25 rules
were read before continuation. The primary agent also directly read
issue bodies, appendices and comment collections #20–#26 and the
new-issue inventory. No later research commit was present initially.

Keep the original ROUND21 source qualification:
\[
A_i=\Phi(E_s)+\frac{L_i+1}{2L_i},\quad
\beta_{st}=\frac1{4L_iA_i},\quad
K(s)=\sum_i\frac{(L_i m-r_i)_+}{L_iA_i}\ge1,
\quad r_i=e_G(C_i,V(M)).
\tag{40.1}
\]
Every channel retains its own positive part. Counts r are missing
F cross edges. Normalize each entire actual row exactly once:
\[
W_s=\sum_t\beta_{st}\ge K(s),\qquad
f_{st}=\beta_{st}/W_s,\qquad \sum_t f_{st}=1.
\tag{40.2}
\]
All roots, pairs, patterns, directions and channels occur in W.

Start with the full normalized original-qualified R21 table, and
jointly insert the stated R25 groups once. Previously inserted actual
directions must be deduplicated; they are not extra demands. R21 and
R25 rows themselves are disjoint by positive versus zero domino count.
No unspecified frozen same-spectrum table is omitted. Such extra
traffic would have to be included before spending the reserves below.

The R25 group is reconstructed from the actual singleton, all matching
endpoints, the induced alternating-path test and the original selector.
Its two source directions share a pool but remain two rows. Different
group pools are disjoint; old rows and replacement columns are not.

## 2. Exact budget by actual cycle and actual inverse direction

Fix an actual target t and an actual even cycle R in E_t. Put
\[
w_R=\frac1{4(|R|-1)\Phi(E_t)},\qquad
B_R=2|R|w_R,\qquad \sum_{R\in E_t}B_R=1.
\tag{40.3}
\]
A slot is one adjacent borrowed block in the actual directed R,
together with one of the two old odd-cycle directions. R21 reconstructs
at most one actual old source at each slot; no originating-group label
is attached. There are 2|R| slots.

Let Q_R consist of structurally usable, original-qualified actual slots.
Write L_R for their COMPLETE normalized incoming load. A missing or
ineligible slot has zero current weight. Then the exact identity is
\[
\boxed{
B_R-L_R=
(2|R|-|Q_R|)w_R+
\sum_{\alpha\in Q_R}w_R\left(1-\frac1{W_{s_\alpha}}\right).
}
\tag{40.4}
\]
Thus the resource is actual missing/ineligible-slot or normalization
slack in this very column. It is not a second allowance W_s-1 assigned
to a source after normalization.

For every marked actual incoming edge e to be increased, choose a set
D_e of donor slots in this column. If these sets are pairwise disjoint
and
\[
\Delta_e\le
\sum_{\alpha\in D_e}
\bigl(w_{R(\alpha)}-f_{s_\alpha t}\bigr),
\tag{40.5}
\]
then all increments fit while every other baseline remains:
\[
\sum_R L_R+\sum_e\Delta_e\le\sum_R B_R=1.
\tag{40.6}
\]
A genuinely withdrawn amount x_st at this same column adds that amount
once to its residual. It must still be restored once at its actual row.
The general rule is not presented as a new max-flow theorem: the
substance below is a graph-forced assignment of five DISTINCT occupied
slots to each marked direction, together with their actual K and W.

## 3. Global ports: all seven channels can carry real old flow

For each even q>=28, take U=C7, seven supports B_i=K_q, marked
y_i in B_i, and four C5 satellites singly bridged to u_0.
Every ordinary block vertex sees all U; y_i sees only u_i in U.

Choose seven ordinary ports P_i in each B_i. Make the 49-vertex
set P=union P_i complete to every block vertex. All seven blocks
are now connected. No edge incident to U or a satellite is changed.
The graph has
\[
n=7q+27.
\tag{40.7}
\]

### 3.1 All new induced odd supports and the original selector

Each y_i is simplicial: P, B_i minus y_i, and u_i form its clique
neighborhood. It cannot lie in an induced cycle of length at least
four. After removing marks, a port is complete to the entire core
and U, so an induced cycle of length at least four also avoids ports.

The remaining block pieces are separate cliques complete to U.
A cycle using a block vertex and at least three U vertices has a
chord. With no U it is in a clique; with one U the other vertices
form a path in one clique. With exactly two U, each intervening
block segment has at most one vertex, so length is at most four.
Satellite bridges lie on no cycle.

Consequently the only induced odd supports of length at least five
are U and the four satellites. Every R25 cover uses all five.
Put U first in the fixed vertex order; the original selector is U.
No ambient triangle-free hypothesis is used.

For this global-port theorem select **all pure-Hamilton groups**:
one actual directed C_q tour on each original B_i, and all satellite
directions. There are ((q-1)!)^7 times 16 groups. Mixed/split R25
covers also exist; they are not inserted in this theorem. ALL
original-qualified R21 competitors, including mixed ancestors of
replacement columns, remain in the old table.

### 3.2 The actual pool identities survive the added connections

Every ancestor of a selected pool has old C_(q-1) on v plus B_i
minus an adjacent pair p, matching D_v plus p, six other pure tours,
and the four satellites. All edges used in its original K and
complete operation count lie within U union B_i or at a satellite.
The new interblock port edges change none of these tests.

Therefore the seven-case ROUND39 (39.31)–(39.33) table transfers
exactly, for every tour and both old directions. In particular all
usable inverses qualify, w=1/(14q), and their complete normalized
pool load H(q) satisfies
\[
H(q)\ge\frac{14q-24}{16q-32}>\frac78,\qquad H(q)\le1.
\tag{40.8}
\]
The ENTIRE group's direct residual obeys
\[
7(1-H(q))<\frac78<2.
\tag{40.9}
\]
Thus no uniform or nonuniform direct insertion of the two new rows
can succeed.

The obstruction remains real: at v=u_i, if old neighbor y_i is
retained and p excludes it, then
\[
r_C=10,\quad D_C=16q-56,\quad
K=W=\frac{8q-28}{7q}.
\tag{40.10}
\]
All three U pairs have both patterns blocked by y_i. The only
legal outputs at root v are its four pool outputs, even with u=1.
At q=28 this is a true K=W=1 row. Other satellite channels have
zero actual degree. The new edges do not repair this same-root loss.

## 4. A unique marked mixed block and ten occupied donor slots

Choose the least port z in the old C whose two actual cyclic neighbors
are ordinary block vertices. At least five of the seven ports remain
after removing p; at most four can lie next to v or y_i. Such z exists.

Borrow the least pair a in D_v. Both patterns and both output
directions are legal, yielding four actual columns. z sees every
old matching endpoint and still sees six after the move; these
targets are outside every R25 pool.

Each output has root z, one mixed C_q R* containing three U vertices,
six pure C_q tours, four satellites, and matching p plus two U pairs.
The inserted pair a is the **unique** adjacent U-U block in R*:
its ends meet the ordinary old neighbors of z, separating it from
the old U vertex v. Every actual cycle's root word is all ones.
There are no invalid blocks to finance the increase.

Any row increased at this actual target must have a selected U-pool
output. Its matching must contain six U vertices, whereas the target
matching contains four. Its inverse borrowed block must therefore
be two U vertices: the unique block a in R*. The remaining path
and z reconstruct exactly two old directions.

Hence, across ALL originating pools and rows, at most two actual
incoming edges are increased. A row has exactly four pool outputs,
and its total withdrawal at rate at most h=2/7 is at most
4hw/W_s. Dividing its total loss among four replacements gives
\[
\Delta_e\le hw/W_s\le hw,\qquad
\sum_e\Delta_e\le2hw.
\tag{40.11}
\]
The six pure channels may carry old flow; they simply cannot be
marked by this recipe.

### 4.1 Original qualification of the other pure channel

The target recovers i and p. Choose a canonical other pure C_q
tour J. Its inverse through any adjacent block b has old cycle
z plus J minus b, and matching p plus four U vertices plus b.
Each retained satellite has at most one cross F-edge, so its
K term and all actual I operations are zero.

If both vertices of p are ports, every ordinary old J vertex
and z sees all eight matching endpoints. Only a retained y_j
can miss any, and it misses at most four U endpoints. Thus
\[
r_J\le4,\qquad
W_s\ge K(s)\ge
k_0(q)=\frac{8q-16}{7q}\ge\frac{52}{49}>1.
\tag{40.12}
\]
Every one of the 2q inverse directions in J is actual, qualified
and positively occupied. Its genuine slot deficit satisfies
\[
w-f_{st}\ge w\left(1-\frac1{k_0(q)}\right)\ge\frac{3w}{52}.
\tag{40.13}
\]
This applies to all six pure channels. Along with the qualified
mixed ancestors, ALL SEVEN channels have positive old traffic.

If p instead has a nonport endpoint, at least q-10 ordinary
nonport vertices remain in each other J inverse and miss that
endpoint. Consequently
\[
r_J\ge q-10>q/2-4,\qquad q\ge28.
\tag{40.14}
\]
But original K>=1 with the satellite terms zero uses the complete
old-source normalization A, not Phi(E_s) alone. Here L=q-1 and m=4;
the six retained length-q circles give
\[
\Phi(E_s)=\frac{3q}{q-1},\qquad
A=\Phi(E_s)+\frac{q}{2(q-1)}=\frac{7q}{2(q-1)}.
\]
Thus original K>=1 is equivalent to
\[
r_J\le4(q-1)-(q-1)A=\frac q2-4.
\]
ROUND44 corrects the former literal `Phi` in this line. At q=28 the
threshold is 108-98=10; using Phi alone would incorrectly give 24.
The estimates (40.12), (40.14) and this exclusion conclusion are unchanged.
Every such inverse is ineligible. Its current slot weight is zero;
formal reversibility does not give it positive traffic.

### 4.2 Five distinct donor slots for each actual direction

Choose any deterministic five distinct adjacent blocks of actual J.
Order each block's two reconstructed old directions. Assign the five
first-direction slots to the first marked mixed ancestor, and the
five second-direction slots to the second. The ten identities are
distinct. If only one ancestor is marked, the other set stays unused.

In the occupied case, each set supplies
\[
5\frac{3w}{52}
=\left(\frac27+\frac1{364}\right)w>hw.
\tag{40.15}
\]
In the ineligible case every donor has full deficit w.
Therefore (40.5) holds. All seven full baselines L_R remain in
(40.6); the construction uses actual normalization or original-K
exclusion, with no empty-channel or missing-block assumption.

The uniform margin follows from
\[
5\frac{q-16}{8(q-2)}-\frac27
=\frac{4+19(q-28)}{56(q-2)}>0.
\tag{40.16}
\]
Five is the smallest integer justified at q=28 by this coarse
per-slot bound: four give 4(3/52)-2/7=-5/91.
That is only a limit of the chosen donor certificate, not Hall failure.

## 5. Complete global-port flow, exact endpoint and scope

At each selected pool put h=2/7, split as 1/7 per actual new
direction. Its minimum overload is delta=H+h-1>0. Set
\[
\lambda=\frac{H+h-1}{H}\in(0,h].
\tag{40.17}
\]
Withdraw lambda f from each actual old edge into the selected pools.
The outside budgets were independently proved before this withdrawal.

Every old row incident to a selected pool has exactly four pool outputs.
Combine the losses of each such actual row once; all other old rows
remain unchanged:
\[
\ell_s=4\lambda w/W_s.
\tag{40.18}
\]
Add ell_s/4 to each of its four different-root outputs. Each increase
fits (40.11)/(40.15); old rows stay one, pool columns end at one,
outside columns obey (40.6), and each new direction sums to one.

**Global-port theorem.** For every even q>=28, all original-qualified
R21 rows plus all pure-Hamilton R25 groups on this connected graph
have a simultaneous unit-row/at-most-unit-column table. Every pure
tour and satellite direction is included. This provides actual
residual paths in (36.4), with no copied row loss or output resource.

At q=28,n=223 the exact pool values are
\[
H=\frac{246836864497}{266393782200},\quad
7(1-H)=\frac{19556917703}{38056254600},\quad
\lambda=\frac{56555591497}{246836864497}.
\tag{40.19}
\]
A named no-same-root-exit K=W=1 ancestor uses p=(8,9), both ports.
Its selected repair column has 392 actual inverse directions,
340 original-qualified directions, and the following full inventory.

| Actual channel | Usable directions | Qualified directions | Marked directions |
| --- | ---: | ---: | ---: |
| Mixed C28 | 56 | 4 | 2 |
| Each of the six pure C28s | 56 | 56 | 0 |

The exact complete baseline and simultaneous increase are
\[
H_{\rm out}=\frac{7153}{8820},\quad
\Delta_{\rm out}=\frac{56555591497}{48380025441412},
\]
\[
H_{\rm out}+\Delta_{\rm out}
=\frac{884084546682203}{1088550572431770}<1.
\tag{40.20}
\]
The baseline contains every unchanged qualified competitor.
The ten-slot coarse certificate has margin at least 1/71344 here.
Independent actual-graph code obtains the same displayed counts and
weights on a different recorded, permitted actual tour. The author and
fresh target identities and donor orderings are retained separately;
no claim that those two targets are identical is made.

Mixed/split R25 groups on this same global-port graph are not yet
jointly inserted. The pure-tour restriction is on the new groups,
not on the old competing inverse table. It is not silently dropped.

## 6. A complementary theorem: all mixed covers through five joined blocks

Now use a DIFFERENT graph modification. Let 2<=r<=5.
Choose two ordinary interface vertices in each of B_0,...,B_(r-1).
Make their union a clique complete to those r blocks; keep all
other interblock edges absent. There are c=8-r core components.
All U/marked/satellite rules are unchanged.

The joined region is a clique separator joined to a union of cliques,
hence chordal. Marks remain simplicial and distinct marks are
nonadjacent. Every other core vertex is U-complete. The induced-cycle
argument in §3.1, using chordality for the zero-U case, again proves
that the only eligible odd supports are U and the four satellites.
Every R25 group selects U and has an arbitrary actual even cover
within the c components. All such groups are included below.

### 6.1 Original K excludes excess cycles; four real exits always exist

At a pool inverse let e be the number of actual even cycles and
C the operated old odd cycle, of length L. All four satellite
channels have zero K and zero actual degree, so
\[
K(s)=\frac{(4-r_C/L)_+}{\Phi(E_t)}.
\tag{40.21}
\]
If e>=8 then Phi>4 and every inverse fails original K>=1.
Only e<=7 pools need any withdrawal.

Each incident row has one U vertex v in C and matching D_v plus
one block pair p. A pool operation must release v and borrow p,
so there are at most four actual pool outputs. Mixed tours can
make one pattern illegal; the bound is not assumed to be equality.

The following deterministic recipe supplies FOUR legal outside
columns, including when C is short or mixed.

- If an ordinary block vertex has two ordinary cyclic neighbors,
  release it and borrow one D_v pair; both patterns and directions work.
- Otherwise, if a retained mark y is not adjacent to v, release y.
  Its neighbors are ordinary because distinct marks are nonadjacent.
  Again one D_v pair gives four outputs.
- If a mark is adjacent to v, release it. Its other neighbor is
  ordinary. The two U-neighbors of v lie in two DIFFERENT D_v pairs.
  Each pair permits one pattern and two directions, giving four
  distinct columns.
- If there is no mark, release a block neighbor of v; its other
  cyclic neighbor is ordinary. The same two-pair construction works.

All released roots are outside U. Since every R25 selector is U,
every chosen output is outside EVERY R25 pool. This does not require
the released root to be matching-complete. All four directions and
pair choices are actual distinct columns.

For r=2 the simpler ordinary-root choice always exists at an
original-qualified ancestor: if d marks lie in C, r_C>=4+5d,
Phi>3 implies L>r_C, while absence of a three-ordinary run would
give L<=3(d+1), a contradiction. The broader recipe above is what
permits r=3,4,5; Phi>3 is not assumed there.

### 6.2 Full shared budget with several occupied inverse channels

A replacement preserves e<=7. Let A be all actual cycles that
could have an inverse at its released root z. The other c-1=7-r
core components each retain at least one pure actual even cycle.
z has no neighbors in any of them, so those channels have no
usable inverse. There are at most r potentially active cycles,
including the mixed one.

With psi(R)=|R|/[2(|R|-1)],
\[
\Phi_A\le\frac{2r}{3},\qquad
\Phi_0\ge\frac{7-r}{2},\qquad
\sum_{R\in A}B_R\le\frac{4r}{21+r}.
\tag{40.22}
\]
Every qualified baseline is at most w_R. At most 2|R| actual
incoming directions at R can be increased, so giving EACH a cap
h w_R protects all claimants jointly, not one originating pool.

The full unchanged baseline plus all increments consequently obeys
\[
\boxed{
H_t^{\rm final}\le(1+h)\sum_{R\in A}B_R
\le\frac{36r}{7(21+r)}<1,\quad 2\le r\le5.
}
\tag{40.23}
\]

| Joined blocks r | Complete final-column bound |
| ---: | ---: |
| 2 | 72/161 |
| 3 | 9/14 |
| 4 | 144/175 |
| 5 | 90/91 |

This is explicitly a sum over every actual R; the same inequality
says increments fit sum_R(B_R-L_R). It includes all unchanged
qualified directions, even when several active channels have real
positive flow. The mixed channel need have no missing block.

### 6.3 Complete simultaneous theorem on all groups

At every actual R25 pool put h=2/7 and withdraw only
delta_t=(H_t+h-1)_+, proportionally with lambda_t=delta_t/H_t
(and zero if H_t=0). Since H_t<=1, lambda_t<=h.
Sum each pool-incident actual old row's withdrawals across all its
at-most-four pool outputs once. The total is at most 4h w_C/W_s.
All other old rows remain unchanged. Divide each affected row's loss
equally among the four real exits of §6.1.

At each actual output, w_C is exactly its w_R for the consumed
cycle. Thus every edge fits the independently proved shared cap
h w_R in (40.23). Old rows remain one. Pool columns end at
min(H_t+h,1); e>=8 pools have zero old load. New directions each
send 1/7 at seven roots, so each has row sum one.

**Interface-region theorem.** For every even q>=28 and 2<=r<=5,
all original-qualified R21 rows and ALL R25 rows on the specified
interface graph have a common legal fractional table. This includes
every mixed even partition, actual tour, satellite direction and
old/new direction. The theorem is not limited to pure Hamilton covers.

All pure Hamilton groups still have the unchanged H(q), since their
old row cross-edge tests stay within U and one original block.
Hence (40.9) and the true same-root obstruction (40.10) survive.

There can be r actual occupied inverse channels at a repair column.
Use the original obstructed row in B0 with p equal its two interfaces
and an ordinary different-root repair. In each other joined block,
put its two interfaces at cyclic distance three in the actual tour,
with two ordinary vertices between. That borrowed pair gives two
actual inverse directions with r_C<=6 and
\[
K\ge\frac{8q-20}{7q}>1.
\tag{40.24}
\]
Both carry positive flow. Together with the mixed channel, r=5
gives five actual positive-flow channels. This is an analytic
construction; no separate five-block finite run is claimed.

## 7. Concrete two-channel audit and computational scope

The named paired-interface graph has q=28,n=223 and interfaces
(8,9) in B0 and (36,37) in B1. Use B1 tour
(36,38,39,37,35,40,...,62). The obstructed source
C=(0,10,11,...,34,7), M=D_0 union {(8,9)} has K=W=1.
Release its least ordinary good root 11 and borrow (1,2).

The complete actual replacement inventory is:

| Actual channel | Usable directions | Qualified directions | Full baseline |
| --- | ---: | ---: | ---: |
| Mixed C28 | 56 | 4 | 1/98 |
| Retained B1 C28 | 2 | 2 | 1/204 |
| Five others | 0 | 0 | 0 |

The second channel has exact r=6,D=408,K=W=51/49.
It is not merely formally reversible. The mixed channel includes
two modified and two unchanged qualified directions. Thus
\[
H_{\rm out}=\frac{151}{9996},\quad
H_{\rm out}+\Delta_{\rm out}
=\frac{20078350852697}{1233690648756006}<\frac{72}{161}.
\tag{40.25}
\]
The group deficit and delta use the exact values (40.19).

Author diagnostics also inspect two genuine mixed covers at this
single graph: a six-cycle cover with a mixed C56, and a seven-cycle
cover with mixed C4 and C52. They have 270 and 20 qualified actual
directions respectively, all passing the different-root test.
The proof for all tours and q is §6, not a finite extrapolation.

The author scripts adapt the previous author's canonical-cycle and
operation helpers; they are explicitly not independent verification.
Fresh reviewers derive and execute their own actual-F code without
author imports, hash their reviewed inputs, and state exact scope.
Their reports and real execution records are in the audit index.
Finite checks are not proofs of unbounded graph statements.

## 8. Failed routes and qualifications retained

- A few ordinary K2,2-style cross edges can create a formal second
  inverse channel but leave its old matching pair almost disconnected
  from the other block's bulk. Its original K can remain about 4/7,
  below one. No positive competitor is asserted from reversibility.
  The exhibited interface pairs actually connect the retained p to
  the competing bulk, and (40.12)/(40.24) verifies original qualification.
- Reusing ROUND39's six-empty-channel 1/7 estimate is invalid here.
  The global-port main target has all seven positive channels and all
  root words equal one. The ten-slot budget uses occupied ancestors'
  actual normalization deficits instead.
- Giving each origin row its own copy of outside slack is invalid.
  Only two directions are marked at the actual global-port target;
  their ten donor slots are disjoint in that column. The region bound
  counts every incoming slot of every active R once.
- Removing W-1 after complete normalization would spend the same
  slack twice. Equations (40.4), (40.15) and the whole-row loss
  explicitly prevent that.
- The coarse region bound at r=6 is 8/7, and at r=7 is 9/7.
  These are failed upper-bound certificates, not actual overloaded
  columns, deficient unrestricted cuts, or main-conjecture counterexamples.
- Five donor slots per marked direction are sufficient at q=28 under
  the proved uniform lower bound. Failure of the four-donor bound
  does not exclude other slot choices or the full legal network.
- Global-port pure-group insertion and interface-region all-group
  insertion concern different graphs. They are not combined into an
  unsupported theorem inserting every group of the global-port graph.

## 9. Issues, formalization and protected state

The primary agent personally read current issue bodies and appendices
#20–#26, all comment collections and the new-issue inventory.
At the read gate there were no comments and no issue after #26.
Every item was checked against current source files and exact controls;
see [ISSUE_AUDIT.md](../audit/narayanan01/round40/ISSUE_AUDIT.md).
No new issue-driven source correction was needed. The R39 repair of
the residual R28 scope claim remains; frozen historical evidence is
unchanged. The Issue 26 five-C5/three-domino object remains correctly
identified as an OLD R21 row, with a different zero-domino R25 inverse.

Neither lean nor lake is on PATH. **Lean, Lake and CI were not run.**
No new compiled declaration is claimed. Python results are not Lean
proofs. Main.lean, Narayanan01.lean, lake/build/workflow files, main,
CRIM and Draft PR #5 are not changed. No issue reply/closure, reset,
force push, unrelated instruction execution or external contact occurs.

## 10. First precise remaining obligation

Multiple occupied channels alone no longer prevent a proved repair:
§§3–5 handle seven occupied channels with an actual donor injection;
§6 handles all mixed covers on regions through five joined blocks.

The next concrete case is inserting every mixed/split R25 group on
the GLOBAL-port graph. An old mixed ancestor may span several blocks,
have no guaranteed seven-port stock in its consumed cycle, and its
replacement may have different lengths or more than one U-adjacent
block. The pure J used in (40.12) may not exist. Neither the two-marked
bound nor the five-donor bound has been proved in that setting.
Some such groups can have slack; no blanket failure is claimed.

More generally, an actual mixed target can have all donor slots usable,
original-qualified and at W=1, or have insufficient combined deficits.
Then one needs real joint withdrawal/relay, not another private cap.
For the entire actual table the still-required column/row conditions are
\[
Y_t-X_t+h_t\le1-H_t,\qquad
\sum_tY_{st}=\sum_tX_{st}
\quad\text{for every actual old row }s,
\tag{40.26}
\]
with 0<=X_st<=f_st, actual legal forward capacities, and every source
and column deduplicated. If a donor map is used, all its slot deficits
and real withdrawals must be shared only once. This round supplies
such maps on its stated domains, not universally.

With all legal I edges and u=1, the remaining unrestricted criterion
is still (36.4)/(36.5):
\[
\#\{s:N_I(s)\subseteq Z\}+
\sum_{g:P_g\subseteq Z}d_g\le |Z|
\quad\text{for every actual target set }Z.
\tag{40.27}
\]
No deficient real u=1 cut is produced. General F, the remaining
m=3 cases, k=3 interference, other negative sources, unhandled
nonempty residual paths, and the original permanent/Hamilton
inequality remain open.

