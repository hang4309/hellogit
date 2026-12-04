# Independent review of the named short-circle pair and its unbounded extension

Date: 2026-12-04. Exact graph: the twelve-core R51 graph, with
`O={o0,o1,o2,o3,o4}` and the same four single-bridge C5 satellites.

## Verdict

**PASS for the specified identities, degrees, original qualifications,
complete normalizations, and two-block capacity calculation.** Both named
old rows are actual original-qualified rows with `K=1`. They meet distinct
original R25 pools and share the same actual receiving column. The
two-block local repair fits after retaining every other original old
baseline. Moreover, section 6 proves that these are all originally
qualified inverses of this receiving column that can incur any direct
R25 pool loss, throughout the unbounded family. This does not establish
the complete short-circle joint table, and does not exhibit a deficient
R36 cut.

One numerical clarification: with largest residual length `B=6`, the
zero-load profile threshold is `3-2/5=13/5`, rather than the `B=4` value
`7/3`. Here `Phi=6/5`, so the strict zero-load criterion fails either way,
but `13/5` is the actual threshold to record for this profile.

## 1. Exact covers and one physical receiving column

Fix the actual directed even circles

    R=(0,8,o0,6,5,x),
    S=(1,2,3,4,o3,o4).

The receiving column has singleton root 10, complete remaining matching
`D={79,{o1,o2}}`, the two circles `R,S`, and the four fixed directed
satellite C5s. Every displayed cycle edge is an actual F-edge.

The two old rows, each with the same retained `S` and four satellites,
are

    Q_T=(10,o0,6,5,x),   M_T={08,79,{o1,o2}},
    Q_V=(10,x,0,8,o0),   M_V={56,79,{o1,o2}}.

Each row covers the twelve core and five ordinary vertices exactly once
through its `Q`, three matching pairs, and `S`. Together with the four
satellites, these are complete negative covers on 37 vertices. Their
main odd cycles have length five; their total odd-circle count is five.

Inverting the adjacent block `08` of `R` gives `Q_T,M_T`. Inverting the
adjacent block `65` gives `Q_V,M_V`. The forward directed R tour is the
same physical tour in both cases, and `S`, the remaining matching, and
all satellite directions also agree. Reversing each old `Q` produces a
second actual old row; it does not produce a second account for the same
row. Both old directions can enter each of the two directions of `R`.

## 2. Original K and complete W, calculated independently

Only the main `Q` channel is active. Each satellite has at most one
F-edge to the matching, so its actual I degree and original positive-part
K term vanish. The exact normalizations for both rows are

    A = Phi({S}) + 6/(2*5) = 3/5+3/5 = 6/5,
    beta = 1/(4*5*A) = 1/24.

The main-cycle matching-cross counts are both `r_Q=9`. One direct check
is to list the missing counts of the core Q vertices against the four
core matching endpoints; ordinary vertices contribute zero:

| Row | Core Q vertices, in displayed order | Missing counts |
| --- | --- | --- |
| T | 10,6,5,x | 2,2,2,3 |
| V | 10,x,0,8 | 2,3,3,1 |

Consequently both complete original gates equal

    K = (3-9/5)/(6/5) = 1.

To determine the complete raw mass, every root, all three borrowed pairs,
both attachment patterns, and both output directions were checked for
these two specified rows only. Let `J` denote the R36 section 7 count of
patterns in which both required cross edges are absent; this notation
avoids confusing it with the target's old load `H_p`. The exact identity
is

    D = 4(5*3-r_Q)+2J = 24+2J.

The literal counts are:

| Row | Borrowed pair | Directed outputs | Double-absent patterns |
| --- | --- | ---: | ---: |
| T | 08 | 10 | 1 |
| T | 79 | 4 | 4 |
| T | o1o2 | 20 | 0 |
| V | 56 | 8 | 0 |
| V | 79 | 2 | 3 |
| V | o1o2 | 20 | 0 |

Thus the proposed numerical data are exact:

| Row | r_Q | J | D | Original K | Complete W=D*beta |
| --- | ---: | ---: | ---: | ---: | --- |
| T | 9 | 5 | 34 | 1 | 17/12 |
| V | 9 | 3 | 30 | 1 | 5/4 |

The pair `5/3` in an informal description means the two separate
correction counts 5 and 3; it is not their quotient. The full individual
root counts appear in `check_next_profile.out`.

## 3. The actual pool sets and the two common outside exits

In either old matching, borrowing one of its core pairs leaves the
ordinary pair `o1o2`. An R25 reconstruction would then contain ordinary
vertices, which cannot belong to an induced odd cycle of length five.
So any R25 pool must borrow `o1o2` instead.

For the T row this leaves `D_T={08,79}`. Its core induced path is
`0-8-7-9`; among the core vertices of `Q_T`, only 10 closes that path as
an induced C5. Thus the only pool type is original `T10`.

For the V row it leaves `D_V={56,79}`. The core path is `6-5-7-9`;
among the core vertices of `Q_V`, only 10 closes it as an induced C5.
Thus the only pool type is original `V10`.

At root 10, borrowing `o1o2` permits both patterns and both directions,
so each old row has exactly four actual pool outputs. There are no
additional pool outputs from a new support. Every pool has two residual
C6s, hence the same actual source profile `m=3,t=2,min=max=6`.

The root-10 cyclic neighbors of either old `Q` are `x` and `o0`.
Borrowing `08` in the T row gives exactly one legal pattern because
`x` sees 0 and misses 8. Borrowing `56` in the V row also gives exactly
one legal pattern because `x` sees 5 and misses 6. Each pattern has two
actual output directions. These two exit sets are exactly the same
two physical columns, namely the two directions of the displayed `R`
with `D={79,{o1,o2}}` and the fixed spectators.

These columns lie outside every original R25 pool: their reconstructed
support contains the ordinary matching vertices `o1,o2`, which each
have degree four in that five-vertex support. Matching size rules out a
longer R25 support at the same column.

## 4. One shared reserve pays this local pair

Put `w=1/24`, `c_T=w/W_T`, `c_V=w/W_V`, and retain the original R50
allocations `h_T10=1`, `h_V10=1/2`. For each old directed row, the total
pool loss obeys

    ell_T=4c_T,
    ell_V<=2c_V.

The T equality follows because each of its four pools has positive old
load from these admitted inverses and aggregate new demand one. The V
inequality uses only `rho<=h_V10=1/2`; no claim about the actual total
V-pool load or strictly positive V withdrawal is needed.

Distribute each single loss equally over its two actual common exits.
At either receiving column, summing both old directions of each row
gives baseline `2c_T+2c_V` and added load at most `4c_T+2c_V`.
Thus these four directions together contribute at most

    (6/W_T+4/W_V)w
      = (72/17+16/5)w
      = (632/85)w < 8w.

This inequality is paid by a physical shared reserve. Root 10 has
adjacency word `(1,0,1,1,0,1)` around the displayed R tour. The adjacent
blocks `(o0,6)` and `(x,0)` both leave 8 and 5 as the two endpoints that
would need to join root 10. Both joins are absent. These are exactly
two invalid adjacent blocks of this R, supplying four absent inverse
directions, hence `4w` of raw missing-slot reserve.

The selected `08` and `65` blocks supply four raw inverse directions,
with raw mass `4w` and actual normalized baseline

    (2/W_T+2/W_V)w=(256/85)w.

Their own already-normalized slack is therefore
`(4-256/85)w`; it is counted only once. The missing four directions plus
this exact normalization slack can pay the selected increment
`(376/85)w`, leaving

    [8-632/85]w=(48/85)w=2/85

unused. Every other originally qualified inverse at this physical
column may retain its full existing normalized weight; no computation
of the full old pool loads is needed for this restricted capacity claim.
Equivalently, the 16 other formal inverse slots across `R,S` contribute
at most `16w`, and the resulting complete old baseline plus these local
increments is at most `16w+(632/85)w=83/85`.

This proves that the specified pair is not itself a deficient local
cut. It does not authorize reusing its four missing directions for
other repairs. Additional modified rows must be included in the same
physical receiving-column ledger.

## 5. An unbounded analytic family of the same local pair

The q=5 case extends without another row enumeration. For any even
`e>=6`, put `q=e-1` and keep `Q_T,Q_V`, both old matchings, the receiving
`R`, the ordinary pair `o1o2`, and all four satellites exactly as above.
Replace the retained circle by

    S_e=(1,2,3,4,o3,...,o_(e-2)).

There are `e-4` ordinary vertices in this circle, so its length is `e`;
it is an actual F-cycle and the full source cover contains exactly
`12+(e-1)+20=e+31` vertices. Since `e` is even, `q` is odd as required.
Every newly added ordinary vertex lies only in the retained circle.
All Q-to-matching adjacencies, pool reconstructions, and common exits
are unchanged. In particular, the exact `r_Q=9`, double-absent counts
`5,3`, and degrees `34,30` hold throughout the family.

The exact parameterized quantities are

    A = 3/5+e/[2(e-1)] = (11e-6)/[10(e-1)],
    11/10 < A <= 6/5,
    K = 6/(5A) = 12(e-1)/(11e-6) >= 1,
    W_T = 17/(10A) = 17(e-1)/(11e-6) >= 17/12,
    W_V = 3/(2A) = 15(e-1)/(11e-6) >= 5/4,
    w_R = 1/(20A) = (e-1)/[2(11e-6)] >= 1/24.

For example, `6/5-A=(e-6)/[10(e-1)]` and
`K-1=(e-6)/(11e-6)`, making both gate and normalization directions
explicit. Only actual original-qualified rows have been used.

The normalized per-edge weights are particularly simple:

    c_T=w_R/W_T=1/34,
    c_V=w_R/W_V=1/30.

The same four selected inverse directions and their coarse increments
therefore have constant total at most

    6c_T+4c_V = 79/255
      = (6/W_T+4/W_V)w_R
      <= (632/85)w_R < 8w_R.

The two actual missing blocks on R are unchanged, and still supply four
missing directions. Their resource plus the selected four directions'
own normalization slack is one physical account, as in section 4.
This comparison retains every other old inverse baseline, including
all inverse choices of the longer actual circle `S_e`: its raw inverse
weight is `w_Se=1/[4(e-1)A]`, and the full formal sum is exactly

    12w_R+2e w_Se=1.

After removing the four missing R directions and the four selected R
directions from that formal sum, all other actual normalized baselines
sum to at most `1-8w_R`. The full old column plus this local pair's
increments is therefore at most

    1-(48/85)w_R <= 83/85.

Thus this specific common-circle pair is a strict local partial repair
for every even `e>=6`, with uniform unused capacity at least `2/85`.
There is no need to rerun this pair at larger e. No actual V-pool load
was computed, and no claim that its withdrawal factor is positive is
made. The classification below checks that no other originally qualified
inverse at this receiving column can have a direct R25 pool loss.

## 6. Complete classification of possibly affected receiving inverses

This classification requires no new graph or source enumeration. Fix one
of the displayed physical receiving columns, with actual circles `R,S_e`
and remaining matching `D={79,p}`, where `p={o1,o2}` is wholly ordinary.
Every original I inverse selects exactly one adjacent block `B` on one
of these two circles and reconstructs matching `M={79,p,B}`.

If this inverse row has any R25 pool output, that operation must borrow
`p`: otherwise the complete remaining matching still contains ordinary
vertices, contrary to the core-only induced support proved in R51
section 9. After borrowing `p`, the pair `B` also has to be entirely
core. The induced graph on the four endpoints of `79` and `B` must be
exactly a P4, since it is what remains after deleting the root of an
induced C5. This necessary condition applies to every possible pool
root and every support, including new supports containing x.

On the displayed R tour, the only all-core adjacent blocks are
`08`, `65`, `5x`, and `x0`:

- `08` and `65` give exactly the previously counted T and V inverses,
  with two old directions each.
- `x0` is illegal as an inverse block: the remaining path endpoints
  are 8 and 5, neither adjacent to root 10.
- `5x` gives the legal candidate

      Q_X=(10,0,8,o0,6), M_X={5x,79,p}.

  Its core Q vertices `10,0,8,6` miss respectively `2,3,2,3` of the
  matching core vertices `5,x,7,9`. Hence `r_Q=10`. Its complete
  original gate, with all satellites still zero, is

      K_X=(3-10/5)/A=1/A<10/11<1.

  Thus both old directions are rejected by the original gate for every
  even `e>=6`, regardless of their actual W. This candidate is not
  admitted on the strength of its legal operations.

On `S_e`, the only all-core adjacent blocks are `12`, `23`, and `34`,
for every e in the family. The endpoint supports with `79` fail the
required induced-P4 condition:

- For `12` or `23`, there is no cross edge to either 7 or 9, so the
  two matched edges are disconnected.
- For `34`, the support contains the triangle on `4,7,9`.

Every other adjacent block on either actual circle contains an ordinary
vertex and was already excluded by the remaining-matching argument.
This exhausts all formal original inverse possibilities, both source
directions, and both possible consumed circles. Every original-qualified
inverse with a possible direct R25 pool loss is therefore exactly one
of the T/V directions already budgeted. All other actual original
baselines may remain untouched.

Consequently the `83/85` upper bound is a complete repair budget for
this receiving class under direct redistribution of all such pool
losses. It does not merely ignore an unknown additional direct-pool-loss
competitor at the same column. If a later construction adds relay
traffic through rows without original pool losses, that traffic must
enter the same physical ledger before the spare capacity can be used.

## 7. The exact remaining role of this profile

The actual associated R25 pools have

    m=3, t=2, B=6, Phi(E)=6/5,
    m-(2m-4)/(B-1)=13/5.

They fail the strict zero-load criterion and lie below every applicable
large-circle cutoff. They are actual covers on the exact graph, with
original-qualified old traffic explicitly exhibited above. Thus they
provide a concrete profile for the next investigation.

Throughout the unbounded extension, the associated pool lengths are
`{6,e}`, so the minimum length stays six and `t` stays two. Its largest
length is `B=e`, with zero-load threshold `3-2/(e-1)>=13/5`, whereas
`Phi=A<=6/5`. Thus these actual pool profiles remain outside the newly
proved source domains for every even `e>=6`.

The named pair and all possible direct-pool-loss competitors at its
receiving class are already closed by sections 5--6. The
unclosed question is how to include all relevant new source groups and
all other actual losses and repair traffic in one complete table.
This audit does not compute all original-qualified pool inverses, all
actual pool loads, or the complete restored table for this profile.
It does not claim that direct repair fails or that a relay is necessary.

## Executed evidence

`check_next_profile.py` was executed successfully with exit code zero;
the full actual output is `check_next_profile.out`. It constructs only
the specified q=5 instance of the exact R51 family and counts only the
two named old rows, their reversals, and the six adjacent blocks of the
one named receiving R. It separately checks the one specified `5x`
candidate's original gate and the fixed core-block exclusions. It does
not sweep graph orders, odd supports, cycle covers, or candidate rows.
The unbounded
extension uses analytic invariance of the literal row data and exact
coefficient identities in the same script; no extra graph or graph-order
case is generated for it. The checks use exact integer and rational
arithmetic. No Lean, Lake, CI, commit, or
push was performed by this reviewer.
