# O-D3 recovery evidence

Current verdict and exact mathematical scope:
[CRIM4_Q_O_D3_RECOVERY_REVIEW.md](../CRIM4_Q_O_D3_RECOVERY_REVIEW.md).

This directory publishes a compact selection of the executed evidence.
Old repository source snapshots and duplicate frozen manuscripts are
not copied here: old inputs are available at commit
`6495f318a05ab106f31f42c5a8a606964a938a08`, and the three new proof
files in `research/` are byte-identical to the reviewed manuscripts.

## Manuscripts

- [O local D3](../../research/CRIM4_Q_D4_O_D3_REPLY.md)
- [Short K obstruction](../../research/CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md)
- [W/S reply obstruction](../../research/CRIM4_Q_O_D2_FIRST_REPLY_OBSTRUCTION.md)

Their internal author-draft labels describe the frozen input state.
The acceptance reports below supersede those historical labels.

## Independent reports and actual observations

| Role and scope | Report | Executed program | Actual observations | Run metadata |
|---|---|---|---|---|
| Reviewer, pre-existing O-terminal and O reduction | [report](REVIEW_EXISTING.md) | [program](reviewer_existing.py) | [JSON](reviewer_existing.json) | [exit/command](reviewer_existing_run.json) |
| Reviewer, two reconstructed proofs | [report](REVIEW_RECOVERY.md) | [combined program](reviewer_new.py) | [combined JSON](reviewer_new.json) | [exit/command](reviewer_new_run.json) |
| Reviewer, new W/S obstruction and final portable run | [report](REVIEW_FIRST_REPLY.md) | [same combined program](reviewer_new.py) | [same combined JSON](reviewer_new.json) | [same run](reviewer_new_run.json) |
| Fresh-context Verifier, all three new proofs | [report](VERIFIER_REPORT.md) | [program](verifier.py) | [JSON](verifier.json) | [exit/command](verifier_run.json) |

The Reviewer and Verifier authored separate code. Neither reused an
author's PASS as a verdict; the Verifier did not read the Reviewer
or author execution files. Counts in their reports are named symbolic
objects, not empirical parameter coverage or success rates. The two
V parity domains are represented differently by the two programs;
their counts must not be added together as independent progress.

The exact original working names, byte sizes and hashes are recorded
in [EVIDENCE_MAP.json](EVIDENCE_MAP.json). Run metadata retains the
actual historical command paths; use the portable commands below to
reproduce in another checkout. Empty stderr was recorded in the
source run metadata; zero-byte duplicate files are omitted here.
The reports also describe successful preliminary runs retained in
the work session. This compact selection publishes their final
superseding programs and complete observations, not duplicate earlier
success artifacts. There were no failed runs discarded from this
publication's mathematical evidence.

## Portable reproduction

Run from the repository root using Python 3. The scripts use the
standard library and `git show` for their fixed old inputs. Outputs
below go outside the repository. No SG evaluator or parameter sweep
is invoked.

```bash
python audit/q_od3_recovery/reviewer_existing.py --repo . > /tmp/q_od3_reviewer_existing.json
python audit/q_od3_recovery/reviewer_new.py --repo . > /tmp/q_od3_reviewer_new.json
python audit/q_od3_recovery/verifier.py --repo . --draft-dir research --output-dir /tmp/q_od3_fresh_verifier
sha256sum -c audit/q_od3_recovery/SHA256SUMS
```

The new-proof programs first check the three manuscript SHA-256
values. All old sources remain pinned to `6495f318`, even after
the repository HEAD moves. This reproduces structural bookkeeping;
the reports separately explain the positive-value mex arguments,
exact theorem domains, actual endpoints and decreasing inductions.

## Author evidence, kept separate from independent acceptance

| Draft | Author program | Author observations | Old-source hashes |
|---|---|---|---|
| Short K | [program](author_short.py) | [JSON](author_short.json) | Included in the observation JSON |
| O-D3 | [program](author_od3.py) | [JSON](author_od3.json) | [JSON](author_od3_sources.json) |
| W/S obstruction | [program](author_first_reply.py) | [JSON](author_first_reply.json) | [JSON](author_first_reply_sources.json) |

Author files retain their original bytes, including historical work
paths where present. They document the draft-stage checks and are
not the portable independent verification entry points. Use the
Reviewer/Verifier programs above for that purpose.

The [SHA256SUMS](SHA256SUMS) manifest binds this directory, the
three proof manuscripts, current review summary and navigation
files. It excludes itself to avoid a circular digest.
