# ROUND43 precision erratum for the frozen signature author note

Date: 2026-12-04 (UTC+8).

Applies to SIGNATURES.md, SHA-256
cb7436d7c5501c6d9b5f5db5700b656143e25cb6b25e0fc2ee2a9f02457762b3,
section 8. The original author bytes are retained for the review trail.

The phrase about four potential marked directions from the two recipes
must not be read as four directions selected by the final A/B/C flow.
At the stated target rooted at c1=7, with matching D_b(0), the actual
block (0,8) does restore the different qualified U_c-signature source.
Both of its old directions have a legal forward I edge to this target.
They belong in the COMPLETE current baseline.

However, this pair is type 1 for root 7, since 7 is adjacent to 8.
The final single-signature recipe A chooses the unique type-0 pair
(1,2), not (0,8). Consequently these two extra legal incoming edges
are NOT selected for an increment at the chain target by that recipe.
Legal, originally qualified, currently occupied and selected for an
increase are four different tests.

The final main manuscript section 7 describes this as a real qualified
shared-column control and makes no claim that both pairs of directions
are increased there. COMMON_FLOW's conservative common-column bounds
of four or six selected directions are unaffected. The two unbounded
positive-withdrawal examples in main sections 8 and 9 have their own
actual selected-edge and full-current-baseline checks.

The fresh structural review independently identified this precision
issue and checked legal=True, selected=False on its fixed actual graph.
The correction changes neither the all-group theorem nor its proof.
