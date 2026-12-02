# Round 8 publication and reproduction verification

**Result: PASS.** This is a same-model internal publication/reproduction check. It is not a new mathematical certification, an external review, Lean verification, or completion of Narayanan Conjecture 1.

## Frozen input and permitted scope

- Input manifest: `audit/narayanan01/round8/REVIEW_INPUT_SHA256SUMS.txt`.
- Independently supplied SHA256 anchor: `494791c9aace3fa1d5a40fc04bfac9574934f6ad68c4a5cecca36047461672d3`.
- Required entry count: `36`; all entries are rehashed before candidate inspection and again after command execution.
- Permitted baseline: `ecd253c4b1e4794585aea963a1bfdeb4c371e837` or a descendant HEAD.
- Observed HEAD: `ecd253c4b1e4794585aea963a1bfdeb4c371e837`.
- Only HANDOFF.md and research/NARAYANAN_01_STATUS.md may change among baseline files. All other baseline HEAD/index/worktree bytes and modes are checked.
- Only the four named research drafts and audit/narayanan01/round8/ evidence may be added.

## Findings and limits

- P0 publication/integrity failures: 0.
- P1 findings: none beyond the explicit failed checks, if any.
- P2 scope limitation: same-model internal review and finite computation do not establish a new theorem, an external review, an unseen holdout, or the original conjecture.

- HANDOFF opening, Narayanan STATUS opening, the four manuscript scope statements, and round8 README explicitly retain the unfinished all-n, all-graph original inequality. The publication check does not independently re-certify their mathematical derivations.
- The capacity report and README distinguish ten named five-point supports, three named long-ring inverse-slot controls, and twenty coefficient compositions from an all-order graph sweep. Their analytic conclusions remain limited to the stated source domains.
- The periodic review discloses one diagnostic parameter e=6804, not an all-e computational proof. It distinguishes frozen-table insufficiency from the repaired joint allocation, and does not leave the repaired family listed as an unresolved final-table counterexample.
- P2 methodological disclosure is present in review_periodic/review.md, README, HANDOFF, and Narayanan STATUS: after initial independent analysis, an agent-status call exposed another author's summary. This is same-model internal review, not wholly isolated blind review, external review, or independent-model certification.
- The twins report and README state that 2,016 marked recoveries and 2,016 unmarked recoveries concern the same 2,016 bad inputs at two stages; they are not 4,032 independent cases. Its six named templates do not certify the original all-n conjecture.
- The capacity necessity argument now explicitly distinguishes zero cross edges (disconnected support) from nonzero cross edges with no two-edge matching (degree-one vertex or cut vertex). The packaging-path assertion and its correction are disclosed without describing them as a hidden failed mathematical test.
- The only compiled Lean scope is described as historical round-1 correspondence and the n=1 boundary; the exact all-n statement remains a Prop definition. This verifier never invokes Lean, Lake, CI, old diagnostics, remote operations, issue changes, or external communications.

## Public-command reproduction

Only the three new round-eight commands below are eligible for execution, once each. No old diagnostic, Lean command, remote Git operation, or communication to others is performed.

| Command | Exit | stdout bytes | Reviewer stdout identical | stderr bytes |
| --- | ---: | ---: | --- | ---: |
| capacity | 0 | 3194 | True | 0 |
| periodic | 0 | 2790 | True | 0 |
| twins | 0 | 4124 | True | 0 |

```text
python3 audit/narayanan01/round8/review_capacity/check.py --draft research/NARAYANAN_01_B_LOW_RESIDUAL_HALL.md --technical research/NARAYANAN_01_B_FIVE_VERTEX_SWITCHING.md --repository-root .
```

Actual records: [command](commands/capacity.command.txt), [stdout](commands/capacity.stdout.txt), [stderr](commands/capacity.stderr.txt), [exit](commands/capacity.exit.txt).

Observed stdout SHA256: `7559dadf9b3160411b231b5359bcf88b6f0908ef83e3e0757cd064834febd325`; reference: `audit/narayanan01/round8/review_capacity/stdout.txt`.

```text
python3 audit/narayanan01/round8/review_periodic/check.py --draft research/NARAYANAN_01_PERIODIC_ALLOCATION_REPAIR.md --repository-root .
```

Actual records: [command](commands/periodic.command.txt), [stdout](commands/periodic.stdout.txt), [stderr](commands/periodic.stderr.txt), [exit](commands/periodic.exit.txt).

Observed stdout SHA256: `6dcdb9da12f57a74dbb90666551d2f8c5ae4380ec049afa22acbb7fbfe39b3bc`; reference: `audit/narayanan01/round8/review_periodic/stdout.txt`.

```text
python3 audit/narayanan01/round8/review_twins/check.py --draft research/NARAYANAN_01_TWIN_NONNEIGHBORS.md --repository-root .
```

Actual records: [command](commands/twins.command.txt), [stdout](commands/twins.stdout.txt), [stderr](commands/twins.stderr.txt), [exit](commands/twins.exit.txt).

Observed stdout SHA256: `c613f0145648d7a3f1711470b6dea872c1ead25a6e48f93e7242ac9f975629c5`; reference: `audit/narayanan01/round8/review_twins/stdout.txt`.

## Integrity and link checks

| Check | Result |
| --- | --- |
| `input_manifest_gate/anchor` | PASS |
| `input_manifest_gate/count` | PASS |
| `input_manifest_gate/required_coverage` | PASS |
| `input_manifest_gate/all_entries` | PASS |
| `git/baseline_ancestry` | PASS |
| `git/index_no_unmerged_stages` | PASS |
| `git/HEAD_baseline_integrity` | PASS |
| `git/index_baseline_integrity` | PASS |
| `git/worktree_baseline_integrity` | PASS |
| `git/no_python_bytecode` | PASS |
| `anchors/exact_fixed_target_bytes` | PASS |
| `anchors/lean_source_sha256` | PASS |
| `anchors/handoff_tail` | PASS |
| `hashes/embedded_manifests` | PASS |
| `links/repository_relative_targets` | PASS |
| `scope/anchored_human_publication_read` | PASS |
| `reproduction/capacity` | PASS |
| `reproduction/periodic` | PASS |
| `reproduction/twins` | PASS |
| `post_execution_input_gate/anchor` | PASS |
| `post_execution_input_gate/count` | PASS |
| `post_execution_input_gate/required_coverage` | PASS |
| `post_execution_input_gate/all_entries` | PASS |
| `reproduction/read_only_worktree` | PASS |
| `reproduction/exactly_three_new_invocations` | PASS |

Detailed measured values and per-input digests are in [results.json](results.json). The verifier's own actual stdout, stderr and exit are in [verifier.stdout.txt](verifier.stdout.txt), [verifier.stderr.txt](verifier.stderr.txt), and [verifier.exit.txt](verifier.exit.txt).

The final HANDOFF Current live state tail is checked against its fixed 16,619-byte digest. The three named missing historical CRIM4 links are allowed only inside that preserved tail. The future verifier report and publication manifest are explicitly prospective link targets.

## Reproduce this publication check

```sh
python3 audit/narayanan01/round8/verify_bundle/verify_bundle.py --repository-root . --output-dir /tmp/narayanan-round8-publication
```

The output directory must be outside the repository. Descendant HEADs are accepted only when all baseline protection and path restrictions still hold. The output contains a copy of [verify_bundle.py](verify_bundle.py), the actual command records, this report, results, and [SHA256SUMS.txt](SHA256SUMS.txt). The SHA256 manifest excludes itself.
