# ROUND47 — two C5 supports on one matching layer

Date: 2026-12-04 (UTC+8). Initial actual local/remote HEAD:
`9bc3a099ed1c1eeab9f0569287d603d32688cc92`.
First strict checkpoint committed and read back BEFORE this continuation:
`b372de34242cca6473cc848df4ff5b651aa8f1c3`.
Research branch only: `narayanan-01-20261201`.

Fixed target: for every n>=1 and simple undirected G, with symmetric 0/1
I+Adj(G), prove per(I+Adj(G))>=H(G). Here H counts directed Hamilton
vertex orderings, reversal separately, with no closing-edge requirement;
F is the complement. **The main conjecture remains OPEN.**

The strict result below is an auxiliary common-table theorem on the EXACT
R46 carrier with ONLY edge 6-10 added: for every even q>=2 and EVERY actual
residual even cover, ALL original-K-qualified R21 rows and ALL original
R25 rows admit one legal unit-row/at-most-unit-column table. It does not
cover the main target's other negative source classes or arbitrary F.
Original definitions: [R21](NARAYANAN_01_ROUND21.md),
[R25](NARAYANAN_01_ROUND25.md), [R36](NARAYANAN_01_ROUND36.md).
See [evidence](../audit/narayanan01/round47/README.md) for independent review,
finite control, exact formalization boundary and real execution records.

## 1. Exact graph and COMPLETE long-odd support classification

Start with A=(0,1,2,3,4), closures 4-5-6-0, 4-7-8-0,4-9-10-0, and
EXACTLY the extra core edges 5-8,7-9,6-10. O is a clique of even size
q>=2, completely joined to all eleven core vertices. There are four
vertex-disjoint induced C5 satellites, each joined only by one bridge to
0. All parts are disjoint. Retain core-before-satellite vertex order and
0<1<...<10 in the core. Thus F is connected and has q+31 vertices.

**Exact support lemma.** Induced odd cycles of length at least five are
exactly the four satellite C5s, the four C7s

    U_B=A union {5,6}, U_C=A union {7,8},
    U_D=A union {9,10}, U_X=A union {5,8},

and exactly TWO core C5s

    T=(0,8,7,9,10), U=(4,5,6,10,9).

There is no other induced long odd length. Ambient triangles are present;
the lemma and the original R25 source restriction do not prohibit them.

Proof. No cycle can cross a satellite bridge. Within core union O, an
ordinary vertex in any cycle of length at least four creates a chord,
since it is adjacent to every other vertex there. Satellite-internal
cycles are exactly their C5s. It remains to classify core induced cycles.

If a core cycle contains 1,2 or 3, their degree-two property forces the
whole path A. Its complementary induced path from 0 to 4 avoids those
three vertices. It cannot use 7-9: both ends see 4, so at least one such
edge is a chord (or the path revisits endpoint 4). Similarly it cannot
use 6-10 because both ends see 0. Delete these two forbidden edges.
The remaining complementary graph has the old bipartite incidence
J={56,78,9-10,58}, with 4 joined to {5,7,9} and 0 to {6,8,10}.
An induced 0-to-4 path is necessarily 0-c-b-4 with bc in J: a later C
vertex would be a chord to 0 and an earlier B vertex a chord to 4.
Thus exactly the four listed C7s occur in this case. Neither new
same-side edge has both ends on any one of these four supports, so each
remains induced.

Now avoid 1,2,3. Removing 7-9 and 6-10 leaves the bipartition
{0,5,7,9}/{4,6,8,10}, so an odd cycle must use at least one of those
two edges. A long induced cycle using 7-9 cannot also contain 4, because
4-7-9 is a triangle; likewise one using 6-10 cannot contain 0.

If it uses BOTH same-side edges, it avoids 0 and 4. The entire induced
graph on the six remaining vertices is the chordless EVEN circle
(5,6,10,9,7,8), with no other edges. Hence it has no odd cycle.
If it uses 7-9 but not 6-10, it lies in the core graph minus 4 with 6-10 deleted.
This graph is a theta with endpoints 0,8 and paths

    0-8, 0-6-5-8, 0-10-9-7-8.

The pair of longer paths forms a C7 with chord 0-8; the other two
pairings give an even C4 and precisely T. Therefore T is the only long
induced odd possibility. The case using 6-10 but not 7-9 is its reflected
counterpart, giving U. Formally the core involution

    0<->4, 1<->3, 2 fixed, 5<->8, 6<->7, 9<->10

interchanges the two same-side edges and T,U while preserving the core.
The listed T/U have no chord. This proves completeness analytically.

## 2. Original R25 selector and ALL actual residual covers

The six listed core long-odd supports are pairwise intersecting: any two
C7s contain A; a C7 meets T at 0 and U at 4; T meets U at {9,10}.
Therefore a vertex-disjoint R25 source contains at most one core odd
support. Every satellite is forced as its entire C5: a bridge is not a
cycle edge, there is no other long cycle inside a satellite, and R25 has
no matching pairs with which to cover its five vertices. The original
odd-count condition k>=5 then forces exactly ONE core odd support plus
all four satellites. There are no two-core-odd R25 sources here.

The selector compares the actual odd supports only. The one core support
is lexicographically first under the retained order. This includes U,
whose least core label is 4: even if 0 lies in the retained even skeleton,
it is not an odd-support competitor. Retained actual directed even
cycles, tours and directions are otherwise unrestricted.

The COMPLETE actual residual graph is O joined to the indicated graph:

| Selected support | Exact residual core graph |
| --- | --- |
| U_B | P4=(8,7,9,10) |
| U_C | P4=(5,6,10,9) |
| U_D | P4=(6,5,8,7) |
| U_X | P4=(7,9,10,6) |
| T | P6=(1,2,3,4,5,6) |
| U | P6=(3,2,1,0,8,7) |

In particular U_C is no longer 2K2 and U_X is no longer P3 plus an
isolated vertex. These changes must not be suppressed by importing the
old R46 residual list. The two C5 residual graphs are both actual P6s.

All SIX families are nonempty at q=2. For O={u,v}, take each displayed
path in its displayed order, append u,v, and close from v to the first
path vertex. This is an actual C6 for the four C7-selected groups, and
an actual C8 for T or U. With u=11,v=12 the U cycle is exactly
(3,2,1,0,8,7,11,12). Adding the four actual satellite cycles gives a
full original R25 source on all 33 vertices, no triangles or matching
pairs in its cover, and original selector U. Any additional even number
of ordinary vertices can be inserted along the ordinary edge u-v, so
nonemptiness holds for every even q>=2.

These examples prove nonemptiness only. The source domain includes ALL
actual long-even covers of each listed residual graph, including several
circles and every permitted tour/direction. No representative cover or
clique replacement is made.

## 3. Real same-layer shared old row, original K and COMPLETE W

For every even q>=6 write O={o_1,...,o_q}, retain all four satellite
cycles and take

    M={0-8,5-6,9-10}, E empty,
    Q=(7,o_1,4,o_2,3,2,1,o_3,...,o_q).

The actual row covers all q+31 vertices; Q has length L=q+5, k=5 and
m=3. All Q edges exist (core 3-2,2-1 or ordinary joins/clique edges).
The two deletion identities are

    D^T_7={0-8,9-10}, D^U_4={5-6,9-10}.

Both roots really belong to Q and their two actual cyclic neighbors are
ordinary. Borrowing 56 at root 7 gives two patterns and two directions,
hence four genuine T pool outputs. Borrowing 08 at root 4 similarly gives
four U outputs. Each output reconstructs its support from root plus ALL
matching endpoints, retains four satellite odd cycles, passes the original
selector, and includes the actual residual even I output. Thus ONE actual
old direction has eight genuine pool incidences across two C5 supports.
Reversal of Q is a separate row.

The five nonordinary Q vertices have exact matching neighborhoods:

| Q vertex | Matching neighbors | Missing count |
| --- | --- | ---: |
| 7 | 8,9 | 4 |
| 4 | 5,9 | 4 |
| 3 | none | 6 |
| 2 | none | 6 |
| 1 | 0 | 5 |

All ordinary vertices see all six matched endpoints. Hence r_Q=25.
The literal directed I counts at released positions are

| Released position(s) | Actual count |
| --- | ---: |
| 7 and 4 | 12 each |
| o_1,o_2,3,2,1 | 0 each |
| o_3 | 2 |
| o_q | 4 |
| o_4,...,o_(q-1), q-4 vertices | 12 each |

For o_1, weak neighbors 7 and 4 do not see opposite endpoints of any
matched pair: both only see endpoint 9 in 9-10; for 08 only 7 sees 8,
and for 56 only 4 sees 5. The next four zero counts have a cyclic neighbor
2 or 3 of matching degree zero. At o_3, vertex 1 supplies one endpoint;
at o_q, vertex 7 supplies two. The other listed positions have two ordinary
neighbors. This proves D_Q=12q-18 from actual patterns.

Each satellite has just one matching-cross edge, its bridge to matched
vertex 0. Thus r_sat=29, its original positive-part K term is zero, and
its ACTUAL I degree is separately zero because two distinct cyclic
neighbors cannot both use that one bridge. Therefore, with
A_Q=(q+6)/(2(q+5)), the COMPLETE quantities are

    K=(6q-20)/(q+6)>=1, W=(6q-9)/(q+6)>K,
    beta/W=1/(12q-18).

At q=6, K=4/3 and W=9/4. The original gate follows from 5q>=26; no
replacement by W>=1 is made. In particular the lower degree 12L-4r
equals 12q-40 and is not used as the literal degree.

This establishes real same-m=3 old-row sharing. It establishes no
overload: the displayed roots 7 and 4 are inactive under R46's T choice
9,10, and 9,10 are matched in this row. It gives no failed allocation,
full-I deficient cut or main-conjecture counterexample.

## 4. C7 continuation: exactly one further exceptional extra pair

The C7 support list is unchanged, so the active internal-root classification
at 1,2,3 still follows from actual matching disjointness. Both core neighbors
of each active root are matched, hence its Q neighbors are ordinary. One
row has one active root, one active closure at roots 1,3, and one or two
disjoint closures at root 2. The A-only choices from R46 remain legal:
borrow 4a at root 1, 0b at root 3, ab at a single root 2, and BOTH 01,34
at a double root 2. Counts are still 4/4 or 8/8, and one actual old row's
combined losses are restored once.

The complete wholly core edge list outside A is now

    J={56,78,9-10,58}, plus 79 and 6-10.

Thus for a SINGLE root-2 signature, an extra wholly core pair p must be
79 OR 6-10; if it were another disjoint J edge, the row would be double.
The case p=79 is possible with first closure 56 or 58; the new p=6-10
case is possible with first closure 78 or 58. Its repair matching

    N={01,34,6-10}

is outside every C7 pool because 6-10 is not in J; root plus matching
support is A union {6,10}, not an induced C7. It has three pairs, so it
cannot be any C5 pool either. The same conclusion holds for p=79.

At an actual root-2 receiving column, single-signature outputs contain
BOTH common pairs 01,34 (now p may be ordinary-containing, 79 or 6-10),
and all selected closure blocks are double zero. Double-signature outputs
contain exactly ONE common pair, with the unique missing pair selected.
These matching classes remain disjoint. At roots 1 and 3 all selected
blocks are also double zero. Accordingly the SAME all-selected-start
injection j->j+1 and unique-common-pair missing-slot argument apply in
each actual receiving circle. There is still just one physical column.

With h=2/3, the R45 equal-cardinality row estimate gives per-exit increase
at most h beta/W<=h w_R using the CURRENT original qualification K>=1.
The complete current graph's inverse ledger then gives

    Delta <= (2/3) S0,
    1-H-Delta >= (1/3) S0+SK+SW >= 0.

ALL K, literal degrees, W and inverse directions in this statement belong
to the new +6-10 graph. No R46 numerical K/W or residual cover is reused.
This closes the C7 layer's specific new-type check, conditional only on
the already established original R21 ledger, independently of the C5 construction below. C7 m=4 targets have three
pairs and are disjoint from all C5 m=3 targets with two pairs.

## 5. Exact graph, actual source domain and preserved baseline

The core has path 0-1-2-3-4, closures 4-5-6-0, 4-7-8-0 and 4-9-10-0,
and EXACTLY the three extra edges 5-8,7-9,6-10. An ordinary clique O of
even size q>=2 is completely joined to the eleven core vertices. Four
vertex-disjoint C5 satellites are singly bridged to 0, with no other
outside adjacency. The core precedes satellites in the vertex order.

This proof directly handles ALL actual original R25 groups selected on

    T=(0,8,7,9,10), U=(4,5,6,10,9).

Each group retains the four actual directed satellite cycles and ANY
actual directed long-even cover of its residual graph. For T the residual
core path is (1,2,3,4,5,6); for U it is (3,2,1,0,8,7); both are completely
joined to O. No representative tour, number of even circles, direction or
q bound beyond even q>=2 is imposed.

Sections 1–2 analytically classify the complete source domain and original
selector; the first checkpoint was independently reviewed and published.
The following argument first treats the T/U subunion, then combines with
Section 4 using the actual matching-layer invariant.

Start with ALL original R21 sources satisfying their ORIGINAL K>=1 gate,
not a W>=1 substitute. For each old row s retain its complete raw I weight
W_s and normalize every actual I edge by f_st=beta_st/W_s. Hence the complete
row has mass one and the established R21 inverse bound gives H_t<=1 at
every target. No unchanged inverse direction or odd-cycle channel is removed.

All T/U pools have exactly two matching pairs, and every I ancestor has
m=3 and five odd channels. All its I outputs still have exactly two pairs.
The C7 pool/ancestor/repair layer has target matching size three and old
m=4, so it is disjoint in actual rows and columns from this C5 layer. The
C7 proof is separate; its K/W must also be recomputed on this exact graph.

## 6. Support-dependent fixed exits and one active type per old row

For EACH of the two new directed rows of EVERY T or U group, send 1/2 to
root 9 and 1/2 to root 10. These are original legal R25 deletion outputs.
The two source directions therefore put aggregate new mass h=1 at each of
the two active actual pools. R36 group uniqueness uses the root plus ALL
matching endpoints and all retained directed data; pools are not duplicated
by an arbitrary support label.

For each active type use the following FIXED old-I repair borrow. The
single extra old matching pair is denoted p.

| Type | Deletion matching D | Fixed repair borrow B | Retained pair C | Unique possible weak core neighbor z | B endpoint missed by root |
| --- | --- | --- | --- | --- | --- |
| T, root 9 | {0-10,8-7} | 8-7 | 0-10 | 4 | 8 |
| T, root 10 | {0-8,7-9} | 0-8 | 7-9 | 6 | 8 |
| U, root 9 | {4-5,6-10} | 4-5 | 6-10 | 7 | 5 |
| U, root 10 | {4-9,5-6} | 5-6 | 4-9 | 0 | 5 |

An actual old ancestor has M=D union {p}, its active root v belongs to
its operated odd cycle Q, and p is disjoint from the selected C5 support.
Indeed D already matches all support vertices except v, and v is in Q.
Its other four odd channels are the retained satellites; Q avoids them.

A single old row has AT MOST ONE of these four active types:

- Distinct active roots cannot coexist: in every root-9 D the vertex 10
  is matched, and in every root-10 D the vertex 9 is matched. A matched
  vertex cannot be another I root, in any old odd channel.
- At root 9, T would require pair 0-10 while U would require pair 6-10.
  These distinct pairs share endpoint 10, so one matching cannot contain both.
- At root 10, T requires pair 7-9 while U requires pair 4-9. They share
  endpoint 9 and again cannot both belong to one matching.

This is an actual-row argument, not merely incompatibility of abstract
labels. One row may have several actual pool outputs in its unique active
type; they are counted together. Its reversed Q is a separate old row.
The shared-row family in Section 3 is inactive under this rule.

## 7. Complete legal-neighbor classification and exact local counts

The exact root neighborhoods show that, after excluding matched support
vertices, the actual Q-neighbors of the active root are either both ordinary,
or the listed unique weak vertex z and one ordinary vertex. They cannot
both be z in a simple cycle, including Q=C3. There are no other core or
satellite possibilities.

For the four types, respectively, the weak vertex sees exactly these
endpoints of the selected fixed borrow:

    z=4 sees 7 but not 8;
    z=6 sees 0 but not 8;
    z=7 sees 4 but not 5;
    z=0 sees 6 but not 5.

Write d_s for the number of ACTUAL active-pool I edges of the old row,
and a_s for the number of selected repair I edges from borrowing B at
that same active root.

If both Q-neighbors are ordinary, borrowing either p or B allows two
attachment patterns and two output directions. Thus d_s=a_s=4.

If one neighbor is z, let c(p) be the number of endpoints of p seen by z.
Borrowing p gives d_s=2c(p), so d_s is 0,2 or 4. Borrowing B has exactly
one legal pattern because z sees exactly one B endpoint, and therefore
a_s=2. These are literal I outputs in F, not formal D signatures.

An actual row is affected only when d_s>0. Every affected row consequently
has a_s>0 and

    0<d_s<=2a_s.

Rows with d_s=0 are unchanged. The genuinely possible weak d_s=4,a_s=2
case is included; equal-cardinality restoration alone does not cover it.
No B/C relay beyond these legal same-root old-I exits is needed.

## 8. All selected repairs lie outside ALL T/U pools; shared targets proved absent

A selected repair output has root v and matching

    N={C,p},

where C is the retained pair in the table and p is disjoint from its
origin support. It is outside its own support's pool because p cannot
be its removed support-internal pair B.

It is also outside the OTHER C5 support's pool, using actual matching
incompatibility rather than a private-column assumption:

- At root 9, every T repair contains 0-10, whereas a U pool contains
  6-10; these cannot both occur in one matching. Conversely a U repair
  contains 6-10 and cannot be a T pool containing 0-10.
- At root 10, every T repair contains 7-9, whereas a U pool contains
  4-9. The shared endpoint 9 excludes equality in either direction.
- A target's singleton root is part of its identity, so a root-9 repair
  cannot be any root-10 or inactive-root pool, and conversely.

The SAME argument proves that an actual receiving repair column cannot
receive selected increments from both supports: at root 9 its matching
cannot contain both retained pairs 0-10 and 6-10; at root 10 it cannot
contain both 7-9 and 4-9. Distinct roots are distinct actual columns.
Thus each actual receiving column has at most ONE of the four types.
This disjointness is derived from the graph and matching, not assumed.

Its two-pair matching also excludes every C7 pool/repair column. These
facts leave active pools, inactive pools and receiving repair columns
as genuinely disjoint actual classes for the present construction.

## 9. One complete old-direction loss and restoration

Let H_t be the full original normalized old load at an active pool t.
Since h=1, its excess after adding new mass is

    delta_t=(H_t+1-1)_+=H_t.

Withdraw all existing old mass on every active pool. Equivalently use
lambda_t=1 whenever H_t>0, and zero if H_t=0. Every occupied pool edge
has H_t>0, so this removes each affected row's full pool traffic.

For its unique active type, all d_s pool edges operate the same actual Q
and retain the same old even skeleton. Its a_s selected repair edges do
so too. They therefore have the same raw beta_s and the same COMPLETE
W_s. Put c_s=beta_s/W_s and remove the combined mass

    ell_s=d_s c_s

ONCE from this actual old direction. Add ell_s/a_s to each selected repair
edge. All other edges and channels remain unchanged. The complete row
stays nonnegative and has total one. Since every final edge is part of
that nonnegative unit row, it is at most one, satisfying R36's u_st=1.

The bound d_s<=2a_s gives on every receiving edge

    0<=Delta_st=ell_s/a_s<=2 beta_s/W_s<=2w_R.

Here W_s>=K(s)>=1 uses the ORIGINAL gate. The exact receiving-channel
identity is beta_s=w_R, where R is the newly made actual even circle and

    w_R=1/[4(|R|-1)Phi(E_t)].

No excess W_s-1 is spent a second time after normalization. The R46
`finite_row_restoration_at_most_twice` theorem has the correct finite
P/A cardinality hypothesis for this local arithmetic. Its graph-specific
hypotheses and the common-column argument are not asserted to be Lean-formalized.

## 10. One actual receiving circle pays every selected increment into its column

Fix a complete actual receiving column t: singleton root, matching,
retained directed odd cycles and the ENTIRE actual even cover. Section 8
proves that its selected increments have at most one active type. Thus
they must all have borrowed that type's ONE fixed pair B.

Its two vertices occur in at most one actual even circle R, and can form
an adjacent block at most once there. If they are not adjacent, or outside
inverse attachments fail, this type contributes nothing. Otherwise R21's
exact inverse reconstruction leaves at most TWO old directions for that
actual block. Qualification and positive pool loss can only reduce this
set. No factor from the number of groups, supports or retained circles is
introduced.

The last column of the table gives a vertex of B missed by the target
root: vertex 8 for either T type and vertex 5 for either U type. On that
SAME circle R the root-adjacency word therefore has a zero, say at index j.
For an adjacent block starting at k, inverse usability requires the root
to see R_(k-1) and R_(k+2). The zero makes starts j+1 and j-2 unavailable.
These starts are distinct modulo |R| because |R|>=4. Each has two potential
old direction slots, so there are at least four structurally missing
inverse directions on that same R, also when R=C4.

Consequently the actual total selected increment into this one column obeys

    Delta_t<=2*(2w_R)=4w_R<=S0(t).

Here S0 includes every actual circle once. There is no support-private
copy of R, of a missing direction, or of the actual residual capacity.

Use the COMPLETE original inverse ledger:

    1-H_t=S0(t)+SK(t)+SW(t),
    S0(t)=sum_R 2(|R|-b_R)w_R,
    SK(t)=sum_R (2b_R-|Q_R|)w_R,
    SW(t)=sum_R sum_(alpha in Q_R) w_R(1-1/W_(s_alpha)).

b_R counts actual structurally usable blocks, Q_R contains ALL their
original-K-qualified inverse directions, and every W is that source's
complete normalization on this NEW graph. All terms are nonnegative.
All nonselected inverses, including qualified rows with no active type,
remain in H_t with their original normalized weight. Thus

    1-H_t-Delta_t >= SK(t)+SW(t) >= 0.

At active pools the final load is exactly one: old load zero, new load one.
Inactive pools receive no modification and retain H_t<=1. Other targets
are unchanged or obey the receiving-column inequality above. Each new
source direction has two legal half-edges summing to one; every old row
still has complete unit mass.

**All-cover C5 theorem.** On the stated graph, simultaneously for
every even q>=2, ALL original-K-qualified R21 rows and ALL actual T/U-selected
R25 rows admit a legal unit-row, at-most-unit-column table using only the
original R36 edges with u=1. Every actual residual even cover, tour and
retained direction is included. Together with Sections 1–4, the matching-layer invariant yields the full
specified R21/R25 auxiliary union on this exact graph. This is not the permanent conjecture,
not all negative sources, and not a theorem for arbitrary F.

## 11. Unbounded necessity of positive old-mass withdrawal

This statement applies separately to T and U; it does not manufacture
cross-support overload. Let N>=10 be even and q=5N-6. Take four pure-ordinary
C_Ns and one mixed C_N consisting of the support's entire residual P6 followed
by N-6 ordinary vertices. All five circles are actual disjoint even cycles
and cover the residual q+6=5N vertices. Retain four satellite cycles.

At ANY one of the five roots v of that induced C5, each ordinary-circle
block has two actual old inverse directions. Such a row has m=3, old
L=N-1 and only the nonordinary vertex v on its operated Q. Vertex v sees
its two support neighbors among the four D endpoints and both ordinary
borrowed endpoints. Hence r_Q=2 and the literal main-channel degree is

    D=12(N-1)-8=12N-20.

One can count this directly: the two Q positions adjacent to v each have
four fewer outputs than an ordinary-neighbor release; all other releases
have all twelve outputs. Each satellite sees at most its one bridge to
matched vertex 0. Its original positive-part K term and its literal I
degree are separately zero, whether that bridge endpoint is matched or
lies in Q/retained E. The main normalization is

    A=Phi(E_t)=5N/[2(N-1)], beta=1/(10N),
    COMPLETE K=W=(6N-10)/(5N)>=1,
    f=1/(12N-20).

The four ordinary channels alone therefore supply, at EACH pool root,

    H_t >= 4*(2N)/(12N-20)=4N/(6N-10)>2/3.

The entire five-root direct residual of this actual group is at most

    sum_v(1-H_(g,v)) <= 5(2N-10)/(6N-10) < 5/3 < 2.

Its two new source directions demand two units, so some old mass must
move under EVERY legal direct root allocation. This unbounded analytic
carrier justifies nonvacuous withdrawal; the common proof is not merely
filling empty columns. No finite q sweep is used as a proof.

## 12. A genuine unbounded failure of the OLD R46 root-10 exit choice

The new rule at T, root 10 is necessary for this particular repair design:
the old R46 choice borrowed 7-9 and retained 0-8; the new choice borrows
0-8 and retains 7-9. Here is a true original-K-qualified obstruction to
that OLD fixed exit, not an obstruction to the complete I relation.

For every even q>=4 use zero-based ordinary labels O={o_0,...,o_(q-1)},
keep four satellite cycles, and take

    M={0-8,7-9,5-o_0}, E empty,
    Q=(10,6,o_1,1,2,3,4,o_2,...,o_(q-1)).

The Q edges exist and the row covers every vertex once; L=q+5 is odd.
The matching neighborhoods and missing counts of its nonordinary vertices
are exactly:

| Q vertex | Matched F-neighbors | Missing count |
| --- | --- | ---: |
| 10 | 0,9,o_0 | 3 |
| 6 | 0,5,o_0 | 3 |
| 1 | 0,o_0 | 4 |
| 2 | o_0 | 5 |
| 3 | o_0 | 5 |
| 4 | 5,7,9,o_0 | 2 |

Thus r_Q=22. Ordinary vertices see all six matching endpoints. Each
satellite has r_sat=29 because 0 is matched; its positive-part K term is
zero. Hence the ORIGINAL COMPLETE qualification is

    K=(6q-14)/(q+6)>=1 for every even q>=4.

The literal release counts are as follows, including q=4 when the middle
ordinary category is empty:

| Released position | Actual directed I count |
| --- | ---: |
| 10 | 6 |
| 6 | 6 |
| o_1 | 2 |
| 1 | 2 |
| 2 | 0 |
| 3 | 2 |
| 4 | 2 |
| o_2 | 8 |
| o_(q-1) | 6 |
| each middle o_3,...,o_(q-2), q-4 vertices | 12 |

For example, release o_1 has cyclic neighbors 6 and 1. They both see
endpoint 0 of 08, which supplies no opposite-end pattern, and neither
sees 79; their sole pattern uses 6-5 and 1-o_0. Release 2 has neighbors
1 and 3, which do not see opposite endpoints of any matching pair.
The other entries follow from a single weak neighbor's displayed matching
degree, or at release 3 from neighbors 2 and 4 using pair 5-o_0.

Thus D_Q=12q-14. Every satellite's literal I degree is separately zero,
because its two distinct cyclic neighbors cannot both use the sole outside
bridge. Therefore the COMPLETE normalization is

    beta=1/[2(q+6)],
    W=(6q-7)/(q+6)>K,
    f=1/(12q-14).

At active root 10 its Q-neighbors are 6 and o_(q-1). Weak 6 sees BOTH
endpoints of p=5-o_0, so d=4 and the active pool traffic is positive.
But 6 sees NEITHER 7 nor 9: the old R46 borrow 79 has a=0. It cannot
restore this genuine loss. The new borrow 08 has exactly one legal
pattern since 6 sees 0 but not 8, giving a=2 as required. Each selected
repair edge gains 2/(12q-14), and each old direction is conserved once.

The named receiving target has root 10, matching N={79,5-o_0}, and

    R=(6,o_1,1,2,3,4,o_2,...,o_(q-1),8,0).

Its fixed 08 block reconstructs exactly the TWO selected old directions,
so its actual total increase is

    Delta=4/(12q-14)=2/(6q-7)>0.

For even q>=6, |R|=q+6 and the root-adjacency zeros have zero-based indices
{2,3,4,5,q+4}. The unavailable starts are exactly
{0,1,2,3,4,5,6,q+2,q+5}: nine distinct starts. With
w_R=1/[2(q+6)], the same physical circle therefore gives

    S0=9/(q+6),
    S0-Delta=(52q-75)/[(q+6)(6q-7)]>0.

At q=4 the equality q+2=6 merges one start, giving eight missing starts
and S0=4/5 separately. Complete H, SK, SW and every unselected inverse
remain in the column; this calculation does not replace them or claim
S0 is its entire residual. It proves exact positive restoration on an
unbounded family, independently of the necessity family in Section 11.

This proves only that blindly retaining the OLD fixed exit fails after
the graph change. It proves no failure of all allocations, no overload
of the proposed repaired table, no deficient cut in full original I,
and no permanent counterexample.

## 13. One named q=4 control and complete unchanged inverses

The following analytic calculation was independently reconstructed by a
fresh verifier given only the named input, original definitions and public
repair recipe, without the predicted values or prior verifier code. Its
actual exact-arithmetic execution returned zero and agreed with these values;
the evidence index archives the portable source and ONE full raw ledger.

Input: q=4, O={11,12,13,14}, so o_0=11,o_1=12,o_2=13,o_3=14; satellite
C5s on 15..19,20..24,25..29,30..34, singly bridged from their first vertices
to 0. Exact core has added 58,79,6-10. Target:

    root=10,
    N={7-9,5-11},
    R=(6,12,1,2,3,4,13,14,8,0),

plus the retained directed four satellites. The raw inverse weight is
w_R=1/20. With ZERO-BASED R indices, the root-adjacency zeros are
{2,3,4,5,8}, and the unavailable adjacent-block starts are
{0,1,2,3,4,5,6,9}. Thus exactly two actual usable blocks remain:

| Actual block | r | Literal main degree | Original K | Complete W | Active repair status |
| --- | ---: | ---: | ---: | ---: | --- |
| (14,8) | 22 | 30 | 1 | 3/2 | qualified but inactive; retained unchanged |
| (8,0) | 22 | 34 | 1 | 17/10 | selected T10 weak d=4,a=2 |

Each block gives two old directions. For the first block an old direction
may be written Q=(10,0,6,12,1,2,3,4,13), M={79,5-11,14-8}; its release
counts in that Q order are 6,2,6,2,4,0,2,4,4, summing to 30. This keeps
the unmodified qualified inverse explicitly in the ledger.

Consequently the COMPLETE analytic and independently observed numbers are

    H=2/30+2/34=32/255,
    S0=4/5, SK=0, SW=19/255,
    Delta=4/34=2/17,
    final slack=1-H-Delta=193/255.

For the selected block the old borrowed-79 exit count is zero and the new
borrowed-08 count is two. The independent ledger reconstructs all 20 formal direction slots, 16
structurally missing slots and four actual inverse rows, all original-K
qualified. Each selected row has four real active-pool outputs in four
actual directed R25 groups and two legal repair exits; its complete loss
is 2/17, added as 1/17 per exit. The two unchanged qualified rows remain.
The final column load is 62/255 and slack 193/255. This one named control
is evidence for literal operations and normalization; the unbounded theorem
is supplied by the structural arguments above, not this finite execution.

## 14. Exact Lean hypotheses and actual execution scope

The graph-level common-table theorem is an analytic proof, with independent
hash-bound review. The formalized sublemmas have the following exact scope.

### 14.1 Retained R44 missing slots and R45/R46 row restoration

R44's one-zero/four-directions statement uses an actual cyclic index space
ZMod N with N>=4. A zero at j makes starts j+1 and j-2 unavailable; their
distinctness is proved even for N=4. The two-direction factor is explicit.
It does not assert a missing F edge or identify a selected actual inverse
block automatically. Those graph facts are proved in Sections 6–10.

R45 uses finite disjoint sets P,A in a finite outcome type, equal positive
cardinality, c>=0, 0<=h<=1, 0<=lambda(t)<=h for t in P, f>=0 on ALL outcomes,
and f(t)=c on P. Its update removes lambda(t)f(t) on P and distributes the
ACTUAL total loss equally on A. It proves complete sum conservation,
nonnegativity, pointwise formulas and an increment bound hc.

R46 retains those sign, constant-pool, disjointness and full-outcome
hypotheses; it instead assumes |A|>0 and |P|<=2|A|, and derives increment
<=2hc with the same conservation conclusions. The explicit signs remain
required even when P is empty. The R47 application uses h=1, c=beta/W,
the actual disjoint pool/repair output sets and their proved d<=2a.
No graph legality or complete-column conclusion is imported from this
finite arithmetic theorem. Original R44/R45/R46 source bytes are unchanged.

### 14.2 New actual-matching exclusivity

The exact source is [Narayanan47MatchingExclusivity.lean](../Narayanan47MatchingExclusivity.lean),
SHA256 `968f19c61369cb4539f9f0f5b887f7c2c26aa22f1ae8ef9bde7df87e7a9b0752`.
V is an arbitrary vertex type with decidable equality; c:Fin11->V is
injective. There is no finite-graph or q bound in this interface. Edge
means a finite vertex set, and M,N are finite collections with their OWN
pairwise-disjoint hypotheses, spelled `(M : Set (Edge V)).Pairwise Disjoint`
and separately the same for N in the actual Lean API.

The root, retained pair and borrowed pair are exactly the four entries in
Section 6. Active requires the root in Q and BOTH actual pairs in M.
Q is disjoint from M.biUnion id; in the graph application Q may be the union
of ALL old odd-cycle vertices. Repair requires the SAME target vertex v
to equal the type's root and the retained pair to belong to N. It is a
necessary signature, not a sufficient legal-I inverse test.

Three public theorems are proved:

- `matching_edges_equal_of_shared`: two matching edges sharing a vertex
  must be equal, from pairwise disjointness.
- `active_type_unique`: under core injectivity, M's matching hypothesis
  and Q/matching-vertex disjointness, any two Active types are equal.
- `repair_type_unique`: under core injectivity and N's OWN matching
  hypothesis, any two Repair types at the SAME v are equal.

They derive the matching exclusion used in Sections 6 and 8; they do not
assume private columns. The interface permits pairwise-disjoint finite
endpoint sets generally, a stronger statement than restricting all edges
to cardinality two. The four concrete pairs are two-point sets from c's
injectivity, and every actual graph matching meets the stated hypotheses.

### 14.3 Real execution and limits

The implementer actually compiled the frozen source, generated its scratch
object and imported it for definition/type/axiom prints. Its initial API
and package-root command failures are retained alongside the successful
runs. Root's actual five-target Lake build, notation check and all 28 public
declaration axiom checks completed with exit zero under Lean 4.36.0. The
new module contributes three declarations; it does not duplicate the R46
row theorem or replace the unchanged original target module.

The evidence index records the fresh verifier's separate run and each
remote research-CI execution at its tested commit SHA. The new workflow is
restricted to `narayanan-01-20261201`, builds this explicit target, prints
the actual Active/Repair definitions and theorem types, and verifies source
hashes and axiom closures. Successful local checks do not stand in for a
remote run; actual run/job/step records and decoded logs identify that scope.

Only propext, Classical.choice and Quot.sound occur in the checked axiom
closures. Induced-support classification, the full selector/cover domain,
I-edge legality, literal degree and original K/full W formulas, exact inverse
reconstruction and the graph-level common-capacity theorem are NOT Lean
formalized. The main permanent inequality remains open.

## 15. Failure boundaries and first remaining obligation

The exact added-6-10 carrier has no remaining T/U/C7 common-table obligation
within the original R21/R25 source union. The old R46 T10 borrow79 rule
fails on the originally qualified family of Section 12, and the current
borrow08 replacement supplies legal exits. The sharing family of Section 3
establishes neither active overload nor a deficient cut. The positive
withdrawal proof of Section 11 rules out a direct-only allocation in its
specified groups, not the full original residual network.

The first unclosed structural extension is to remove this exact carrier's
four-type matching exclusions. If additional induced supports permit one
old row to have several active types, its combined pool loss must still be
restored ONCE. If their retained pairs are compatible in one physical target,
several distinct selected blocks may coexist in its actual even cover; the
one-fixed-block argument in Section 10 no longer applies. The required next
bound is their TOTAL increment <=S0+SK+SW, using all original qualifications,
whole W and unchanged inverse directions. This is a precise proof obligation,
not a claim that such an extension has an overload or a full-I deficient cut.
No third-support construction or minimal deficient cut is claimed here.

The larger arbitrary-F source union, other negative sources and the original
arbitrary-n permanent inequality remain open. A repair-rule obstruction,
a failed common-allocation certificate, a deficient cut of the complete
original I relation, and a counterexample to the permanent inequality are
four different claims; this round proves only the first where explicitly
stated, and proves a positive common certificate on the exact graph.
