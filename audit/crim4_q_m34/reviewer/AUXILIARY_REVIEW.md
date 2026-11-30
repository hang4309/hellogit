# Independent mathematical review — original M34 auxiliary supports

## Verdict and exact scope

**ACCEPT the frozen auxiliary mathematical manuscript, within the scope below.**
No P0 or P1 defect was found. This is the independent Reviewer's judgment,
not the author's self-check and not a fresh-context verifier judgment.

The reviewed manuscript is
`frozen/CRIM4_Q_M34_TERMINAL_SUPPORTS.md`, SHA-256
`4d3af4d27a7f18ecbb632c6c2f7a086b8b71aaf1418ff1814d097e94d971bd25`.
Its accepted input commit is
`9b1535a18da79a7b65d1c0bd6d3033e035957f87`.
The supplied hash was checked before reading the manuscript, and the
reviewer's frozen copy has exactly those bytes.

For every odd integer d>=3, the manuscript establishes precisely

| Name | Exact tuple | Accepted new conclusion |
|---|---|---|
| R | `(4,2,d,1,0)` | SG 1 |
| Z | `(1,1,2,2,d,1,0)` | SG 1 |
| U | `(1,3,1,1,d,0,1)` | SG 1 |
| V | `(1,0,2,1,1,d,1,0)` | SG 1 |
| T | `(1,2,2,d,1,0)` | SG different from 1; no exact value asserted |

It also excludes value one for exactly the three displayed children of
`L=(1,1,2,1,1,d,1,1)`, through the literal replies in Section 5 below.
This review does not establish a value for L, the candidate
`(1,2,1,1,d,1)`, the original parent, another unresolved original-parent
row, general Q exclusion, exact Q=3, or the staircase conclusion.

## 1. Independent procedure and actual execution

The reviewer first read the actual root HANDOFF, Q Section 26, the
original eighteen-child parent ledger, and relevant accepted contracts.
The inherited scope record and exact accepted-source copies are retained
as `INHERITED_SCOPE.md`, `ACCEPTED_SOURCE_MANIFEST.json`, and `accepted/`.
That preliminary record predates receipt of this manuscript: its
statement that no new manuscript had yet been read refers to that stage.
The additional accepted FirstLeftMerge source and its fixed-commit hash
are recorded in `AUXILIARY_ADDITIONAL_INPUT.json`.

The reviewer wrote two new files, `review_symbolic_core.py` and
`review_auxiliary.py`, without reading any author checker or author
machine output. Their source bytes were copied into the immutable
`runs/auxiliary_v1/source/` directory before execution. There was exactly
one mathematical checker execution in this auxiliary review. It returned
exit code 0 with empty stderr; there was no failed mathematical run and
no revision or rerun of these checker bytes.

The actual command, executable path, working directory, UTC start/end,
return code and source/output hashes are in
`runs/auxiliary_v1/execution.json`. Actual stdout and stderr are retained
verbatim as `stdout.txt` and `stderr.txt`. The full observed ledger is
`runs/auxiliary_v1/observations.json`, including every generated row,
profile, source call, reply and all 226 affine collision decisions.

The executed program constructs complete one-step ledgers for exactly
four named families, then checks only prescribed replies and three
prescribed application edges. It contains no SG evaluator, mex
calculator, recursive search, game-tree expansion, parameter sampler or
sweep. No older mathematical program, test, certificate or CI was run.
Only the literal DFA transition tuple and accepting set were extracted
from the accepted program using Python's AST literal parser; that file
was never imported or executed. The final mex reasoning is the written
mathematical argument in this report and manuscript.

A later standard-library JSON read summarized the already saved
observations for human inspection; it did not rebuild tables, rerun DFA
identities or recompute any game value.

Two source-navigation errors are disclosed rather than omitted. During
preliminary source discovery, a guessed middle-merge filename was absent,
as recorded in `INHERITED_SCOPE.md`. During the auxiliary readback,
`sed` on the guessed filename `CRIM4_Q_COMPOSITION_TRANSLATION.md`
returned exit code 2, "No such file or directory". A file inventory then
identified the actual accepted `CRIM4_COMPOSITION_GAME.md`, whose
Sections 1-2 were read. Neither event executed mathematical code or
supplied evidence for an acceptance claim.

## 2. Complete legal successors, normalization and collisions

The reviewer's generator directly implements the accepted composition
rules: decrement each positive coordinate once, merge each adjacent
pair, and delete the last coordinate. Only a first-coordinate decrement
trims the resulting leading zeros. It neither discards internal zeros
nor silently removes terminal zeros. Every coordinate and resulting
tuple is represented as an exact affine expression in d.

The independent legal-operation inventories agree exactly with the
manuscript, including operation grouping and the target of each move.

| Family | Raw legal operations | Distinct successors | P successors | Other successors with literal SG-1 reply | Collision pairs |
|---|---:|---:|---:|---:|---:|
| R | 9 | 8 | 8 | 0 | 28 |
| Z | 13 | 12 | 9 | 3 | 66 |
| U | 13 | 12 | 8 | 4 | 66 |
| V | 14 | 12 | 11 | 1 | 66 |
| Total | 49 | 44 | 36 | 8 | 226 |

The only operation coincidences are

| Family | Coincident labels | Common tuple |
|---|---|---|
| R | M45, drop | `(4,2,d,1)` |
| Z | M67, drop | `(1,1,2,2,d,1)` |
| U | M56, M67 | `(1,3,1,1,d,1)` |
| V | M12, M23 | `(1,2,1,1,d,1,0)` |
| V | M78, drop | `(1,0,2,1,1,d,1)` |

In V's D1 move the first decrement creates two leading zeros, and both
are removed. Its new first coordinate is 2. In contrast, the internal
zero in its other moves stays in place unless the displayed adjacent
merge removes it. U's zero contributes no decrement operation. All
other zero handling in the four tables agrees with the accepted rules.

For each of the 226 pairs of distinct displayed rows, the reviewer solved
the simultaneous coordinate equations exactly and intersected their
solution set with the odd integers d>=3. The actual ledger records 127
different-length exclusions, 92 inconsistent constant-coordinate
exclusions, three inconsistent affine-root exclusions and four unique
roots outside the domain. Each of the latter roots is d=0. Hence no
undisclosed collision occurs, including at d=3. Legal positivity and
leading-zero normalization do not change within this domain: the only
decremented variable coordinate is d-1>=2.

## 3. DFA identities establish the entire domain

For every one of the 44 distinct successors, the reviewer independently
formed the canonical boundary word from its exact tuple and split it
as `u E^(d+b) v`. The fixed prefix u, its state q, offset b, seed
exponent 3+b, seed state r, EE image, tail v and final state are all
preserved in the observations. Each row's tuple-derived data agree with
its cited Appendix A profile. All 17 profiles occur.

For each row, the actual finite identities are

`q = delta(0,u)`, `r = delta(q,E^(3+b))`,
`delta(r,EE) = r`, and `s = delta(r,v)`.

Writing arbitrary odd d>=3 as d=3+2k with k>=0 proves the displayed final
state for every parameter in the domain. The seed exponents are
2, 3, 4 or 5. This is a finite transition identity and its algebraic
iteration, not evidence from sampled parameter values.

Accepting states are exactly `{0,1,2,4,10,14,16}`. The 36 accepting rows
are P and therefore have value zero by the accepted complete DFA
theorem. The eight rejecting rows are used only as N labels; their
exclusion of value one comes from the separately checked replies below.
No positive SG value is inferred from a rejecting automaton state.

## 4. Literal replies, exact source calls, and mex

The eight non-P rows have these single legal moves. Reply indices are
local to the row's displayed child, not the original parent.

| Family and child label | Child tuple | Actual one-move reply | Exact SG-1 target |
|---|---|---|---|
| Z D1 | `(1,2,2,d,1,0)` | D1 and leading trim | `(2,2,d,1,0)` = OldB2 |
| Z D3 | `(1,1,1,2,d,1,0)` | D4 | `(1,1,1,1,d,1,0)` = OldS4 |
| Z M23 | `(1,3,2,d,1,0)` | M12 | `(4,2,d,1,0)` = R |
| U D1 | `(3,1,1,d,0,1)` | drop | `(3,1,1,d,0)` = OldH |
| U D7 | `(1,3,1,1,d,0,0)` | M12 | `(4,1,1,d,0,0)` = OldCor |
| U M12 | `(4,1,1,d,0,1)` | D6 | `(4,1,1,d,0,0)` = OldCor |
| U drop | `(1,3,1,1,d,0)` | D1 and leading trim | `(3,1,1,d,0)` = OldH |
| V M12=M23 | `(1,2,1,1,d,1,0)` | D2 | `(1,1,1,1,d,1,0)` = OldS4 |

The four accepted positive contracts were checked in the fixed source
text against these literal targets and their parameter ranges:

1. **OldB2:** FirstLeftMerge Section 2 equation (3) proves exactly
   `B2 meld(d,1,0)=1` for `B2=(2,2)` and odd d>=3. It is a theorem
   for that specified prefix, not arbitrary positive-value lifting.
2. **OldS4:** Old Theorem 3 applies to the exact OAE prefix `(1,1,1,1)`
   and suffix `Y_d(1)=(d,1,0)`. Independent geometry gives top rows
   and left column heights both `(4,3,2,1)`, whose odd-index entries
   are 4 and 2. The prefix is OAE, n=1 is odd, and d is unchanged.
3. **OldH:** SixLeftV2FirstMerge Section 7.2 explicitly proves
   `H_d=(3,1,1,d,0)` has value one for odd d>=3 by its nine-operation,
   eight-child all-P argument. No unresolved I or shifted-J value is
   imported from the surrounding failed-shortcut discussion.
4. **OldCor:** `(4,1,1,d,0,0)` has canonical length d+12, which is
   odd; the first coordinate 4 supplies initial EEE and the last
   two zero coordinates supply terminal NNN. These are exactly the
   hypotheses of Old Corollary 1.1.

The five source hashes in the manuscript's Appendix B match the fixed
accepted copies. The actual source calls are recorded in the saved
observations and bound in the seal manifest. No even-parameter positive
contract is used. In particular, no c>=4 theorem is applied to c=2.
All four old positive targets use the unchanged odd parameter d; at
d=3 they remain inside their original accepted domains. Shifted d-1,
d+1 and d+2 coordinates occur only in directly classified DFA rows.

The dependency order is accepted contracts, then R, then Z; U and V
use only accepted contracts. R has a nonempty all-zero option set and
therefore value one. For Z, U and V, every P option has value zero,
and every other option has a legal SG-1 reply. Such an option cannot
itself have value one. There is at least one zero option in each
complete table (for example Z D2, U D2 and V D1), and no option has
value one. Thus each mex is one. No induction on d, guessed positive
value, incomplete successor table or circular new dependency is needed.

For T, the actual D1 move with leading trim reaches accepted OldB2.
That directly gives `G(T)!=1`. Z's first-decrement child is T and uses
this exclusion. There is no claimed reverse move from T to the longer
Z tuple and no mutual dependence between the T exclusion and Z's proof.

## 5. Exact use at original M34 and remaining boundary

From `L=(1,1,2,1,1,d,1,1)`, the following two successive edges are
individually legal: first the indicated L move, then the indicated
reply from its child. They are not treated as one combined move.

| Local L move | Its child | One legal reply | Newly proved target |
|---|---|---|---|
| D2 | `(1,0,2,1,1,d,1,1)` | D8 | V |
| M23 | `(1,3,1,1,d,1,1)` | D6 | U |
| M45 | `(1,1,2,2,d,1,1)` | D7 | Z |

U is reached by decrementing the penultimate 1 of the M23 child.
It is not its final-coordinate decrement. The manuscript states this
index correctly. The three listed L children consequently avoid value
one, but no complete L successor ledger or L mex was evaluated here.

The unresolved main interface `(1,2,1,1,d,1)` still needs its own
complete proof. Acceptance of this auxiliary package cannot close
original M34 in the parent ledger. The fixed inherited parent scope
therefore remains twelve closed/six open for odd d>=5 and eleven
closed/seven open at d=3 until a separate valid main proof is accepted.

## 6. Role separation and artifact binding

Before sealing this judgment the reviewer read only the exact frozen
auxiliary mathematical manuscript, the listed accepted source texts,
own review artifacts, and scope/path/hash messages from the coordinator
and auxiliary author. No author checker, author execution output,
author machine ledger, other author-directory file, or fresh-verifier
report was accessed. The frozen mathematical manuscript contains its
asserted theorem, tables and counts, as necessarily reviewed, but no
embedded author execution log or independent-verification claim.

All new mathematical review code and observations in this report are
the reviewer's own. No proof fix or new support was authored by the
reviewer. No repository file was edited, no commit or publication was
performed, and no external service or mailbox was accessed. The
coordinator handles public-audit and publication gates separately.

`AUXILIARY_REVIEW_SEAL.json` binds this report, the frozen mathematical
input, accepted-source records and hashes, frozen checker sources,
actual execution record, stdout/stderr, and complete observations.
No post-seal mathematical rerun is needed for publication binding.
