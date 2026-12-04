# R49 fresh-context independent verification

The verifier was written from input.json and only the frozen original R21/R25/R36 definitions plus the R27 selector/literal-operation excerpt. The script hash was frozen before execution. No prior-round implementation, other-agent draft, expected numerical answer, or parameter scan was used.

## Exact observed results

- A: 8 induced local long odd supports; 308 directed residual even covers; 616 directed source templates, each expanded through the explicit 16 satellite contexts, giving 9856 actual directed sources.
- B: 620 formal inverse slots; 604 distinct actual inverse sources; 604 pass original K; 4 are altered by the active C5 rule.
- B exact baseline H = 648479588829019/771872286215940.
- B S0 = 4/155, SK = 0, SW = 3207675790021799/23928040872694140; H+S0+SK+SW = 1.
- B whole-column replacement increment = 1/164; final load = 163296531789901/192968071553985; remaining capacity = 29671539764084/192968071553985.
- Active type overlaps found: 0.

## Reconstruction of every object and operation

All cycles are stored in cycles.jsonl as actual vertex sequences, canonical only under rotation; reversal is a different cycle. Numeric IDs are storage references and do not label the mathematical cycle family. Source and target contexts contain unordered cycle families through sorted reference sets and the complete matching. These contexts are written once.

A/residual_covers.jsonl lists every actual directed residual cover, with no labels on its cycle family. A/directed_sources.jsonl lists each actual core direction and residual cover; expand it once for every explicit satellite_context_id in A/satellite_direction_contexts.jsonl. The resulting unordered union gives every actual directed source. A/root_outputs.jsonl gives all original R25 root outputs, their exact consecutive matching, original weight, and public selected-root weight. Full source/target covers and the lexicographic support selector were checked for all sixteen satellite contexts.

B/inverse_slots.jsonl has one record for every actual target even cycle, each adjacent block, and each of two old directions. Attachment tests, full-source validation, per-channel complement-edge counts, positive-part K, complete W, full D, selected/unchanged status, loss and exit counts are explicit. For nonactual formal reconstructions K/W/D are undefined; formal_K and the complete per-channel cross-edge counts are nevertheless supplied, and the source context records the actual failing edges.

B/operation_patterns.jsonl records every channel/root/matching-pair/attachment pattern for every actual inverse source, including illegal patterns. B/actual_operations.jsonl records both actual output directions of every legal pattern, the canonical target context, exact beta, and original-R25 pool-test reference. Recompute W for a source by summing beta over its operation records, or by multiplying each channel's actual_D by its beta in B/source_rows.jsonl. Normalize exactly once by this W. The loss is the sum beta/W over all active C5 operations of the one actual old direction. Each fixed exit is explicitly listed in the source-row record. Its increment is this one whole-row loss divided by the complete number of legal exits at the type root, same old odd channel, and fixed B. All unchanged qualified old directions are included in H.

B/pool_tests.jsonl contains the induced path, alternating matching, root endpoints, retained-odd restrictions, full-cover reconstruction reason, fixed original selector, and public root-selection tests. B/slack_slots.jsonl is a complete per-direction S0/SK/SW/H ledger; B/cycle_slack_ledger.json aggregates by actual even circle. Every slot sums to its original formal cap, and the complete column sum was checked to equal one with Fraction arithmetic.

## Limits

These are exactly controls A and B. A is finite full-cover enumeration; B is an exact one-column diagnostic. Neither replaces an all-q proof, proves a global Hall assertion, or settles per(I+Adj(G)) >= H(G) for arbitrary n. Only symmetric 0/1 simple undirected graphs are considered. No repository write, GitHub write, main/CRIM/PR5 operation, merge/reset/force action, or issue comment is part of this run.
