# Addendum: actual integrated artifact comparison

Date: 2026-12-02 (UTC)

This is an independent preservation and mathematical review of the integrated manuscript, following DENSE_JOINED_INDEPENDENT_REVIEW.md. The original joined-chain report and its manifest remain unchanged.

## Frozen integrated inputs

- Manuscript: /workspace/scratch/narayanan-round10-20261202/integration/NARAYANAN_01_NEAR_COMPLETE.md
- Final v2 SHA-256, verified before reading: 3e2d0241142cf7267326d4607d8d57b1c4b697e9277d1a856fb3d61fdd079d32
- Mapping: /workspace/scratch/narayanan-round10-20261202/integration/integration_map.json
- Final mapping SHA-256: 47e976a775c1fa372d4d355712ae6e49cfae54f4679429382116013e5430de99
- Initially reviewed v1, now preserved in integration/frozen-v1/NARAYANAN_01_NEAR_COMPLETE.md: c99bc25cea3f3644dc7492ab997e77402509feb525a7210a3e944143f79a01cc
- Preserved v1 mapping SHA-256: 08bcedd87c35e9070349e12d6e57b4a8506b07876224a14ac91d36f9dee20699

## Verdict

**Accept the final v2 integrated artifact for the stated near-complete range.** There is no P0 or P1 mathematical blocker and no unresolved P2 finding. One P2 scope-wording issue was found in v1 and resolved by the author in v2, as recorded below.

The integrated artifact establishes

\[
n\ge24d+4,\quad d=\Delta(\overline G)\ge1
\quad\Longrightarrow\quad
C(G)-H(G)\ge\frac{1265}{39936}e^{-4d}|E(\overline G)|(n-2)!>0,
\]

with the exact ordered-list and empty-list conventions in the reviewed input. The arbitrary-graph theorem remains unsettled by this artifact.

## Preservation check

I did not accept the mapping file as proof of its own accuracy. I read the integrated manuscript and compared its actual text with the two frozen inputs.

An independent mechanical comparison found:

1. Every numbered formula tag, from (L) through (35), is retained in its original order.
2. Sections 1 through 9 are exactly equal to the original combinatorial text after applying the eight declared replacements and removing the added Section 1.1 from the comparison. In particular, there are no hidden edits to the signed identity, insertion proof, cycle bounds, tail estimate, or final constants.
3. The changed conditional wording is justified by the complete new Lemma L proof; it is not simply removed without a replacement argument.
4. The original independent-review manifest still has SHA-256 0048d6082f065d581ddf0f28ec5241d256e88d1eb33b5a90926b88b4ff8294de.

The actual v1 comparison output is integrated_comparison_output.json. The final v2 differs from v1 only in the last scope paragraph. After verifying both hashes, I independently generated the actual text diff and confirmed that every preceding byte is retained. That limited check is recorded in final_scope_diff_review.json and reviewer_scope_v1_to_v2.diff. No mathematical diagnostic needed to be rerun for this wording-only revision.

## New Section 1.1

I read this section in full and checked it analytically against the probability manuscript. It is a compressed presentation of the same valid proof:

- The position-to-vertex map is a uniform bijection.
- Each forbidden oriented adjacent pair is a canonical event with probability 1/[N(N-1)].
- There are 2|E(F_0)|(N-1) events.
- The true conflict relation includes both domain inconsistency and image inconsistency.
- The degree bound 3Nd+4d(N-1)<=7Nd is conservative and valid.
- With x=3/[N(N-1)], the bounds N>=24d+2 and d>=1 give 0<x<1/4 and Dx/(1-x)<7/8.
- The inequality p<x(1-x)^D<=x(1-x)^(D_true) has the correct direction.
- The cited product local lemma yields (1-x)^M>=exp(-4d).
- The empty event family is explicitly included.

The section names the correct exact external results, Lu-Szekely Theorem 1 and Lemma 3, and identifies their PDF pages. It does not use ordinary independence in place of negative dependency. The core external theorem had already been checked visually against source pages 2 and 4 in the original review.

I additionally read the source's page 9 for the new attribution sentence. It does introduce events indexed by an edge of the first graph, an edge of the second graph, and a specified bijection between those edges. Taking the first graph to be the position path gives the event family used here. The integrated proof obtains its conflict bound independently from the two-sided definition in Theorem 1; it does not rely on the abbreviated conflict classification in the source's packing proof.

## P2 wording observation, resolved in final v2

Location: the final paragraph of integrated v1 Section 10.

The statement that “other odd lengths, arbitrary odd layers and nonempty residual paths remain outside this theorem” is ambiguous. Read literally as a limitation of the near-complete theorem, it is misleading: the proof covers all cycle lengths and both nonempty and empty residual lists for graphs satisfying n>=24d+4. The intended remaining-open scope appears to be the unrestricted/global recovery problems from the wider project.

This was an advisory scope-wording issue, not a flaw in the theorem or proof. The surrounding introduction and theorem statement correctly retain the n>=24d+4 restriction and do not claim the arbitrary-graph result. The reviewer reported the ambiguity without editing or supplying replacement manuscript prose.

The author's v2 replacement explicitly says that the theorem covers all cycle lengths, all numbers of odd cycles, and all residual-path sizes under its near-complete hypothesis. It assigns the remaining gap to the unrestricted mixed residual-capacity and global recovery problems outside that range. This resolves the P2 observation without changing any mathematical argument or parameter. The retained statement concerning the wider project's auxiliary benchmark is a scope exclusion, not an attempted new result in this review.

No other integration defect was found. The new source/search-history statements are not an originality certification, and this comparison does not rerun prior rounds or independently reproduce the search logs.

## Action boundary

No source draft, integrated manuscript, mapping record, repository file, or remote was changed by this reviewer. No Lean, Lake, CI, or additional graph-order enumeration was run. The only new files are this addendum, the actual comparison and final-diff outputs, and local source inspection evidence in the dedicated review directory.

The later publication artifact should preserve final v2 hash 3e2d0241142cf7267326d4607d8d57b1c4b697e9277d1a856fb3d61fdd079d32 or receive a further preservation check if changed. The original joined-chain acceptance continues to apply unchanged to its original two input hashes.
