# Auxiliary M34 author provenance

This file records the drafter's executions and preparation steps. It is
separate from `CRIM4_Q_M34_TERMINAL_SUPPORTS.md`; its successful author
checks are not independent acceptance or a substitute for mathematical
review.

## Scope and fixed input

The immutable accepted repository input is
`9b1535a18da79a7b65d1c0bd6d3033e035957f87` in
`/workspace/scratch/ed9e1de5dec9/open-math-research`.
The mathematical output covers the four expressly named families
`R=(4,2,d,1,0)`, `Z=(1,1,2,2,d,1,0)`,
`U=(1,3,1,1,d,0,1)`, `V=(1,0,2,1,1,d,1,0)` and the
shorter endpoint exclusion `G(1,2,2,d,1,0) != 1`, for odd `d >= 3`.
It makes no claim about completion of the full original M34 ledger.

The old `OldB2`, `OldS4`, `OldH`, and `OldCor` statements are reused
at their exact stated domains. They are not represented as newly
proved results. Only the literal DFA transition table and accepting
states were extracted through AST parsing. No old mathematical
program was imported or executed.

## Actual mathematical executions

There were two mathematical script executions in this auxiliary
author task, both retained. Neither execution was a recursive SG
calculation, a game-tree expansion, or a parameter sample or sweep.

1. `named_tables_v1.py` was run once. It produced complete one-step
   affine ledgers for the explicitly named `T`, `Z`, `U`, and `V`
   candidates, including exact within-table collision equations and
   finite DFA seed/EE identities. Its output is retained in
   `named_tables_v1.json`; the command, exit code, stdout, and empty
   stderr are retained in `named_tables_v1.log`. Exit code: 0.
   The extra complete `T` ledger was exploration and is not used to
   assert an exact value of `T` in the final theorem.
2. `check_m34_supports.py` was run once as `AUTHOR_01`. Its exact
   source, command, timestamps, exit code, stdout, stderr, and hashes
   are retained in `runs/AUTHOR_01/`. It produced
   `m34_supports_ledger.json`. The check covers the four final
   complete one-step tables, 49 raw operations, 44 distinct
   parent-child records, 226 exact affine collision obligations,
   36 P rows and eight prescribed one-move SG-1 replies. It also
   checks the exact OldS4 OAE prefix, OldCor length/end hypotheses,
   and the direct `T -> OldB2` decrement. Exit code: 0.

No failed mathematical execution or discarded mathematical run
occurred within this auxiliary task. There was no claimed failed
candidate proof hidden by the final four-family output. In
particular, `T` is excluded from value one by its actual legal
option to OldB2; no reverse edge from `T` to the longer `Z` is used.

## Manuscript preparation, before freezing

`write_support_manuscript.py` is a formatter: it renders the authored
explanations and the checked literal ledgers into the standalone
Markdown manuscript. It does not run new mathematical checks.
An initial render was followed by two prose corrections before
freezing:

- The mex explanation was clarified to distinguish all P options
  from the N options carrying replies. This also correctly covers
  the all-P `R` table.
- The `V` explanation was corrected to say that D1 creates two
  leading zeros and trims both. The original internal zero is also
  removed by an actual adjacent merge in M12=M23. It was not
  claimed to survive D1.

The formatter was then rerun. The final manuscript and the separate
author execution artifacts are frozen by
`FROZEN_M34_SUPPORT_MANIFEST.json`. The manuscript copy under
`frozen/` is byte-identical to the final author-root manuscript.
No mathematical script was rerun for these prose corrections.

## Review boundary

The mathematical manuscript may be supplied to independent review
without the author checker or its successful output. This provenance
file and the artifact manifest disclose the author-side checks
separately. The drafter does not issue an independent PASS verdict.

No repository file, commit, branch, PR state, mailbox, or external
service was modified by this auxiliary author.
