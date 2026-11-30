# Frozen independent Reviewer package: O-M67 continuation

## All-four decision

**All four exact frozen mathematical manuscripts are accepted by this
independent Reviewer, relative to their fixed accepted source contracts.
P0: none. P1: none. P2: informational domain, naming and scope guards
only; no author manuscript correction was required.**

This is the Reviewer decision. A separate fresh-context Verifier remains
an independent acceptance role; this package does not represent or replace
that Verifier's evidence. The Reviewer did not write author repairs, read
author checkers or observations, modify the repository or manuscripts,
or change remotes.

The accepted source pin is
`40ef6b9aef3663d4e1efbb1dd70541d7291ef0de`. Every manuscript hash was
observed to match before the mathematical text was read.

### Frozen mathematical inputs

| Manuscript | SHA-256 |
|---|---|
| CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md | `e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e` |
| CRIM4_Q_O_M67_EVEN_REPLY.md | `11c0e70a7e360f92a2c1b205c3940a149fb2dd3d3deb2c0a37fcf9dc248b3c64` |
| CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md | `ddb094e50841ac84e5438e7b5b6831f7afdec4f5c57c2919f15314f6ccb873f3` |
| CRIM4_Q_O_M23_M67_SHARED_REPLY.md | `aa1a7a34c60b18a2374353782ce93969ca635db159008fb215ca12152978e155` |

## Mathematical conclusions, with local names qualified

The terminal support independently proves
`G(1,0,0,c,2)=1` and `G(1,0,0,0,c,2)=2` for every even c>=2.
It also excludes `(1,1,0,0,0,c,2)` from two through its actual D1.
It alone closes no O row.

The even-Y manuscript proves `G(1,1,0,0,0,c,1,1)=2` for even c>=4,
using the two complete supports `(2,0,0,0,c,0,0)=1` and
`(2,0,0,0,c,1,1)=1`. It closes O-M67 because its child
V=(1,1,1,0,0,c,1,1) has the actual D3 move to Y. That manuscript,
considered by itself at the pin, correctly leaves five noncentral O rows.

The terminal-candidate manuscript proves
`G(1,0,1,0,0,t,1)=2` for every positive odd t and
`G(1,0,1,0,0,c,2)=2` for every even c>=2, with its actual A1
conjugate base and strict odd-parameter induction. Its two resulting
terminal-candidate inequalities do not close V or an O row by themselves.
Its auxiliary even `(1,0,1,0,0,c,1)!=2` statement is also supported.

The shared-reply manuscript proves
`G(1,2,0,0,c,1,1)=2` for every even c>=4, through nine complete
tables. It newly proves actual L2=(2,0,0,2,1)=1 before using the
boundary chain L2 -> B2 -> B3 -> A4. It independently closes
O-M23 and O-M67, using only the T2 part of the terminal companion,
not the even-Y manuscript.

For O_d=(1,1,1,0,0,1,d,1,1), odd d>=3, the three verified replies are:

| O row | Its exact child | Single reply from that child | Exact value-two target |
|---|---|---|---|
| M67 | (1,1,1,0,0,d+1,1,1) | D3 | (1,1,0,0,0,d+1,1,1) |
| M67 | (1,1,1,0,0,d+1,1,1) | M23 | (1,2,0,0,d+1,1,1) |
| M23 | (1,2,0,0,1,d,1,1) | M56 | (1,2,0,0,d+1,1,1) |

These are **three replies closing two O rows**. The combined noncentral
residual is exactly **D2,D8,M12,M89**. A general fixed d additionally
retains the central condition. At d=3 it is excluded by the actual
O1=2 reply; for larger d, a smaller O_(d-2)=2 premise is still needed.
No O equality, original D4 closure, original-parent equality, general
Q=3, or staircase result is proved. Original-parent counts stay at
13/18 for odd d>=5 and 12/18 at d=3.

## Independent checks and exact scope of the evidence

| Independent script / proof | Complete tables | Raw operations | Sum of distinct rows | All-domain row pairs | Profiles |
|---|---:|---:|---:|---:|---:|
| terminal_two_review.py | 2 | 17 | 12 | 30 | 12 variable; one true c2 transient |
| even_y_review.py | 4 | 47 | 34 | 145 | 34 variable, EE-fixed from c4 |
| terminal_candidates_review.py | 2 | 22 | 16 | 56 | 16 variable, plus two actual base conjugations |
| shared_reply_review.py | 9 | 82 | 60 | 182 | 54 variable and 6 actual fixed words |

Counts are within the named tables, not claims of globally unique
game positions or independent test samples. The Y script additionally
reconstructs the pinned O inventory (16 operations / 14 children /
91 exact pairs) and the original parent (18 distinct children / 153
exact pairs) for scope accounting.

The four scripts generate legal one-layer operations independently,
merge equal full tuples, solve every distinct-row equality as an exact
affine system over its full domain, and reconstruct canonical-word
prefix/seed/EE/suffix identities. They check actual legal reply edges,
fixed conjugations, exact source domains, complete mex certificates,
the true bases and the strict descent where needed. The final script
checks 31 separate contract uses including fixed calls; it does not
infer acceptance from the author's differently grouped counts.

No SG evaluator, recursive game tree, parameter sweep, old mathematics
checker or CI was used. The old DFA program was never imported or
executed. Only its transition and accepting-state literal assignments
were extracted through AST. A rejecting state supplies no positive
nimber in these proofs.

## Reports and source-contract registry

The four full decisions are:

- `REVIEW_TERMINAL_TWO.md`
- `REVIEW_EVEN_Y.md`
- `REVIEW_TERMINAL_CANDIDATES.md`
- `REVIEW_SHARED_REPLY.md`

`ACCEPTED_SOURCE_CONTRACTS.json` binds all 15 distinct fixed accepted
source files, 23 exact positive-contract records and the four final
Reviewer scripts. Each contract is qualified by its literal tuple,
source section and precise domain. Particular restrictions retained
throughout are C-prefix F even>=4, old EvenL even>=4, odd T>=3,
and the exact OAE suffix `(t,1^n,0)` with t>=3 odd and n>=1 odd.
Actual L2 is a new proof, not an extension silently attributed to
old EvenL. The prior preliminary contract inspection is retained as
`FIXED_CONTRACTS.md`, `fixed_source_identity.json`, and
`fixed_source_excerpts.json`.

## Replaying the final scripts

All scripts accept `--repo`, `--proof-dir`, and `--output-dir`;
individual `--manuscript` paths are also supported, and the three
dependent scripts accept `--companion`. Defaults retain the scratch
locations, but explicit paths are sufficient for replay after copying
the package. The accepted repo must be a checkout at the exact pin
above, and its checked accepted source files must match that pin.
The separately supplied proof directory may be the later publication's
research directory, provided the four frozen manuscript hashes match.

The actual final executions used these explicit commands:

```bash
python /workspace/scratch/41e6a1a96562/reviewer_om67/terminal_two_review.py \
  --repo /workspace/scratch/41e6a1a96562/open-math-research \
  --proof-dir /workspace/scratch/41e6a1a96562/om67_frozen_inputs \
  --output-dir /workspace/scratch/41e6a1a96562/reviewer_om67/terminal_two_run

python /workspace/scratch/41e6a1a96562/reviewer_om67/even_y_review.py \
  --repo /workspace/scratch/41e6a1a96562/open-math-research \
  --proof-dir /workspace/scratch/41e6a1a96562/om67_frozen_inputs \
  --output-dir /workspace/scratch/41e6a1a96562/reviewer_om67/even_y_run

python /workspace/scratch/41e6a1a96562/reviewer_om67/terminal_candidates_review.py \
  --repo /workspace/scratch/41e6a1a96562/open-math-research \
  --proof-dir /workspace/scratch/41e6a1a96562/om67_frozen_inputs \
  --output-dir /workspace/scratch/41e6a1a96562/reviewer_om67/terminal_candidates_run

python /workspace/scratch/41e6a1a96562/reviewer_om67/shared_reply_review.py \
  --repo /workspace/scratch/41e6a1a96562/open-math-research \
  --proof-dir /workspace/scratch/41e6a1a96562/om67_frozen_inputs \
  --output-dir /workspace/scratch/41e6a1a96562/reviewer_om67/shared_reply_run
```

For a replay, choose a separate output directory to preserve these
original observations and raw execution records.

## All real run records, including the failure

| Record | Actual child exit | Result |
|---|---:|---|
| terminal_two_run/run01 | 1 | Reviewer harness literal-text guard expected capitalized `For positive c,`; accepted source actually has `Define, for positive c,`. Failed before new mathematical checks. Exact failed script snapshot retained. |
| terminal_two_run/run02 | 0 | Corrected literal-text guard; explicit `--manuscript` run passed. |
| terminal_two_run/run03 | 0 | Added alternate `--proof-dir` I/O locator; final explicit run passed. Mathematical assertions unchanged from run02. |
| even_y_run/run01 | 0 | Final explicit run passed, empty stderr. |
| terminal_candidates_run/run01 | 0 | Final explicit run passed, empty stderr. |
| shared_reply_run/run01 | 0 | Final explicit run passed, empty stderr. |

Each stem has `.execution.json`, `.stdout.txt` and `.stderr.txt`.
Execution JSON records the actual argv, actual subprocess exit and
script SHA-256. `RUN_SCRIPT_SNAPSHOTS.json` indexes all six records
and accurately states which script bytes are retained. The terminal
failed version was captured before the guard correction. The four
final versions are copied unchanged as `reviewer_script_runNN.py`
in their run directories, with hashes matching their actual execution
records. **The terminal run02 script was not separately retained at
the time of that run:** only its original actual argv, stdout/stderr,
exit and `82947eb1925d92f413221492f12a36b075cf9293450988efbdef7214f9dc7444`
script hash are preserved. No reconstructed historical script is
included or represented as an actual retained snapshot. Original
execution records contain no timestamp; none has been added.
No failed run was erased or recast as a pass; run01 was a Reviewer
source-text guard error, not a defect in the author's mathematics.

### Final script SHA-256 values

| Script | SHA-256 |
|---|---|
| terminal_two_review.py | `5e864dad9cf473e5b5a8fb1d53dfcdf6060a32e88946e81f6d78f9e492da57e4` |
| even_y_review.py | `8f6ae48f7efe88c6e64d98f7a411cf9f5f42098f762a92936ac4b5f725f5b981` |
| terminal_candidates_review.py | `917e2752e57b397ad113617d650e463e5b6978e09ed4dd06c825763d6e391d5c` |
| shared_reply_review.py | `89451e7cdeee8ce875b1e8115dfc6c9fd6e085a58deae539f7df26ede7502964` |

## Freeze

`SHA256SUMS.txt` lists every other regular file in this Reviewer
package using paths relative to the package root. It excludes itself
to avoid a self-reference. The root agent receives its own SHA-256
separately with the final freeze notice. These exact bytes may be
copied for publication; the Reviewer will make no further edits after
issuing that notice.

