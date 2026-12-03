# ROUND40 author worksheet: actual-column slot reserves with occupied competitors

Author task: shared-capacity drafting, not an independent verification.
Starting repository HEAD: `c8f93757e0701681de8bf0407746680a8428fd46`.
Scope: the unchanged symmetric 0/1 Narayanan target and the selected R21/R25
auxiliary source union. This worksheet proves capacity statements; the root
manuscript supplies the actual carrier, induced-support inventory, selected
pool domain, and row-flow construction. No unrestricted conjecture is claimed.

## 1. One actual directed target, and a complete normalization

Fix an actual target t. It has one singleton root, k-1 actual retained odd
cycles, and actual even cycles E_t. For each actual R in E_t, q_R=|R|, set

    Phi = sum_R q_R/(2(q_R-1)),
    w_R = 1/(4(q_R-1)Phi),
    B_R = 2 q_R w_R.

Then sum_R B_R=1. The R21 inverse slots are the q_R adjacent borrowed
2-vertex blocks of the *actual directed tour* R, and the two old odd-cycle
directions. Slots are not copied by source group, root choice, or operation
history. The exact inverse reconstruction uniquely specifies the actual old
row at every structurally usable slot.

For a selected original-K-qualified old row s, normalize its COMPLETE I row
once: f_st=beta_st/W_s, where W_s includes every root and old odd channel and
W_s>=K(s)>=1. At a slot alpha let

    a_alpha = f_st/w_R = 1/W_s

when the inverse is present and originally qualified, and a_alpha=0 when
structurally impossible, excluded by the original K gate, or outside the
selected old subset. (If an actual old row is already present, its direction
is not inserted twice.) Its true deficit is

    d_alpha = w_R(1-a_alpha).

Writing Q_R for the set of originally qualified actual slots gives the exact
identity

    L_R = sum_(alpha in Q_R) w_R/W_s,
    B_R-L_R = (2q_R-|Q_R|)w_R
              + sum_(alpha in Q_R) w_R(1-1/W_s).                 (C40.1)

The first term includes unusable and originally ineligible slots. The second
is actual normalization slack, already in the current column. It is not an
extra row allowance W_s-1. Both source orientations are separately present
in this formula. All original qualified competitors, including unchanged
rows and other R channels, are included in L_R.

If the current joint construction withdraws x_st from this same actual
column, its reserve becomes

    sum_R (B_R-L_R) + sum_s x_st.                              (C40.2)

Every x_st is recorded once. The old row's sum of withdrawals over *all*
columns must be restored once; (C40.2) does not authorize copying that row
amount at each originating group. New prescribed column flow and frozen
external traffic, if any, must also be included in the current ledger before
using this formula.

## 2. A concrete slot-injection certificate

Suppose marked increments y_beta at this actual column are to be added, and
for each marked beta we exhibit a set D_beta of donor slots, with the
D_beta pairwise disjoint, such that

    y_beta <= sum_(alpha in D_beta) d_alpha.                    (C40.3)

Then all increments together fit the actual column, with every other
baseline unchanged. Indeed sum y <= sum all d = 1-sum_R L_R. The same proof
allows true withdrawn flow as a separately labelled donor, disjoint from
the unwithdrawn deficit. No assignment here is private to a source row:
the donors are identities at the actual target column.

This elementary certificate is useful only when the donor deficits are
established from the graph and original source rules. The application below
uses ten distinct *occupied, qualified* donor slots, and is stronger than
an assertion that an exit or an LP solution exists.

## 3. At most two increased directions in an ordinary-run repair

Consider a selected R25 group whose induced support is U=C7, whose remaining
vertices have a pure directed C_q tour in each of seven block supports, and
whose four other odd cycles are the fixed C5 satellites. Its old R21 inverse
has one U vertex v in its consumed old odd cycle C, the matching D_v of six
U vertices plus a borrowed pair p of two block vertices, and the six other
pure even tours.

Choose a block root z in C whose two cyclic neighbors are ordinary block
vertices (hence F-complete to U), borrow a U pair a in D_v, and form one of
the four legal outputs. This actual replacement target has:

- singleton z outside U;
- remaining matching p plus four U vertices;
- one mixed actual even cycle R containing exactly three U vertices;
- six pure actual even cycles, none containing U.

Any old row that can send to a selected U pool must have six U matching
vertices and just two block matching vertices. Therefore any marked inverse
at this replacement column must borrow two U vertices. It cannot borrow from
a pure even cycle. In the mixed R, the newly inserted U pair is consecutive;
its two ends meet the two ordinary neighbors of z. The old U vertex v is
therefore separated from that pair in the actual tour. There is exactly one
adjacent U pair, and it admits only the two old odd-cycle directions.

Consequently at most TWO actual old directions can be incremented at this
column, across every originating group and pool. If a less restrictive
repair merely guarantees three U vertices in R, there are at most two
adjacent U pairs and at most four marked directions; the two-direction
conclusion specifically uses the ordinary-run condition.

If a row's total pool withdrawal is at most 4h w_R/W_s and it is spread over
its four chosen actual repair columns, each actual increment satisfies

    y_beta <= h w_R/W_s <= h w_R,       h=2/7.                  (C40.4)

The total bound at a replacement column is thus 2h w_R, not 2q_R h w_R.
Other actual inverse cycles may carry positive unchanged flow; they have not
been omitted.

## 4. Seven universal ports per block: the occupied-donor dichotomy

This section applies to the root's global-port carrier on seven K_q blocks,
with even q>=28. Each block has seven ordinary port vertices. Every port is
F-adjacent to all block vertices, while nonport vertices in different blocks
are nonadjacent. Ordinary block vertices are F-complete to U; the single
marked nonport y_i in block B_i sees only its own center u_i in U. Satellite
edges are just their cycle edges and their single bridge. All selected R25
groups here have seven pure directed C_q tours. MIXED R25 even covers are
outside this section's claimed insertion domain, although every qualified
old I ancestor of its replacement columns is included.

Choose z to be a port in the consumed old cycle, with two ordinary cyclic
neighbors. Since an old pure-tour inverse removes only two block vertices,
at least five of the seven ports remain. At most four ordinary vertices are
neighbors of the exceptional v and y_i. Hence such a port z always exists.
It sees every block vertex as well as every U vertex.

At a replacement target all seven actual even cycles still have length q.
Thus Phi=7q/(2(q-1)), w=1/(14q), and B_R=1/7 for every actual R. Fix any one
of the six OTHER pure tours J (for definiteness, the least support).
The root word on J is all ones, so every adjacent J block has two structural
old inverse directions. The retained four satellite channels have zero
actual I degree and zero positive-part K contribution: a satellite has at
most one F edge to the matching.

### 4.1 If both vertices of p are ports: occupied low-weight donors

For a J inverse, its old consumed cycle is J minus its borrowed pair plus z.
Its matching has p, four U vertices, and the newly borrowed J pair. Every
ordinary vertex of J and z sees all eight matching vertices. Only y_j,
when retained, can miss matching vertices, and it misses at most four U
vertices. Therefore r_J<=4. The original gate gives

    W_s >= K(s) >= k0(q) = (8q-16)/(7q) >= 52/49 > 1.           (C40.5)

Every one of the 2q structural inverse directions is thus an actual
original-qualified positive-flow ancestor. Its complete normalized weight
at this column is at most w/k0, and every slot has actual deficit

    d_alpha >= w(1-1/k0)
             = w (q-16)/(8(q-2)) >= 3w/52.                    (C40.6)

In particular this is an occupied inverse channel, not an absent one.
In fact the argument applies to all six pure tours, so a replacement
column reached from a qualified parent can have all seven actual channels
occupied: the mixed channel contains that parent, and the six pure
channels all pass the original gate.

### 4.2 If p contains a nonport: genuine K exclusion

Let a be that nonport in the originating block. For a pure J in another
block, at least q-7-3=q-10 old ordinary nonport vertices remain after
excluding its marked vertex and two borrowed vertices. Each misses a.
Thus every J inverse has

    r_J >= q-10 > q/2-4,             q>=28.                    (C40.7)

But original K>=1, with satellite contributions zero, requires
r_J<=q/2-4. Therefore every J inverse is originally disqualified, despite
its all-one root word. Its slot deficit is w. This is a gate calculation,
not a claim that formal reversibility itself creates current traffic.

## 5. Explicit five-to-one injection; all channels remain in the ledger

At each replacement target choose the five lexicographically least
adjacent borrowed pairs of the actual pure tour J. For each pair, order
its two reconstructed old directions canonically by their vertex-cycle
representation. There are ten distinct donor slots. Order the at most two
marked mixed-channel old directions in the same deterministic fashion.
Give one marked direction the first old orientation from each of the five
blocks, and the other marked direction the second orientation. If only one
is marked, leave the other half unused.

All these donors are identities at this SAME actual column. The sets are
disjoint, and none is a marked mixed-channel slot. In the occupied case,
(C40.6) gives each marked direction

    sum its five donor deficits >= 15w/52
                                 = (2/7 + 1/364) w > h w.    (C40.8)

In the disqualified case each of its five donors has deficit w, which is
more than sufficient. Equation (C40.4) now gives (C40.3). This proves the
shared replacement-column capacity while retaining the complete unchanged
baseline in all seven inverse channels. It does not assume missing blocks
in the mixed channel; that root word is all ones.

The occupied-case inequality holds uniformly for every even q>=28:

    5(q-16)/(8(q-2)) - 2/7
       = (19q-528)/(56(q-2))
       = (4+19(q-28))/(56(q-2)) > 0.                          (C40.9)

Five is the smallest integer justified at the boundary by this common
coarse deficit: four slots give 4*(3/52)-2/7=-5/91<0. This only describes
the certificate's efficiency; it is not a Hall obstruction with four
chosen donors or a need to modify any donor row.

At q=28, k0=52/49. One full pure channel has reserve at least 3/364,
while the entire marked demand is at most 1/686. The stronger bound using
all six pure channels is final load <=4245/4459. The actual flow need not
spend all that slack; the explicit ten-slot injection suffices. At q=28,
its remaining margin is at least w/182=1/71344. These are conservative
analytic bounds, not reported actual loads.

The donors are not themselves reduced a second time. Their lower baseline
is already due to f=beta/W. This proof uses the difference w-f exactly
once at the actual target, and it never counts W-1 as row surplus.

## 6. A separate multi-cycle bound for a two-block connected region

For the paired-interface carrier, suppose a replacement root has no
neighbors in five untouched blocks. Each such block still requires at least
one actual even cycle, while all usable inverse cycles lie in the connected
two-block region (possibly mixed tours). All retained odd channels are the
inactive satellites, and each inverse has matching size m=4.

If any inverse is originally qualified, K<=4/Phi(E_t) forces Phi<=4.
Since every even cycle contributes strictly more than 1/2, there are at
most seven actual even cycles in total. At most two are in the active
region. Let a=sum_active q/(2(q-1)), b=sum_other q/(2(q-1)). Then

    a<=4/3,   b>5/2,
    B_active=a/(a+b)<8/23.                                   (C40.10)

Every actual baseline at an inactive cycle is zero. The complete baseline
on active cycles is <=B_active, and even the older, coarser cap h w on
EVERY actual active inverse direction adds at most h B_active. Thus

    final column load < (1+2/7)*8/23 = 72/161 < 1.             (C40.11)

This includes two occupied actual inverse channels, arbitrary mixed even
tours inside the region, and all their directions. If Phi>4 there is no
qualified inverse at the target, so no marked old row can claim an increment
there. This is a genuine original-K truncation of the active channel count,
not an assumption that only two formal cycles exist.

The hypotheses must be checked for each actual family output. In particular
this capacity theorem alone does not prove existence of a repair root for
small consumed cycles, or finish insertion of every mixed R25 group. Those
are separate source/flow obligations owned by the interface carrier analysis.

## 7. Status and precise remaining scope

Proved in this worksheet: the exact per-slot ledger, its disjoint-donor
certificate, the two marked-direction count under the ordinary-run recipe,
the universal-port original-K dichotomy, the five-to-one actual occupied
slot certificate, and the paired-region capacity bound under its stated
structural hypotheses.

The universal-port graph application is for all selected PURE Hamilton
R25 groups plus the complete original-qualified old I table. It does not
silently include mixed even covers as new groups. The root manuscript must
separately certify the actual supports and selector, the parent rows'
original qualification, total withdrawals once per row, and the existence
of a whole-group direct deficit. None is replaced by this worksheet.

General F remains open, especially replacement columns for which every
potential donor slot is saturated, the original matching does not yield the
port dichotomy, or the replacement lies in another selected pool. A real
joint (36.4) relay/cut is then needed; neither a fixed-cap failure nor a
preclear failure is such a cut. Lean/Lake/CI are not run in this author task.
