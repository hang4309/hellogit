# ROUND41 author result: one foreign nonport per actual cycle

Status: analytic author proof, pending independent review. This is a
subdomain of the SAME ROUND40 global-port graph, not a new graph or a
claim about all mixed covers. The main permanent inequality remains open.
No Lean/Lake/CI execution is claimed. All directions are actual directed
cycles with rotation identified and reversal distinct.

## 1. Domain, including the already covered pure groups

Use the ROUND40 graph for every even q >= 36: U=C7, B_i=K_q for
0<=i<7, a mark y_i in B_i adjacent to only u_i in U, seven ordinary
ports P_i in B_i, and four singly bridged C5 satellites. Every ordinary
block vertex is U-complete. The 49 ports are complete to all core block
vertices. Put N_i=B_i minus P_i, so |N_i|=q-7 and y_i belongs to N_i.

Select ALL actual core even covers consisting of seven actual C_q tours
on a vertex partition S_0,...,S_6 with these properties:

1. S_i contains y_i and no other mark;
2. S_i contains exactly seven of the global ports;
3. its remaining q-7 vertices are either all of N_i, or q-8 vertices
   of N_i together with ONE ordinary nonport from a different N_j.

Every Hamilton tour in the actual induced support is admitted. The
definition restricts supports, not the cycle words beyond actual legality.
All four satellite orientations are free. Call this domain D_1. Original
pure Hamilton covers belong to D_1. So do all port redistributions, but
the substantive extension here is a nonport transfer: choose ordinary
nonports a_i in N_i and use

    S_i = (B_i minus {a_i}) union {a_(i+1)}, indices modulo seven.

Every S_i is then genuinely mixed and contains a foreign nonport which
is not F-adjacent to the local nonport bulk. Every legal tour must place
that foreign nonport between two actual ports. This is not a relabeling
of port twins. There is no original-block-pure retained cycle.

The majority label i is unambiguous: at least q-8 >= 28 nonports in S_i
come from N_i, at most one comes from another N_j, and its unique mark
is y_i. The seven labels are distinct. The graph and selector are the
unchanged ROUND40 ones; its only eligible induced odd supports are U
and the four satellites. Every selected new group therefore has exactly
the seven U-root columns, and its two directions are separate rows.

## 2. Whole-group direct residual is strictly below two, uniformly

At a pool column t_v, an old inverse consumes one actual C_q, deletes
an actual adjacent block p, and adds v. Its consumed old cycle has
L=q-1, matching D_v+p with m=4, six retained C_q tours, and four C5s.
Each satellite has zero original K term and zero actual I degree.
Thus, writing r for missing F cross-edges to the eight matching vertices,

    Phi = 7q/[2(q-1)],  w=1/(14q),
    K = (4-r/(q-1))_+ / Phi.

There are 14q formal directed slots. Root v is nonadjacent to precisely
six of the seven marks, and adjacent to every other vertex of these
cycles. On an actual cycle, one zero of this root word invalidates at
most two adjacent borrow blocks, each with two old directions. Hence
there are at most 24 structurally unusable directed slots.

Discard also every borrow block incident to a foreign nonport. Each
cycle has at most one such vertex, incident to two actual cycle edges;
there are at most 7*2*2=28 discarded directions. For every remaining
structurally usable slot, all borrowed nonports belong to that cycle's
majority block. The consumed old cycle has:

- four missing edges from v to the six D_v vertices;
- at most six missing edges from a retained mark to D_v;
- at most two missing edges from a retained foreign nonport to p;
- if the mark is borrowed instead, at most one missing v-to-p edge,
  but then there is no retained-mark contribution.

Consequently r<=12, so

    K >= (8q-32)/(7q) >= 1.

There are at least 14q-52 ACTUAL qualified directions at EVERY t_v.
The consumed old cycle has at most 16(q-1) outputs (four matching
pairs, two patterns, two directions, q-1 roots); the satellites have
none. Complete row normalization therefore gives each such incoming
edge f=w/W >= 1/[16(q-1)]. Thus

    H_v >= (14q-52)/[16(q-1)] > 5/7,             (M1)

because 7(14q-52)-80(q-1)=18q-284>0 for q>=36. Hence

    sum_(v in U) (1-H_v) < 2.                  (M2)

This rules out ANY direct allocation of group demand two. It holds for
every admitted tour and every satellite direction, not one representative.

## 3. Four actual exits and a shared two-direction bound

Start from the COMPLETE normalized original-K-qualified R21 table.
Jointly insert every D_1 group once; previous pure groups are not new
duplicate demands. For a pool t put h=2/7,

    delta_t=(H_t+h-1)_+, lambda_t=delta_t/H_t <= h,

and withdraw lambda_t f_st from its old incoming edges. These withdrawals
are not performed until the independent output certificate below is proved.

An actual affected old row has just one U vertex v in the consumed old
cycle, matching D_v+p, and the other six selected-support tours. Any
selected pool operation must release v and borrow p: at most two actual
patterns times two directions = four pool outputs. Sum all withdrawals
for the actual row ONCE. Its total loss ell_s satisfies

    ell_s <= 4 h w/W_s.                        (M3)

Among the seven ports of its restored support, at least five remain in
the old cycle after deleting p. At most four can be adjacent in that
actual old cycle to v or to its one possible mark. Therefore a remaining
port z has two ordinary block neighbors. Foreign ordinary nonports are
allowed as those neighbors: they are U-complete. Choose the least such z,
borrow the least pair a in D_v, and use both patterns and both new
directions. These are FOUR distinct actual I edges. Each output root z
sees all six remaining matching vertices, so these outputs are outside
EVERY R25 pool, by the unchanged selector/induced-support classification.
Send ell_s/4 to each exit. Each increment is at most h w/W_s <= h w.

Fix one actual output t of this combined rule. Exactly one even cycle R*
contains U vertices, three of them. Its inserted pair a is the UNIQUE
adjacent U-U block: its outside neighbors were ordinary, so it is
separated from the old U vertex v. Every increased old source at this
same t must have six U vertices in its matching, whereas t has four.
It must therefore invert a two-U block in an actual even cycle. Only a
is possible. The residual path and root z reconstruct precisely the two
old directions. Thus AT MOST TWO actual incoming edges can increase,
across ALL groups of D_1 and all original pure groups. No group label or
origin label is counted as another inverse. In particular

    total increment at t <= 2 h w.             (M4)

This proves the multiplicity anew from actual U incidence; it does not
assume the ROUND40 two-direction result for arbitrary mixed covers.

## 4. A donor which may itself be genuinely mixed

The six retained C_q tours in t retain their identifiable majority labels,
one mark, seven ports, and at most one foreign nonport. Choose an actual
retained tour J as follows. If p has a nonport endpoint from N_k, choose
the least retained J whose majority label differs from k; at least five
choices exist. If both p vertices are ports, choose the least retained J.
Actual p cannot contain nonports of different blocks, since they are
nonadjacent in F. Thus k, when needed, is unique.

For an actual adjacent borrow block b of J, the reconstructed old cycle
is z+(J minus b), and its matching is p, the four remaining U vertices,
and b. All satellite K terms and degrees are still zero. Original
qualification requires

    r_J <= (q-1)(4-Phi) = q/2-4.               (M5)

The root z is a global port, so EVERY adjacent b and both old directions
are structurally usable; no missing-block assumption is used.

### Case A: p has a nonport endpoint

At least q-10 majority nonports remain in J minus b: the original J
has at least q-8 and b removes at most two. All miss that endpoint of p.
Therefore r_J >= q-10 > q/2-4. Every donor inverse is ineligible under
the ORIGINAL gate, so its slot deficit is w.

### Case B: p has two port endpoints, b contains the foreign nonport

Such b consists of the foreign nonport and a port, by actual tour
legality. The at least q-8 local majority nonports remain and all miss
the foreign borrowed vertex. Thus r_J >= q-8 > q/2-4, and again the
donor slot is ineligible with deficit w.

### Case C: p has two port endpoints, b avoids the foreign nonport

Both b vertices are local nonports or global ports. Among J minus b,
only a retained mark can miss the four matching U vertices (at most
four edges), and only the possible retained foreign nonport can miss
b (at most two edges). All p edges and all z edges are present. Hence

    r_J <= 6,
    W >= K >= (8q-20)/(7q) >= 52/49,           (M6)

where the last inequality holds for q>=35. Every such slot is ACTUALLY
qualified and occupied, and its genuine normalized deficit is at least

    w-f >= 3w/52.                             (M7)

This corrects the tempting but false extension r_J<=4 from a pure
clique donor: a genuinely mixed retained J can lose two edges to b.

Choose ANY deterministic five distinct adjacent blocks of J. Assign
one old direction from each block to the first marked R* ancestor,
and its other direction to the second. All ten slots are distinct,
and every one supplies at least 3w/52 (or the larger full deficit w).
For each marked direction,

    5*(3w/52) = (2/7 + 1/364)w > h w.         (M8)

All donor contributions belong to the SAME actual output column.
Donor sources themselves are not changed. Every unchanged qualified
competitor in every R remains in the complete baseline L_R. The exact
ROUND40 slot ledger therefore gives total final load <=1.

## 5. Simultaneous conclusion and strict new endpoint

The whole-row loss (M3) is restored on the four actual exits, each
pool receives h=2/7 split as 1/7 for each actual new direction, and
the donor certificate (M8) protects all repair columns jointly.
All other original-qualified rows remain unchanged. There is one table
for ALL qualified R21 rows and ALL D_1 R25 groups, including the entire
R40 pure family. It is not a juxtaposition of two separately feasible
flows; (M4) counts the combined claimants at each actual target.

For the cyclic one-nonport transfer displayed in §1, every retained
J at every repair has a genuinely mixed support, so there is no pure
original-block donor cycle. Every group has direct residual <2 by
(M1)-(M2). The no-same-root-exit pattern remains real: let v=u_i,
put y_i next to v in the old cycle, and borrow two ports p. Then the
retained foreign ordinary vertex is U-complete and p-complete, hence
the full old count is the original

    r_C=10, D_C=16q-56,
    K=W=(8q-28)/(7q).                         (M9)

All three U-pair same-root patterns are blocked by y_i. The only
same-root outputs are the four original pool outputs. For q>=36 this
row has K=W>1; no K=W=1 claim is made for this restricted q-range.

## 6. What this does not prove

This author theorem does NOT cover arbitrary mixed/split R25 groups
of the global graph: it fixes seven equal-length cycles, seven ports
per support, one mark and at most one foreign nonport per support.
In general a consumed cycle can be short or have fewer ports, and a
retained donor may have many foreign nonports. Then root existence,
donor K dichotomy and the ten-slot payment need new arguments. The
actual-column identities (40.26) and full legal-I Hall remain open.
No actual deficient u=1 cut is supplied. This auxiliary union does
not exhaust all negative sources or prove the permanent inequality.

## 7. Evidence status

The arguments above are symbolic for every even q>=36 and all tours
in the declared domain. The named q=36 diagnostic now enumerates actual
inverse directions of specified pool and repair columns, evaluates
original K and COMPLETE W, and records full baseline and row withdrawals.
It is a finite author transcription check, not the proof and not independent
review; its operation helpers are adapted from the ROUND40 author script.

During this derivation the separate GLOBAL_STRUCTURE/INTERFACE67 work
obtained a stronger full-global-graph repair using nonport roots whenever
available, and the unique type-0 U pair for ports-only consumed circles.
MIXED_diagnostic.py tests THAT combined root rule, not the alternative
port-root donor assignment in §§3–4 above. The D_1 direct-failure endpoint
and no-pure-donor property apply to either valid repair. The broader result
supersedes D_1 as the main coverage conclusion; this author note preserves
the independently useful occupied-donor derivation and its exact limits.

The diagnostic also supplies a qualified ports-only consumed C11 on the
same graph, with K=W=1652/1647, and checks its full competing-column load.
See MIXED_DIAGNOSTIC_REVIEW.md, MIXED_results.json and MIXED_execution.json
for actual identities, exact fractions and recorded execution.
