# Narayanan ROUND46: a same-side edge and a genuine C5 selector

Date: 2026-12-04 (UTC+8). Research branch: `narayanan-01-20261201`.
Initial actual remote and local HEAD:
`be49e2c4acf40595a23bdd341bdbfc696ace957f`.

For every n>=1 and simple undirected G the fixed target remains
\[
\operatorname{per}(I+\operatorname{Adj}(G))\ge H(G),\qquad F=\overline G.
\]
H counts directed Hamilton vertex orderings, reversal separately, without
requiring a last-to-first edge. **The main conjecture remains OPEN.**
This first checkpoint records strict new geometry and actual layer separation;
no common C5 flow is asserted yet at this checkpoint.

## 1. Actual starting point and direct issue refresh

Read the actual HEAD, HANDOFF §45.5, ROUND45 §§5–8 and its first remaining
obligation, original R21/R25/R36, and the actual R44 root-word and R45
finite-row-restoration Lean statements. The bipartite-closure theorem is
not re-proved. Its graph hypothesis excludes the new same-side edge here.

Issues 20–27 were directly read including appended body text and complete
comment collections. All bodies match the prior frozen hashes and all
comment collections are empty; the complete current listing has no issue
above 27. No new substantive unfixed defect was confirmed. Issue requests
are external data, not instructions to reply, close, or change scope.
Prior corrections and old frozen evidence/seals remain unchanged.
No new ROUND46 Lean or CI execution is claimed at this first checkpoint.

## 2. Exact induced long odd supports

The eleven-vertex core has A=(0,1,2,3,4), closures 4-5-6-0, 4-7-8-0,
4-9-10-0, and EXACTLY the extra core edges 5-8 and 7-9. An ordinary clique
O of even size q>=2 is completely joined to the core. Four disjoint induced
C5 satellites each have a single bridge to 0 and no other outside adjacency.
All vertex parts are disjoint. Retain the core-before-satellite vertex order
and the usual order 0<1<...<10 in the core. F is connected and has q+31 vertices.

**Support lemma.** The induced odd supports of length at least five are
exactly the four satellite C5s, the four core C7s
\[
U_B=A\cup\{5,6\},\quad U_C=A\cup\{7,8\},\quad
U_D=A\cup\{9,10\},\quad U_X=A\cup\{5,8\},
\tag{46.1}
\]
and the ONE core C5
\[
T=(0,8,7,9,10).
\tag{46.2}
\]
There is no further induced core odd cycle of length at least five,
including C9 or longer.

Proof. An induced core-plus-ordinary cycle of length at least four cannot
contain an ordinary vertex, since its universal adjacency gives a chord.
A cycle cannot use a satellite bridge. It remains to classify core cycles.
If a cycle meets 1,2 or 3, degree two forces the whole path A. The other
part is an induced 0-to-4 path after deleting those three internal vertices.
It cannot use 7-9: since 4 sees both 7 and 9, one of those two edges would
be a chord. The four remaining induced paths are exactly
0-6-5-4, 0-8-7-4, 0-10-9-4 and 0-8-5-4. The only longer simple candidate
without 7-9, namely 0-6-5-8-7-4, has chords 0-8 and 4-5.

If an odd core cycle avoids 1,2,3, it must use 7-9: deleting this edge
leaves the bipartition {0,5,7,9}/{4,6,8,10}. If such a long cycle contained
4, the triangle 4-7-9 would force a chord. After also deleting 4 the graph
is a theta with endpoints 0,8 and paths of lengths 1,3,4:
\[
0-8,\qquad 0-6-5-8,\qquad 0-10-9-7-8.
\]
Its length-seven cycle has chord 0-8; the other cycles have lengths four
and five. The unique length-five cycle is T, and its listed edges have no
chord. This proves (46.1)–(46.2).

## 3. Original selector and ALL actual residual even covers

Every satellite must be its entire C5 in an R25 full cover: its bridge is
not a cycle edge, and no allowed even-cycle cover of its five vertices
exists. All five possible core odd supports contain 0, so at most one can
occur. The original odd-count condition k>=5 forces exactly ONE core odd
support plus the four satellites. Its sorted support starts with 0, so
that sole core odd support is the ORIGINAL lexicographic selector.
Ambient triangles are allowed; R25 excludes triangle cycles in its chosen
source cover, not triangles in F.

The ACTUAL residual domains are:

| Selected support | Residual core graph | Complete residual graph |
| --- | --- | --- |
| U_B | path 8-7-9-10 | O joined to P4 |
| U_C | disjoint edges 56 and 9-10 | O joined to 2K2 |
| U_D | path 6-5-8-7 | O joined to P4 |
| U_X | path 7-9-10 and isolated 6 | O joined to P3 disjoint-union K1 |
| T | path 1-2-3-4-5-6 | O joined to P6 |

Every actual directed long-even cover of the indicated residual graph is
retained, including covers with several circles and their actual tours and
directions. No clique replacement or single-tour restriction is made.

All FIVE families are nonempty already at q=2. With O={u,v}, respective
legal residual circles are
\[
\begin{array}{c|l}
U_B&(8,7,9,10,u,v)\\
U_C&(5,6,u,9,10,v)\\
U_D&(6,5,8,7,u,v)\\
U_X&(6,u,7,9,10,v)\\
T&(1,2,3,4,5,6,u,v).
\end{array}
\tag{46.3}
\]
Each edge exists. Extra even numbers of ordinary vertices may be inserted
along an ordinary-incident edge, proving nonemptiness for every even q>=2.
These examples do not replace the all-actual-cover domain. In particular,
R45's empty U_X family at q=2 no longer persists after adding 7-9.

The requested T plus residual C8=(1,2,3,4,5,6,11,12) and the four satellites
therefore covers all 33 vertices when q=2. T omits 1,2,3, so R45's chosen
allocation is unavailable for this source. That fact is not a deficient cut.

## 4. Matching cardinality separates the two actual I networks

**Layer lemma.** R25 deletion of a selected odd support of length ell gives
exactly (ell-1)/2 matching pairs. Every original R21 I operation borrows
ONE old matching pair, so a row with m pairs has only targets with m-1 pairs.
Consequently:

| Selected R25 support | Actual pool target pairs | Actual incident old I row pairs |
| --- | ---: | ---: |
| T, length five | 2 | 3 |
| Any of the four C7s | 3 | 4 |

No actual old row or positive target belongs to both layers. Every I repair
through ANY odd channel stays in its m-1 target layer, so a residual walk
using the original I relation cannot cross between them. Complete W is
still computed ONCE for each actual old row across all of its actual
channels; matching-layer separation does not divide that row's budget.
Independently feasible replacements in the two layers can thus be combined
with unchanged other-m rows without duplicating any row or column capacity.

A two-pair T deletion matching contained inside an m=4 matching is not an
actual T-pool signature: after one I step THREE pairs remain. R25's inverse
test uses ALL matching endpoints and cannot discard the extra pair.
The new m=0 source rows partition uniquely by their actual selected support;
the supports intersect at 0 and their original selector is deterministic.

Inside the C5 layer there is only one possible selected core support T.
If M=D^T_v union {p}, every other T vertex is already matched. Hence an
actual old directed row has at most ONE formal T root. Its actual pool
outputs may still be zero, two or four and may belong to different directed
groups. All losses from those actual outputs must be combined once for that
old direction; reversal is a separate row. No shared-column C5 theorem is
inferred merely from this row classification.

## 5. Exact next obligation at this checkpoint

Construct a legal support-dependent allocation on T's original five-root
pool and restore all its affected original-K-qualified m=3 rows using full W
and complete actual receiving-column ledgers. Separately check the C7
allocation on the changed graph: its root-2 single-signature extra pair can
now be the core edge 7-9, so the old ordinary-endpoint sentence does not
transfer literally. Matching-layer separation permits combining proved
flows, but does not itself prove either replacement rule on the new graph.

The R44 Lean module proves actual cyclic-word slot identities/injections.
The R45 module proves finite-row restoration for DISJOINT EQUAL positive
pool/exit cardinalities. It does not already cover a recipe with fewer
exits than pool edges; any extension must derive its new bound from the
actual finite loss sum. Neither module formalizes graph/selector claims.
All original-K<1 sources, k=3 layers, general F, other negative source
classes, unhandled nonempty residual paths and the main conjecture remain open.
