# Q: A=2 route retirement and terminal supports

Read [the aggregate audit](../CRIM4_Q_ORIGINAL_D3_A_RETIREMENT_REVIEW.md)
and its separate independent reports. The A-M89 value-two obstruction
proves A>=3 on every odd d>=3 and retires that proposed route. Old F=2
and its A-D2 exclusion remain valid. New B/T/H supports advance original
D3's terminal D9 candidate Z; its D2 child U has an exact-one criterion
with two open conditions J!=1 and E!=1. U=1, U!=2, Z=2 and original D3
closure are not proved. The parent ledger stays 15/18 (odd d>=5), 14/18
(d=3), with zero new parent closures.

`reviewer/` preserves three separate mathematical programs and original
runs, plus the separately frozen navigation review. `verifier_main/`
covers the first two manuscripts; `verifier_terminal_d2/` independently
covers the third. All their original evidence is preserved, including
the second verifier's explicitly documented early source-reading failure
with unknown historical timing fields left unknown. `author/` is provenance
only. The B/T and H/U author packages use explicit whitelists; exploratory
candidate tables are not included or counted as accepted proofs.

`publication_replays/` contains one actual final-path replay per frozen
fresh program. These are assembly evidence, not additional independent
reviews. Actual timestamps and paths legitimately differ; receipts compare
all other fields and bind the unchanged scripts and proof inputs.

## Reproduce the accepted mathematical checks

Use a checkout containing fixed commit
`afde3ffa4f9a7a2ece4b8443ca409950665c5148`, and new output filenames:

```bash
python -B audit/q_original_d3_a_retirement/verifier_main/fresh_check.py \
  --repo . --proof-dir research --output /tmp/q-retirement-main-new.json
python -B audit/q_original_d3_a_retirement/verifier_terminal_d2/scripts/verify_terminal_d2_v1.py \
  --repo . --proof-dir research --output /tmp/q-terminal-d2-new.json
```

The programs use standard-library affine checks, literal DFA data and
fixed-pin git reads. They do not execute the historical checker, evaluate
SG recursively or sweep parameter values. Mathematical mex and dependency
logic are separately reviewed in the reports; this is not proof-assistant
formalization or a new proof of every transitive old contract.

The older A and F research documents now have current-status prefixes.
Their exact original bytes are retained flat under
`provenance/historical_proofs/`. Historical hash-bound replays must use
that directory (or the original fixed-commit contents) as their proof
directory, not the newly prefixed current research documents. The old
historical runs were not rerun or relabeled here.

`provenance/` includes the actual prior afde3ffa publication receipt,
sanitized external checks, public issue #18, reviewed navigation and
aggregate bytes, and the assembly file registry. No personal email body
or mailbox identifier is included. The gate and SHA-256 manifest describe
the prepared package and do not prefill their own future commit SHA.
