# Author evidence for the complete O-D2 C reply

The fixed accepted input is ad41ccec394051a4014da064dd8f3180041d728f.
The canonical mathematical manuscript is `CRIM4_Q_O_D2_REPLY_TWO.md`,
SHA-256 1a9a1a23a74ad23bdc236e14f5f195ec6804eb0b337b092e7caa54ddd72d3d16.
Independent acceptance is not supplied by this author package.

## Actual runs and the one revision

There are exactly two formal main-author executions. Both used
`capture_author.py`, which copied the check script, affine helper,
fixed source ledger and capture script into `pre_execution/` before
launching the copied checker. Each run has its actual invocation,
UTC start/end, exit status, before/after hashes, raw stdout/stderr
and observations. Neither record has been rewritten.

| Run | Actual UTC start | Actual UTC finish | Exit | Bound manuscript |
|---|---|---|---:|---|
| author_run01 | 2026-11-30T23:03:15.427862+00:00 | 2026-11-30T23:03:15.486707+00:00 | 0 | initial 4fa23877d3405fcb92d570249d731620e629b687fd238e6df83daa32afb12696 |
| author_run02 | 2026-11-30T23:06:02.737061+00:00 | 2026-11-30T23:06:02.803924+00:00 | 0 | canonical 1a9a1a23a74ad23bdc236e14f5f195ec6804eb0b337b092e7caa54ddd72d3d16 |

Both stderr streams are empty. Both mathematical stdout streams have
SHA-256 956ff1eed46790eb7ff6db55e19918ee1b83f2fb7091e262a56ff4e3ba4f5cd9.
Their bytes are identical because the only manuscript revision corrects
the name of a separate, explicitly non-premise candidate support.

The initial text called the terminal-two support in the separate D3
obstruction “J4 ending in 2”; that manuscript actually calls it J_d.
The corrected sentence spells out J_d=(1,0,0,0,0,1,d,2). The full
initial manuscript is retained under `history/`, and the exact one-line
delta and actual correction timestamp are in `REVISION_RECORD.json`.
No table, tuple in the proof, move, domain, value or quantifier changed.
The second author checker differs from the first only in its required
manuscript hash; both executed script versions are retained.

## Scope of the author checks

The author regenerates one named complete C table: 14 raw operations,
10 within-table distinct children, 45 whole-domain affine comparisons,
10 literal minimum-seed/EE/suffix profiles, and one complete mex
bookkeeping argument. It checks the eight specified support replies
and three separate context edges. The four exact companion hashes
and six old source hashes are checked before their use; the old files
are read through git show at the fixed pin.

The helper is the same root author's already developed affine helper
from the short-support package, SHA-256
d878e931c9aa3f8043b4b71363d85c1f06b7cbd749b3fa5ab47797f1268df0d2.
This reuse is author-side bookkeeping, not an independent reconstruction.
Both helper and checker accept the repository through `--repo`; the
checker takes `--proof-dir` and `--output-dir`. The required companion
files are obtained from the proof directory, not from hardcoded draft
locations. The current author-check script has SHA-256
9a1d72cb6d4f1af7cf158e1fdd0d27212a10e23b720257ca6b938c7068a4d3ad.

Before the formal runs, one explicitly named C layer was inspected
with the same helper. Its output is retained as
`C_inventory_exploration.json`; it is not a separate table or proof
in the accepted counts. The shell command then attempted an rg source
search with an unescaped `{` in a pattern, and that search exited 2
with a regex parse error. The subsequent fixed-string source lookup
succeeded. This was an exploratory source-search error after the C
inventory had been written, not a failed mathematical checker run.
No pre-execution snapshot or per-command timestamp was captured for
that exploratory command, and none is fabricated here.

The exact symbolic bookkeeping does not evaluate a Grundy number.
Positive values come from the manuscript's complete mex reasoning
and the precise old/new contracts. No SG evaluator, recursive tree,
parameter sweep, old mathematical checker/certificate or CI was run.
No external message, merge, main change or branch publication is part
of this author package. The independent Reviewer and fresh Verifier
have their own separately sealed evidence.
