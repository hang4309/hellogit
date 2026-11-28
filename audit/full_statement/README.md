# Independent review evidence

[REVIEW.md](REVIEW.md) is a byte-identical copy of the final independent report
`review_revision3_97c41d8.md`; its SHA-256 is
`94c2b4e80fef7b0e24e27d46599ddf76c0fe05ddbdf1dac78a3b8b1c0380ea97`.

The reviewer froze each source revision, recomputed file hashes, inspected
the primary conjecture, independently tested arithmetic and axiom-gate behavior,
and fetched the actual CI job logs. The earlier failed versions and their
reports are preserved without relabeling them as verified.

## Reproduce the supplementary checks

From the repository root, using Python 3:

```bash
python3 audit/full_statement/independent_exact_checks.py
python3 audit/full_statement/probe_axiom_gates.py
python3 audit/full_statement/verify_successful_ci_evidence.py
```

The first command performs the independent finite arithmetic search.
The second replays eight controls against the frozen axiom gate.
The third checks the fetched CI evidence, source manifests, checkout SHA,
compiler version, step results, and actual final axiom lines.

These commands are not a local Lean compilation. To reproduce the proof
itself, follow [FORMALIZATION.md](../../FORMALIZATION.md).

## Files

- Final review: [REVIEW.md](REVIEW.md).
- Fresh statement-only review: [fresh_statement_review_v3.md](fresh_statement_review_v3.md).
- Independent arithmetic outcomes: [exact_check_results.json](exact_check_results.json).
- CI evidence verification: [revision3_ci_verification.json](revision3_ci_verification.json).
- Frozen final identities: [revision3_manifest.json](revision3_manifest.json).
- Full logs and earlier failed reports are retained in this directory.
- `remote_frozen/`, `revision2_frozen/`, and `revision3_frozen/` are historical
  audit snapshots, not additional Lake build targets. The first two are
  explicitly failed candidates.
