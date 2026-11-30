# Evidence for the Q even-gap continuation

Main acceptance record: [Q O even-gap review](../CRIM4_Q_O_EVEN_GAP_REVIEW.md).
Fixed accepted input: `72d33fcc7e748547fafff40c010b604be76cd7a2`.
The five mathematical manuscripts are stored once, under `research/`.

## Main portable replay

From the repository root, run the independently written fresh Verifier:

```sh
python audit/q_od6_even_reply/verifier/verify_all.py \
  --repo . \
  --proof-dir research \
  --output-dir /tmp/q-od6-verifier-output
```

This command checks the five frozen manuscript hashes, loads and hashes
accepted sources from the pinned commit using `git show`, and independently
rebuilds all named one-layer proof objects. It does not execute the old
program from which literal DFA constants are parsed, and contains no SG
evaluator, recursive game search or parameter sweep.

The optional `--require-working-sources` was used in the actual final
prepublication run. After publication, the navigation headers of the Q
master/O reduction intentionally differ from the pinned snapshot. Omit
that option for replay at the new HEAD: the mathematical inputs still
come from the same pinned commit, while working-file digests and any
differences remain explicitly recorded.

Verify the exact mathematical bytes from the `research` directory:

```sh
sha256sum -c ../audit/q_od6_even_reply/verifier/SOURCE_SHA256SUMS.txt
```

Verify the full publication manifest from the repository root:

```sh
sha256sum -c audit/q_od6_even_reply/SHA256SUMS
```

The manifest excludes itself and any later Git commit identifier, so it
contains no circular hash promise.

## Reviewer replay

The independent Reviewer scripts and full execution records are in
`reviewer/`; [PORTABILITY.md](reviewer/PORTABILITY.md) gives each explicit
command. Their preserved identity guards require `--repo` to point to
a checkout at the fixed accepted commit, while `--manuscript` points
to the frozen file in the current research directory. A separate
detached worktree can supply that accepted-source checkout without
changing the active research branch or main.

The middle review additionally binds the exact earlier independent
four-zero review through `--companion-review`; its historical file is
preserved under `reviewer/historical_before_portable/`. The I/O change
diff and AST-preservation record distinguish portability from a change
to mathematical checks. All final explicit-path runs have genuine
captured exit code zero, stdout, stderr and observation hashes.

## Files and roles

| Directory or file | Role |
|---|---|
| `author/terminal/`, `author/four_zero/`, `author/middle/`, `author/first_decrement/`, `author/even_reply/` | Author symbolic bookkeeping; not independent acceptance |
| `reviewer/` | Separate Reviewer code, reports, precise source contracts and actual execution records |
| `verifier/verify_all.py`, `verifier/REPORT_ALL_FIVE.md`, `verifier/final_run/` | Fresh-context independent final implementation, decision and measured output |
| `verifier/REPORT_FIRST_THREE.md` and its original run files | Explicit historical first batch; final all-five result supersedes it |
| `remote_incremental.json`, `remote_refresh.json`, `remote_prepublication.json` | Read-only GitHub and accessible Gmail checks, with exact queries/times |
| `publication_navigation_review.md`, `publication_navigation_post_apply.md` | Independent scope/link/tuple navigation checks before and after assembly |
| `publication_checks.json` and `publication_replay/` | Actual assembled-file, preserved-suffix and relocated independent-code checks |
| `author_only_w/` | Unreviewed optional W exploration, outside all accepted theorem counts |
| `EVIDENCE_MAP.json`, `SHA256SUMS` | Role/source binding and actual artifact digests |

## What the execution counts mean

The accepted manuscripts contain 30 complete table instances, 295 raw
operations, 186 distinct rows summed separately within each table, and
569 exact affine pair comparisons. The counts are symbolic proof-object
accounting, not globally unique positions or tested parameter cases.
Positive values rely on complete mathematical mex reasoning and exact
accepted source contracts; DFA nonacceptance alone never assigns them.

The main result is K_c=(1,1,1,0,0,0,c,1)=2 for even c>=4.
It closes exactly O's local D6 and M78. Six noncentral O conditions
remain, plus the qualified pointwise central condition. Original-parent
counts, O=2, original D4, Q=3 and the staircase conjecture retain the
scope stated in the main acceptance record. No c=2 even-K extension,
Lean formalization, CI certification or broader completion is claimed.
