# Checkpoint formal-citation wording addendum

The frozen local checkpoint remains approved at its explicitly limited
mathematical scope. A P2 naming correction was independently reported by the
formal-interface reviewer after the main candidate report was sealed:

The existing R50 `finite_combined_row_restoration` is a general finite-row
conservation theorem with **no equal-cardinality assumption**. Its conditions
include disjoint loss/exit sets and a nonempty exit set. Calling it a
"general equal-cardinality theorem" in checkpoint section 7 is imprecise.

R50 `two_pool_increment_bound`, by contrast, does require the two pool sets
and the exit set to have equal positive cardinality; it supplies the
coefficient bound, not the full row-conservation statement. The R51 two-pool,
two-exit instance satisfies that equality. Thus neither local conservation
nor the 3/2 coefficient is invalidated; the citation should distinguish the
two actual R50 contracts.

This addendum does not alter the frozen checkpoint snapshot, code, execution
evidence or the original CHECKPOINT_SHA256SUMS manifest.
