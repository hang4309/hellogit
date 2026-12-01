# Original D3: A-D2 exclusion via F=2

Read [the aggregate audit](../CRIM4_Q_ORIGINAL_D3_A_D2_REVIEW.md) and its
independent reports. The new theorem is F_d=(1,0,0,0,1,1,d,1)=2 for every
positive odd d. The actual U -> F drop excludes two at A-local D2 for odd
d>=3. Exact A and original-parent D3 remain open.

`reviewer/` and `verifier/` preserve separate programs, all actual runs,
reports and frozen manifests. `author/` is author-only provenance.
`provenance/` records the reviewed navigation and aggregate body, the actual
prior A-reduction publication confirmation and the sanitized external check.
`publication_replay/` is one final-path replay of the unchanged fresh program;
it is not an additional independent review. The gate and root-relative
SHA256SUMS describe the prepared package, not its own future publication.

## Portable replay

From a checkout containing fixed commit 6154612f14970fc488489487e0212fc006cff3ec:

```bash
python -B audit/q_original_d3_a_d2/verifier/verify_f.py \
  --repo . --proof-dir research --output /tmp/f-new-evidence.json
```

Use a fresh output filename. Python standard-library affine/DFA checks and
fixed-pin git reads are sufficient. Actual paths and timestamps are recorded;
compare mathematical observations and input hashes, not a path-dependent
whole-file hash. The publication replay records every differing metadata
field. No SG evaluator, game-tree recursion, parameter sweep or CI is needed.

Archived run paths remain the paths that were actually used. The fresh
input snapshots identify its original reads and do not replace old contracts.
