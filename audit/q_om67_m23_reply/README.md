# Evidence for the Q shared-even-reply continuation

Main acceptance record: [O-M23/M67 review](../CRIM4_Q_O_M23_M67_REVIEW.md).
Fixed accepted mathematical input:
`40ef6b9aef3663d4e1efbb1dd70541d7291ef0de`.
The four frozen mathematical manuscripts are stored under `research/`.

## Portable fresh-verifier replay

From the repository root:

```sh
python audit/q_om67_m23_reply/verifier/run_verification.py \
  --repo . \
  --proof-dir research \
  --output-dir /tmp/q-om67-independent-replay
```

The launcher records the actual verifier argv, timestamps, stdout,
stderr, exit status and script hashes. The verifier reads old source
bytes using `git show` at the fixed commit, hashes the four supplied
manuscripts, and independently reconstructs their symbolic proof
objects. It records the current checkout HEAD without treating a
later navigation header as a mathematical input.

The literal DFA data are parsed; the old Python module is not
executed. There is no SG evaluator, recursive game-tree expansion
or numerical parameter sweep. The fresh verifier has no dependency
on author or Reviewer implementations.

Verify the complete assembled publication from the repository root:

```sh
sha256sum -c audit/q_om67_m23_reply/SHA256SUMS
```

The global manifest excludes itself and any subsequently generated
Git commit identifier. It contains no circular self-hash promise.

## Reviewer evidence

`reviewer/` contains the separately written symbolic review scripts,
individual reports, fixed-contract ledger and all actual execution
records. The reports give each exact explicit command using
`--repo`, `--proof-dir` and `--output-dir`. Mathematical inputs are
pinned to the accepted commit. Any additional working-source identity
guard is stated in the Reviewer reports; a detached worktree at the
fixed commit can supply that checkout while current `research/`
supplies the frozen manuscripts.

The initial terminal text-guard capitalization failure is retained
with its actual script snapshot and logs. Final successful runs are
not substituted for that development history. No mathematical
manuscript repair was required by either independent role.

## Artifact roles

| Path | Role |
|---|---|
| `author/terminal/` | Author code and real support/candidate executions; not independent acceptance |
| `author/even_y/` | Author Y bookkeeping, helper, source bindings and real execution |
| `author/shared_a/` | Author shared-A bookkeeping, actual L2 ledger and real execution |
| `reviewer/` | Separate independent Reviewer decisions, code, source contracts and captured runs |
| `verifier/` | Fresh-context independent final implementation, report and captured run with pinned sources |
| `remote_incremental.json`, `remote_prepublication.json` | Read-only GitHub and accessible Gmail queries, refs and timestamps |
| `navigation_preassembly.md`, `navigation_postassembly.md` | Independent scope/link checks before and after assembly |
| `publication_replay/`, `publication_checks.json` | Unchanged independent verifier replayed from final paths; actual assembly checks |
| `EVIDENCE_MAP.json`, `SHA256SUMS` | Role/path bindings and final artifact hashes |

Original author delivery manifests, when retained, record their
original draft directory layout. EVIDENCE_MAP maps those mathematical
inputs to the single frozen copies under `research/`; use the global
publication SHA256SUMS for the assembled repository layout.

## Exact result and counting boundary

The main shared result is A_c=(1,2,0,0,c,1,1)=2 for even c>=4.
It gives an actual value-two reply from each of O's M23 and M67
children. Y_c=(1,1,0,0,0,c,1,1)=2 gives another reply for the
same M67 child. Three reply edges close exactly two O rows.

The accepted four manuscripts contain 17 complete table instances,
168 raw operations, 122 distinct rows summed within tables, and
413 exact row-pair comparisons. These are symbolic-object counts,
not globally unique positions, SG samples or a held-out test score.
The fresh Verifier's extra contract and conjugation records retain
their own precise denominators.

The remaining global O rows are D2,D8,M12,M89. Pointwise the
central condition remains unless its actual smaller-O premise is
available. O=2, original D4, original-parent equality, general Q=3
and the staircase formula remain open. Original-parent counts stay
13/18 for odd d>=5 and 12/18 at d=3. No A2/Y2, Lean formalization,
CI certification or broader completion is claimed.
