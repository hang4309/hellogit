# R53 drafter partial result: all-core triangles fail the original gate

This is a ROOT-DRAFTER note for independent review. It does not grade
itself as an independently verified theorem. The graph is EXACT R50+x,
with x=11, all ordinary vertices joined to the twelve-core, and the
original four singly bridged C5 satellites. The main conjecture is OPEN.

## 1. Complete positional classification of short pool inverses

Fix an original R25 pool from a core induced support U, |U|=2m-1,
3<=m<=6, root v, and deletion matching D of size m-1. Its actual even
cover is a C4 and an even circle of length e. Let k be the number of
core vertices of the C4. Invert one ACTUAL adjacent block p, containing
h core vertices. The remaining two C4 vertices contain j=k-h core
vertices; the inverse Q is the triangle formed by those two vertices
and v. A formal inverse is legal exactly when v sees both remaining
vertices. Its complete old matching is M=D union {p}, with

    |Q intersect core|=1+j, |V(M) intersect core|=2m-2+h.

The entire positional list is:

| k | j in Q minus v | h in borrowed block | Status |
| --- | --- | --- | --- |
| 0 | 0 | 0 | Original R52 ordinary-C4 domain |
| 1 | 0 | 1 | New one-core type A |
| 1 | 1 | 0 | New one-core type B, subject to its original K gate |
| 2 | 0 | 2 | One-core Q, all-core matching; whole source-union repair still open |
| 2 | 1 | 1 | Two-core Q, mixed borrowed block; whole source-union repair still open |
| 2 | 2 | 0 | All-core Q: excluded below by ORIGINAL K |
| 3 | 1 | 2 | Two-core Q, all-core matching; whole source-union repair still open |
| 3 | 2 | 1 | All-core Q: excluded below by ORIGINAL K |
| 4 | 2 | 2 | All-core Q: excluded below by ORIGINAL K |

This table describes positional possibilities, not existence or
qualification of each listed cell. Opposite core positions of a C4,
missing closing edges of Q, and actual adjacent borrowed blocks must
still be respected. No fictitious short or long circle is substituted.

For every actual triangle Q and matching M define r as its number of
missing F cross pairs and J as its number of double-missing attachment
patterns, before the two output directions. Then

    A=2/3+e/[2(e-1)]>1,
    D_I=4(3m-r)+2J,
    ORIGINAL K=max(0,m-r/3)/A,
    COMPLETE W=D_I/(12A).

All satellite degrees and all their positive-part K terms are zero
on this same graph. These are complete K and W, not copied channels.
For each actual root z of Q and each pair {a,b} in M, the two literal
patterns use the two OTHER Q vertices. A pattern contributes two
directed outputs exactly when both required F cross edges exist.
This exhausts all legal I outputs; all pool losses must subsequently
be combined once per actual directed source.

## 2. Exact core-triangle lemma

The seven triangles of the fixed core are

    068, 06(10), 0(10)x, 457, 479, 568, 578.

This list follows directly from the specified adjacency lists. An
explicit twelve-vertex adjacency/triangle table is produced by
check_fixed_core_triangles.py; it never varies graph order or e.
Every core triangle Q has at most seven F incidences from Q to the
rest of the core. The two lower-degree triangles, 0(10)x and 479,
have respectively six and five such incidences. For the other five,
the seven incidences meet FIVE distinct external vertices:

| Q | External vertex union |
| --- | --- |
| 068 | {1,5,7,10,x} |
| 06(10) | {1,5,8,9,x} |
| 457 | {3,6,8,9,x} |
| 568 | {0,4,7,10,x} |
| 578 | {0,4,6,9,x} |

Thus ANY four core vertices disjoint from Q meet at most six of
these incidences: when there are seven, at least one of their five
distinct endpoints is omitted. This is a direct finite-core incidence
argument, independent of any long-circle order or length.

## 3. Unbounded original-K exclusion

Suppose a legal short pool inverse has all three Q vertices in the
core. Write b=2m-2+h for the number of core matching endpoints.
Every ordinary matching endpoint is F-adjacent to Q, so

    r=3b-e_F(Q, core matching endpoints).

If m=3 and b=4, the four-vertex incidence lemma gives r>=6. Hence
K<=1/A<1. If m=3 and b>=5, the total-incidence bound gives r>=8,
and K<=1/(3A)<1. If m>=4, b>=2m-2 and

    r>=3(2m-2)-7=6m-13,
    m-r/3<=13/3-m<=1/3,
    K<=1/(3A)<1.

Thus EVERY all-core triangle pool inverse is rejected by the
ORIGINAL gate, for every actual even e. In particular a wholly-core
actual C4 has no originally qualified SHORT pool inverse. This says
nothing about its long-channel occupation and does not close its
whole profile. Legal all-core short receiver inverses outside pools
are not discarded on this pool-specific reasoning.

## 4. Remaining mixed positions and limits

All originally qualified short pool inverses therefore have at least
one ordinary Q vertex. The one-core-C4 domain has only the two types
treated in the separate full draft. The genuine next cases have
(k,j,h)=(2,0,2),(2,1,1),(3,1,2), if legal and originally qualified.
Their distinct supports can share an actual old row or receiving
column; the positional table does not supply private capacities.

For j=0, writing xi for the number of borrowed core endpoints adjacent
to v gives exact values

    r=2m-4+h-xi, J=0,
    D_I=4(m+4-h+xi),
    K=W=(m+4-h+xi)/(3A).

For j=1, the general two-core/one-ordinary formula in the one-core
draft section 2 remains valid, but its matching degrees and cross
pattern count must be computed on the ACTUAL mixed or core borrowed
pair. The one-core type-B receiver baseline and its four-exit policy
cannot be imported without this new calculation.

Exploration note: when Q has one core vertex and the entire matching
is core, several borrowed pairs can reconstruct different induced
supports at the same root. An endpoint repair chosen separately for
each support would split one source's loss into different policies
and can silently duplicate receiving reserves. No such choice is
asserted as a completed proof here. The original R36 residual network
is reserved for an actual COMPLETE direct-column failure; none has
been proved by this note.
