# R55 all two-short restoration: original gate removes every two-core Q

Analytic drafter proof for independent review. It applies to EVERY original
R25 source on exact R50+x with two actual C4s and one actual even circle
of length e>=28. The C4s may have ANY actual core intersections. The
two physical C4s are distinct; neither is merged with the other and no
artificial channel labels are attached to sources or targets.

This draft restores every changed SHORT old direction. Complete long
restoration and the whole source-union theorem are separate obligations.
The arbitrary-graph Narayanan conjecture remains open.

## 1. Exact common normalization, actual source gate and complete W

Use exact R50+x and the ORIGINAL R50/R51 root allocations. The selected
induced support U is wholly core, has length 2m-1>=5, and is originally
selected before the four satellite C5s. Their actual directions remain
fixed in each source. These statements are established in R51 section 9.
All relevant I inverses have one operated main Q and those four satellites;
each satellite has zero degree and zero original positive-part K term.

For every profile {4,4,e},

    A=4/3+e/[2(e-1)]=(11e-8)/[6(e-1)],
    w4=1/(12A), we=1/[4(e-1)A], 16w4+2e we=1,
    11/2 < 3A <= 50/9 < 6.                               (1)

For every structural inverse Q of length L, define r as the number of
missing F edges from Q to ALL its matching endpoints and J as its number
of double-absent attachment patterns. The complete values are

    K=max(0,m-r/L)/A,
    D_I=4Lm-4r+2J,
    W=D_I/(4LA).                                        (2)

Admission is ONLY K>=1. Normalized actual weights are beta/W, with
beta=1/(4LA). Any original legal unchanged inverse outside a pool keeps
its own (2); none is rejected merely by the pool-specific lemmas below.

## 2. Every short pool inverse with at least two core Q vertices is rejected

Let the pool root be v, D its complete induced deletion matching, and
p its actual removed C4 block. Suppose the inverse triangle is Q=(v,c,o),
with two adjacent core vertices v,c and one ordinary vertex o. The core
vertex c is outside the selected support U={v} union V(D).

R54 Core fact I (the complete eleven-support external-incidence table)
proves that every external core vertex has at most three neighbors on U.
Since cv is an actual edge, d_D(c)<=2. Also d_D(v)=2 because U is induced.
The two endpoints of p contribute at most two further neighbors to either
v or c. Thus for their COMPLETE degrees a=d_M(v),b=d_M(c),

    a<=4, b<=4,
    ORIGINAL K=max(0,a+b-m)/(3A)<=5/(3A)<1.                (3)

This holds regardless of whether p is ordinary, mixed or wholly core,
and regardless of the other actual C4. It covers ALL two-core Q cells,
including the old R53 B and R54 (2,1,1)/(3,1,2) cases. They are not
admitted through W and cause no withdrawal in this new profile.

For all-core Q the R53 section 11.2 core-triangle incidence proof remains
valid with this larger A. At m=3 it gives K<=1/A or 1/(3A); at m>=4 it
gives K<=1/(3A). All are below one. Its pool-specific hypothesis is
unchanged. The other C4 contributes to A and cannot create a satellite
degree or another odd channel. Thus every all-core Q pool inverse is
also rejected by its ORIGINAL K.

A Q with no core vertex cannot release a core pool root. Therefore every
SHORT old direction that loses mass in the enlarged domain has EXACTLY
one core Q vertex:

    Q=(v,a,b), v core, a,b ordinary.                     (4)

For d=d_M(v), all other Q-matching incidences are F edges. Hence

    r=2m-d, J=0, D_I=4(m+d),
    K=W=(m+d)/(3A), f=1/[4(m+d)].                       (5)

The original gate in this profile is EXACTLY m+d>=6, since m+d is an
integer and (1) holds. This is a consequence of the original gate,
not a replacement admission criterion based on W.

## 3. Exhaustive matching geometry and ONE combined loss per old direction

Only the core root v in (4) can reach an R25 pool. For any such pool,
all ordinary matching endpoints must lie in its one borrowed pair:
otherwise the reconstructed support contains an ordinary vertex and
cannot be an induced main-block odd cycle of length at least five.
The source matching therefore has one of three exact forms.

### O: one wholly ordinary pair p, all other pairs core

Only borrow p can give pools. With D=M minus {p}, if the full original
pool/selector test succeeds, v sees exactly two endpoints of D and both
endpoints of p. Thus d=4, K=W=(m+4)/(3A)>1 and f=1/[4(m+4)].
There are four actual pool outputs, one for each pattern/direction.
They have their own actual H and rho. Their complete loss obeys ell<=4f.

Choose once the least endpoint pair q of the induced path U-v, under
the original fixed order. Borrow q at root v and use both patterns and
both directions, giving four legal exits. Each retains p and is outside
every R25 pool. Add ell/4 to each exit. This is R52's actual endpoint
choice with the NEW A, not the old {4,e} budget.

### A: one mixed pair p={c,o}, all other pairs core

Again only borrow p can give a pool. Let epsilon=1_F(v,c). Then
d=3+epsilon and

    K=W=(m+3+epsilon)/(3A)>1,
    f=1/[4(m+3+epsilon)], ell<=4f.

Use the same globally chosen induced-path endpoint pair q. Its four
root-v outputs are legal and retain the ordinary endpoint of p, so
none is any R25 pool. Give each ell/4. This is the R53 A geometry with
the correct new A and the complete new-domain loss.

### C: all matching pairs core

Define C(v,M) to be the SET of matching pairs p for which root v and
M minus {p} pass the full original induced-support/deletion/selector
test, including zero-demand roots in this geometric set. Put c=|C(v,M)|.
Only root v can give pools, four actual outputs for each such p. The
actual loss is

    ell_s=f sum_(p in C(v,M)) sum_(t in four outputs at p) rho_t,
    ell_s<=4c f.                                        (6)

Every actual target and every original source direction appears once;
different collision pairs cannot produce a duplicate remaining matching.

The complete matching-type classification and the fixed-core obstruction
proved in R54 sections 9.2--9.3 apply unchanged:

| d | Actual pair geometry | c bound | ONE global noncollision q |
| --- | --- | --- | --- |
| 2 | two type-1 pairs, others type 0 | c<=2 | least type-1 pair |
| 3, m>=4 | three type-1 pairs, others type 0 | c<=3 | least type-0 pair |
| 3, m=3 | three type-1 pairs | c<=2 | least NONcollision pair |
| 4 | one type-2 and two type-1 pairs, others type 0 | c<=1 | least type-1 pair |

Type j means j endpoints seen by v. These cases are complete whenever
c>0. Any d=2,m=3 case fails the NEW original gate m+d>=6 and is left
rejected. The fixed-endpoint deletion lemma gives the d=2 c<=2 bound;
the seven-core-triangle/exclusive-neighbor table rules out c=3 at m=3,d=3.
Neither proof depends on the number or size of retained even circles.

Borrow the displayed q at root v, with both patterns and both directions.
These four outputs are legal and nonpools by the matching-type test:
the root's remaining degree is 1 or 3, except m=3,d=3 where q explicitly
fails the full collision test. Give each ell_s/4. All choices depend
only on (v,M), not on an originating pool or on its residual-circle name.

There is no fourth matching geometry. In every case the short source
has one loss from ALL its actual pools, a single four-exit distribution,
and unchanged other edges. Zero-loss rows are unchanged. Complete rows
remain nonnegative and sum to one, with no additional W-1 account.

## 4. ANY actual receiving column: both C4s may send, each is counted once

All chosen roots are core. Every repair borrows a wholly core pair q
while Q minus {v} consists of two ordinary vertices. Thus each actual
short arrival uses a physical C4 R with exactly two adjacent core
vertices and two adjacent ordinary vertices, and removes its UNIQUE
wholly core block q. At most TWO reverse old directions arrive through
this actual R. Their complete matching, Q, retained other C4, and long
circle are recovered from the physical target. There is no additional
inverse multiplicity from a source support name or repair label.

For the fixed target let z be the number of ordinary endpoints in its
remaining matching. Removing q adds only core endpoints, so the value
of z and its paired geometry determine the relevant source class:

* z=2 in one ordinary pair: all arriving short rows are O;
* z=1 in one mixed pair: all arriving short rows are A;
* z=0: all arriving short rows are C;
* any other matching pattern: no selected short arrival.

This classification uses actual matching pairs, not just the count z.
In particular two ordinary endpoints in different mixed pairs cannot
yield O: one borrowed pair could not remove both of them at a pool.

Removing any other block of an actual C4 may give a legal ORIGINAL
inverse; it stays in the complete H if K>=1, with its full W from (2).
It simply is not an arriving repair. The same applies to every long
inverse. The pool-specific two-core/all-core rejection in section 2
is NOT applied to these general receiving-column inverses.

Both actual C4s can satisfy this reconstruction and each can supply two
real directions. The separate T/V witness proves positive losses in
both channels simultaneously for EVERY e>=28. Consequently a blanket
claim of only two arriving short directions in the full column would
be false. All budgets below are summed over the two ACTUAL circles.

## 5. Their complete shared missing-slot budget

For a fixed arriving actual C4 R, the core block q and its two ordinary
neighbors determine the singleton's actual adjacency word on R.

For O or A, q is an endpoint pair of the induced deletion path. Vertex
v sees exactly one endpoint of q, so its cyclic adjacency word has
three ones and one zero. Exactly TWO adjacent blocks fail the closing
test, giving FOUR actual missing directions of total 4w4. The two
reverse arriving rows each add at most f, so

    Delta_R<=2f<=2w4<4w4=S0_R.                           (7)

For C with a type-1 q, the same missing count is four. The table has
c<=2 in every such case, including m=3,d=3, so

    Delta_R<=2c f<=4f<=4w4=S0_R.                         (8)

For C with a type-0 q, the adjacency word is two adjacent ones and two
adjacent zeros. Exactly THREE adjacent blocks fail, giving SIX missing
directions. The table has c<=3, so

    Delta_R<=2c f<=6f<=6w4=S0_R.                         (9)

These are true structural slots at this actual circle, counted with both
old directions. The other circle has a disjoint vertex support and a
different inverse-circle identity. Even when both circles receive,
their missing slots are disjoint members of the ONE formal inverse sum.

Let H be the original COMPLETE qualified normalized column load, S0 the
raw structurally absent slots, SK the raw original-K-rejected slots,
and SW=sum w_R(1-1/W_s) over original admitted slots, over ALL actual
circles and directions. By (1)--(2),

    H+S0+SK+SW=1.

Summing (7)--(9) only over the actual C4s with arrivals gives

    Delta_total=sum_R Delta_R
       <=sum_(R with arrivals) S0_R <= S0,
    H+Delta_total <= H+S0 <=1.                           (10)

This is the COMPLETE shared-column argument. Every unchanged short and
long ancestor remains in H. SK and SW are retained and not repackaged
as additional private reserves. The two physical short channels do
not each receive a fresh copy of 1-H.

Every admitted short row actually satisfies W>=2/A>=27/25 by the integer
gate in (5), so its f is strictly below w4. Thus any nonzero short
arrival leaves strict missing-slot margin; equality in the loose final
bound (10) is not asserted for an actual repaired column.

The intended long policy has ordinary singleton roots. It therefore
cannot add a long repair to any core-root column proved here. A complete
source-union proof must still supply and sum the ordinary-root long
ledgers and verify the profile separation from previous source families.

## 6. Strict progress and remaining boundary

This proves all short-direction restoration for the ENTIRE actual
{4,4,e}, e>=28 profile on the exact graph, not only the two-ordinary
subclass. It retains every originally qualified I row and every unchanged
baseline direction. The proof uses the actual new A to exclude every
two-core Q pool inverse, then charges all arriving short directions to
the real missing slots of their actual receiving circles, once.

The literal T10 witness gives exact loss 1/7 throughout an unbounded
family. The separate T/V common receiver has FOUR arriving directions
through TWO physical short circles, with both losses strictly positive
for every even e>=28. Those proofs, rather than finite controls, establish
that the restoration is applied to genuine old losses.

No direct failure, necessary R36 relay, or deficient full-I cut is
claimed. The full long-direction/source-union proof and all formal
contracts require separate review. This document alone does not prove
the arbitrary-n Narayanan inequality or a graph-level Lean theorem.
