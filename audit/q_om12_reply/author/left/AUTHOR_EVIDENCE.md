# Author evidence for the O-M12 left support

Mathematical input is the frozen v2 manuscript
`CRIM4_Q_O_M12_LEFT_SUPPORT.md`, SHA-256
`5a91b5675e8758fef64223ccd4702bf096c0dbb6323acbc88d7ad41bf2bd8f0c`.

The sole manuscript-bound author execution is `author_run01/`.
It ran on 2026-11-30 at 21:09:34 UTC, returned exit 0, and produced
empty stderr. The actual argv, timestamps, script/helper/manuscript
hashes before and after, and stdout/stderr hashes are retained in
`author_run01/execution.json`. These are author observations, not an
independent mathematical verdict.

The execution reconstructed one complete affine table: 12 raw moves,
eight distinct children, all 28 row pairs, and eight canonical-word
profiles. The measured final states are `9,2,2,2,2,2,2,2`. The first
child has value two by the exact accepted old T theorem; the seven
other children are zero. The complete value list is therefore
`2,0,0,0,0,0,0,0`, with mex one. Two literal decrement edges were
checked, one for source orientation and one for the actual J reply.

## Replay

Keep `author_check.py` and `affine_author.py` adjacent. The supplied
repository must contain commit
`30f25b37b1f39a9080e8f2e5ce915bb01853c821`; mathematical source bytes
come from `git show` at that pin, independently of later HEAD changes.
Choose a new output directory to preserve the original run.

```sh
python AUTHOR_DIR/author_check.py \
  --repo REPOSITORY_DIR \
  --manuscript REPOSITORY_DIR/research/CRIM4_Q_O_M12_LEFT_SUPPORT.md \
  --output-dir NEW_AUTHOR_OUTPUT_DIR
```

No old program is imported or run. The helper parses only the DFA's
literal transition assignment. There is no SG evaluator, recursive
game-tree expansion, numerical parameter sweep, old mathematical
checker execution, or CI.

## Revision history

The first handed-off mathematical bytes are retained in
`history/CRIM4_Q_O_M12_LEFT_SUPPORT_v1.md`, SHA-256
`d3c1d1195f0452154366380cd2c77a962f632ec71df641b9db1c308d3fe9ce4c`.
The parent found two literal `+` characters left by text assembly in
the distinctness paragraph. V2 replaces those characters by their
intended line breaks. The mathematics, table, identities, domains and
claims did not change. `REVISION_HISTORY.json` records the actual
change and both hashes.

No manuscript-bound author check had run against v1. Accordingly,
there is no fabricated old execution or timestamp. Earlier named
one-layer exploratory tables remain in the author's scratch directory;
they are outside this delivered proof's scope and are not counted in
its measurements. There was no failed manuscript-bound author run.

`SHA256SUMS.txt` binds the final manuscript, original v1, revision
record, source ledger, this note, final code and actual run outputs.
It excludes itself. The author will not change these bytes after
issuing the final hash notice.
