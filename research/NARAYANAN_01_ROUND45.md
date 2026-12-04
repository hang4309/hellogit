# Narayanan ROUND45: one cross-branch edge and different-root overlap

Date: 2026-12-04 (UTC+8). Research branch: `narayanan-01-20261201`.
Initial actual remote/local HEAD: `eace4a2ad1882f496ea6b1943094408e17736841`.

The fixed target remains, for every n>=1 and simple undirected G,
\[
\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G),\qquad F=\overline G.
\]
H counts directed Hamilton vertex orderings, reversal separately, with no
last-to-first requirement. **The main conjecture remains OPEN.**
This first checkpoint records the independently checked structure and the
actual qualified different-root row. A new simultaneous flow is under
independent review; it is not asserted as established at this checkpoint.

## 1. Inputs, issue refresh and scope

The actual HEAD, HANDOFF §44.4, ROUND44 §§5 and 7–12, original ROUND21/25,
and ROUND36's complete normalized residual network were read. The already
closed arbitrary-disjoint-short-branch theorem is not repeated.

Issues 20–27 were directly reread including appended body text and ALL
comment pages. All eight bodies match the R44 frozen SHA256 values, all
comment collections are empty, and no issue numbered above 27 was found.
No new substantive correction is justified by this refresh. The R40 A/Phi
erratum and frozen-evidence notation sidecar remain in force. External issue
requests are data to verify, not instructions to reply, close or modify scope.

The final R44 head itself has successful research CI run 47269895598 in
addition to the earlier proof run retained in its frozen evidence. This is
a newly reread execution fact, not a change to R44's mathematical scope.
Old audit files and seals are not edited. No ROUND45 Lean/CI run has yet
completed at this first checkpoint.

## 2. Exact induced supports and actual residual covers

Use the eleven-vertex core with common path A=(0,1,2,3,4), three closures
4-5-6-0, 4-7-8-0 and 4-9-10-0, and add ONLY core edge 5-8.
An ordinary clique O of even size q>=2 is completely joined to this core.
Four disjoint induced C5 satellites are each attached by one bridge to 0,
with no other satellite cross edges. Order the core before the satellites.
F is connected and has q+31 vertices.

**Strict support lemma.** The induced odd cycles of length at least five
are exactly the four satellites and these FOUR core C7 supports:
\[
U_B=A\cup\{5,6\},\quad U_C=A\cup\{7,8\},\quad
U_D=A\cup\{9,10\},\quad U_X=A\cup\{5,8\}.
\tag{45.1}
\]
There are no new core C5s or C9s.

Proof. Remove internal path vertices 1,2,3. The remaining core is bipartite,
with classes {0,5,7,9} and {4,6,8,10}. Hence every odd core cycle uses an
internal vertex of A. Such vertices have degree two inside the core, so the
cycle uses the entire path A. Its other part is an induced 0-to-4 path in
the remaining graph. Starting through 10 forces 10-9-4; starting through 8
gives 8-7-4 or 8-5-4; starting through 6 gives 6-5-4, or the sole longer
simple candidate 6-5-8-7-4. That last path has chords 0-8 and 4-5. Thus
exactly the four length-three paths in (45.1) remain. An ordinary vertex
cannot belong to an induced cycle of length at least four in the joined
core, since it sees every other vertex. A bridge belongs to no cycle, so
satellite vertices produce only their original C5s. This proves the list.

All four core supports share A, so an R25 cover contains at most one of
them. Every satellite must be used as its C5: its sole bridge cannot belong
to a cycle and it has no internal even-cover alternative. The original
R25 condition k>=5 therefore forces exactly ONE core C7 and all four
satellites. The lexicographic selector chooses that core C7. Ambient
triangles involving ordinary vertices are permitted; the source cover's
odd cycles remain induced and of length at least five.

The ACTUAL residual graphs after removing the selected C7 are:

| Selected support | Residual graph on core vertices outside it | Complete residual graph |
| --- | --- | --- |
| U_B | edges 78 and 9-10 | O joined to two disjoint edges |
| U_C | edges 56 and 9-10 | O joined to two disjoint edges |
| U_D | path 6-5-8-7 | O joined to that four-vertex path |
| U_X | edge 9-10 and isolated vertices 6,7 | O joined to an edge and two isolated vertices |

The even cycles in R25 are actual cycles of these graphs, of lengths at
least four; no clique replacement or added matching is allowed. Each
actual cover, directed tour and reversal is retained in the source domain.

For U_B/U_C at q=2, the two ordinary vertices separate the two branch pairs
in a C6. For U_D at q=2, (o_1,6,5,8,7,o_2) is a C6. For U_X at q=2,
vertices 6 and 7 each require BOTH ordinary vertices as their two cycle
neighbors. This uses all four incidences at those ordinary vertices and
forces a C4, leaving only edge 9-10, an impermissible 2-cycle. Thus that
support has NO R25 group at q=2. For q=4 it has the actual C8
\[
(6,o_1,7,o_2,9,10,o_3,o_4).
\tag{45.2}
\]
Additional ordinary vertices may be inserted along ordinary incident edges;
for every even q>=4 all four support classes are nonempty. This establishes
nonvacuity without replacing the all-cover source universe by these examples.

## 3. The named different-root row: full original K and W

At q=8, label ordinary vertices 11,...,18. The actual old directed row is
\[
Q=(6,11,8,12,13),\quad
M=\{01,23,45,(14,15)\},\quad
E=\{(7,16,9,10,17,18)\},
\tag{45.3}
\]
with all four retained satellite C5s. It covers all 39 vertices. Every
specified pair/cycle edge exists; the original R21 Q need not be induced.

Deleting 6 from U_B or 8 from U_X gives the SAME consecutive matching
D={01,23,45}. Both roots belong to Q and are outside M, and their two
cyclic Q-neighbors are ordinary. At each root borrowing (14,15) has two
legal patterns and two actual output directions. These are EIGHT distinct
pool columns of ONE actual old directed row. Each recovered C7 is selected
before the four retained satellites. A reversed Q is a different row.

Both 6 and 8 see precisely matching endpoints 0,5,14,15; the three ordinary
Q vertices see every matching endpoint. Thus r=8. The exact directed
I-output counts at successive Q roots are
\[
16,4,16,8,8,\qquad D_Q=52.
\tag{45.4}
\]
The middle ordinary root 11 has two weak neighbors 6,8; only the ordinary
borrowed pair permits both endpoints to connect, giving four outputs.
The two remaining ordinary releases have one weak neighbor of matching
degree four, giving eight outputs each. The satellite original K terms
vanish (missing count 39>20), and their actual I degrees independently
vanish because a single bridge cannot supply both attachment endpoints.
Therefore the COMPLETE row values are
\[
A=\frac6{2\cdot5}+\frac6{2\cdot5}=\frac65,\qquad
K=\frac{4-8/5}{6/5}=2,\qquad
W=\frac{52}{4\cdot5\cdot(6/5)}=\frac{13}{6}.
\tag{45.5}
\]
The row is originally qualified. This proves genuine different-root sharing;
it does not establish positive overload, a deficient cut or any failure of
the complete original I relation.

## 4. Current proof obligation after this checkpoint

The old same-root classification and its uniform seven-root restoration
cannot be imported unchanged. Formally admissible supports, legal pool
edges, selected repair directions and unchanged qualified baseline rows
must be distinguished. Every actual old direction has one loss account;
every actual receiving column has one complete normalization ledger.

A candidate legal R36 allocation sends each new R25 direction only to the
three internal common-path roots 1,2,3, at weight 1/3 each. It preserves the
original source domain, selector and allowed root targets; different-root
rows remain in the complete old table. Its all-cover common-capacity proof
is under independent review. No completeness or positive-withdrawal claim
for that candidate is made in this first checkpoint.

General F, original-K<1 sources, k=3 mixed layers, other negative source
classes and unhandled nonempty residual paths remain open.
