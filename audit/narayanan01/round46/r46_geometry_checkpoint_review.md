# ROUND46 independent first-checkpoint review

Reviewer: `/root/audit_issues`. Read-only repository; no proof drafting or
repository edits. Date: 2026-12-04 (UTC+8).

Input: `r46_geometry_draft.md`, SHA256
`44451eeefb06f0b2036f5b881aead5ff109b6b938a942f783d4f0b99e626a206`.
Base actual remote/local HEAD:
`be49e2c4acf40595a23bdd341bdbfc696ace957f`.

## Verdict and exact approved scope

**PASS for draft §§1–3.** The complete induced-support classification,
original-selector/residual-cover description and exact matching-layer
separation are strict results suitable for the first R46 checkpoint.
This approval is not a C5 common-flow theorem and does not certify the
later C7 repair candidate merely by including it in the same draft.

The graph has exactly the R45 core and extra edge 7–9, its completely joined
ordinary clique of even size q>=2, and the same four singly bridged C5s.
Retain the R45 fixed core-before-satellite vertex order; the draft uses this
when selecting the core support via its first vertex 0. State that inherited
ordering explicitly in the checkpoint rather than changing the R25 selector.

## Independent mathematical checks

1. If an induced core cycle uses an internal spine vertex, degree two forces
   the full spine A. Its complementary induced 0-to-4 path cannot use 7–9:
   because 4 sees both endpoints, at least one of 4–7 or4–9 is a chord.
   The four old induced endpoint paths remain exactly the four C7 supports.
   The new edge does not add a chord to any of those four supports.
2. An odd cycle avoiding the spine interiors must use 7–9, since removing
   that edge leaves the stated bipartite graph. Such a long induced cycle
   cannot also contain 4. In the remaining graph, the three 0-to-8 paths
   have lengths 1,3,4. Pairing the last two creates a chorded C7; pairing
   the direct path with the length-4 path creates exactly T. The other
   pair creates an even C4. This proves the complete long-odd list, without
   an enumeration hypothesis. Ordinary vertices and satellite bridges
   exclude other induced long-odd supports for the reasons stated.
3. Every R25 satellite is forced as its C5. The five possible core supports
   all contain 0, so a full source uses exactly one, plus all four satellites.
   The original selector chooses that actual core support under the fixed
   order. Its residual core graphs are respectively P4,2K2,P4,P3+K1,P6,
   exactly as listed. I checked every edge of all five displayed q=2 cycles;
   they cover their residual vertices once and have permitted even lengths.
   In particular UX now has a C6 at q=2. Ordinary insertion extends the
   nonempty examples without restricting the theorem's all-actual-cover
   scope. The requested T plus residual C8 and four satellites is a true
   33-vertex original R25 source, not a formal group without a cover.
4. R25 deletion of length ell gives exactly (ell-1)/2 target matching pairs.
   Every actual R21 I operation, through any odd channel, consumes exactly
   one of its m pairs. Thus C5 pools have old m=3 and target m=2; C7 pools
   have old m=4 and target m=3. Matching cardinalities are intrinsic to the
   full actual objects. Long-circle adjacency cannot be reinterpreted as
   an extra 2-cycle, and an extra old pair cannot be silently discarded.
5. The invariant applies to every old I edge, not only pool collisions.
   Hence I repairs and reverse/forward I residual walks stay in the same
   matching layer. Complete W still belongs to one whole old row; the
   separation spends no row reserve twice. Actual R25 rows also partition
   uniquely by their selected support. Feasible complete replacement tables
   in the two layers can be combined with all untouched other-m old rows.
   This is an invariant/composition statement, not an assertion that either
   replacement table has already been constructed.

## Evidence boundary

The original R21/R25/R36 definitions were reread from the actual branch.
This is an independent analytic review of the named draft, not a review
based on another reviewer's verdict. No graph-order sweep, fixed-core
enumerator, Lean compilation or new CI run was performed for this result.
The arbitrary-n permanent inequality remains open.

## First-checkpoint manuscript binding and final PASS

The actual integrated checkpoint `research/NARAYANAN_01_ROUND46.md` was
then hash-checked and read at
`ea811d591e70281f5c6d98ff8004b84e78c425ea5031d93303ad8723764c7082`.
It faithfully includes the reviewed geometry/layer lemmas and explicitly
retains the core-before-satellite order. The added unique-T-root observation
also follows directly because all other T vertices are already matched;
it does not assert a common C5 flow.

One unqualified sentence, “no further induced core odd cycle,” was flagged:
the graph has the triangle 4-7-9, whereas the proved classification concerns
length at least five. The author explicitly restricted that sentence to
length at least five. I read the corrected passage and verified that reversing
exactly this wording change recovers the preceding whole-file hash.

**Final first-checkpoint manuscript PASS**, SHA256
`0121d1f2f59176589f91cd7a0098ad3a816f35b52956aab8bfd44c826486b7eb`.
The R25 source universe, mathematical conclusions and numerical values are
unchanged by this scope clarification. This addendum does not broaden the
approval to a subsequently proposed C5 common-flow proof.
