# Independent review of the frozen O-D6 terminal obstruction

## Verdict

**Approve the mathematical claims actually stated in this frozen draft.**
No P0 or P1 defect was found. The accepted new conclusions, relative to
the pinned accepted game rules, P/N theorem and old positive contracts,
are:

- `G(2,0,0,0,d+1)=2` for odd `d>=3`.
- `G(3,0,0,0,d-1,0)=1` for odd `d>=3`, including even coordinate `d-1=2`.
- `G(3,0,0,0,d,1)=1` for odd `d>=3`.
- `G(1,2,0,0,0,d,1)=2` for every positive odd `d`, with an actual `d=1` base.
- `G(1,1,1,0,0,0,d,1)!=2` for odd `d>=3`.

**This review does not accept `G(U^{O6}_d)!=2`, `G(O_d)=2`, original
D4, the original parent, general Q, or the staircase conjecture.** The
terminal K obstruction removes zero obligations from O's eight remaining
noncentral exclusions at the pinned commit.

The only P2 item is an acknowledged scope limitation: the local U-D6
exclusion is not settled. It is already stated accurately in Sections 7
and 9 and does not block publication as a terminal-candidate obstruction.
It must remain distinct from closing the original local D6 obligation.

## Frozen inputs and role boundary

Repository HEAD was observed as
`72d33fcc7e748547fafff40c010b604be76cd7a2`.
The draft was hash-verified before its content was read:

`55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c`

Reviewed file:
`draft_od6/CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md`.
All six listed accepted source files were independently compared
byte-for-byte with `git show 72d33fcc...:<path>`, and their SHA-256 values
matched the draft's table. The full records appear in
`independent_observations.json`.

This reviewer did not read or execute `author_check.py` or
`author_observations.json`. The code in `independent_review.py` was
written independently from the game rules and the frozen manuscript.
Only the literal `TRANSITIONS` and `ACCEPTING` AST data were extracted
from the old automaton file; that file was neither imported nor executed.

No SG evaluator, recursive tree, parameter sweep, old mathematical
checker, certificate program, or CI was run. The fixed `d=1` base and
`d=3` induction endpoint are proof obligations, not SG samples. No
repository, draft, or remote file was modified. No replacement draft was
written.

A separate read-only contract subreview checked the six positive
imports and their dependency domains. Its note was hash-verified before
being incorporated into this report.

## Independent execution: complete one-layer tables

Execution command:

```sh
python /workspace/scratch/41e6a1a96562/reviewer_od6/independent_review.py
```

Observed exit code: **0**. It produced the full coordinate, move-label,
DFA-profile, collision-equation, reply and base observations, rather than
only a success marker.

| Family | Raw legal operations | Distinct successor rows | All pair comparisons |
|---|---:|---:|---:|
| A | 7 | 4 | 6 |
| E | 8 | 4 | 6 |
| B | 9 | 6 | 15 |
| M | 11 | 8 | 28 |
| K | 13 | 10 | 45 |
| U | 15 | 12 | 66 |
| Total | **63** | **44** | **166** |

For each source, a separate legal-move generator enumerated every
positive-coordinate decrement, every adjacent merge and drop. It retained
internal and trailing zeros and trimmed only leading zeros. The generated
operation-label set agreed exactly with the manuscript. Every operation's
literal resulting tuple agreed, and the equal-tuple grouping agreed
exactly with the printed merge/drop groups.

For every pair of different displayed rows, equality of lengths and all
affine coordinates was solved simultaneously over the rationals, then
intersected with odd integers `d>=3`. Every intersection was empty.
This is whole-domain algebra, not a table of sampled parameters.

The only consistent candidates from variable equations were outside the
domain: A's variable-merge/drop pair at `d=-1`, E's last two rows at
`d=1`, and the shifted-merge pairs in B/M/K/U at `d=0`. Other pairs
fail by tuple length, unequal constant coordinates, or inconsistent
coordinate equations. Consequently no extra `d=3` collision is hidden.

## DFA proof rather than positive-value inference

The independent canonical word constructor used
`E^(c1) N ... E^(cr) N`. Each variable row was split at its one affine
coordinate into `u E^(d+b) v`. For all **43** variable rows, the code
independently computed and checked:

1. `q=delta(0,u)`;
2. `r=delta(q,E^(3+b))`;
3. `delta(r,EE)=r`;
4. `s=delta(r,v)`.

All fields, including the words, agreed with Section 8. These identities
prove the states at `d=3+2k` for every integer `k>=0`. A's one constant
drop word `EENNNN` was evaluated literally and ended in state 2.

The smallest seed is explicitly E's D5 row: `3+b=1`, because its
variable coordinate is `d-2`. Its prefix is `EEENNNN`, with `q=5`,
`r=8`, `delta(8,EE)=8`, and suffix `NN` ending in state 2. Thus the
support used when `d-1=2` has its boundary proof; it does not borrow a
theorem requiring an even coordinate at least four.

Only accepting states supplied exact nimber zero. Rejecting states
were never converted into one or two. Positive values entered the
argument only through accepted positive contracts or the new symbolic
support proofs below.

## Positive proof and literal reply review

### A, E and B

A has exact option-value set `{0,1}`: D5 is Jold at the same odd
`d>=3`, and its other three distinct rows are P. Thus `A=2`.

All four E rows are P, including the `d=3` endpoint just described.
Thus its option-value set is `{0}`, giving `E=1`.

B has four P rows. Its D5 child makes one legal D6 move to E; its
drop child makes one legal D1 move to Jold. Both targets are already
proved one, so both source children avoid one. A zero occurs and every
child avoids one; hence `B=1`. This proof does not invoke M, U, O,
or an assumed B base.

### Actual M1 base and induction

The actual base is

`M1=(1,2,0,0,0,1,1)`.

Its independently generated word is `ENEENNNNENEN`. Reversing it and
exchanging E with N gives exactly `ENENEEEENNEN`, the canonical word
of `(1,1,4,0,1)`.

A second finite check used the partition itself. M1 has bottom-to-top
row lengths `(1,3,3,3,3,4,5)` and column heights
`(7,6,6,2,1)`. The conjugate's bottom-to-top row lengths are
`(1,2,6,6,7)`, giving increments `(1,1,4,0,1)` again. Ferrers
transpose exchanges row deletion and column deletion, so it preserves
the entire game and its SG value. The accepted S2 theorem at
`c=4,q=0` therefore gives the actual `M1=2`.

For `d>=3`, M has two P rows and the one-valued B child at M12.
The other five distinct children each have the claimed literal
single-step SG-2 reply:

| M child | Reply | Target contract |
|---|---|---|
| D2 | D1, with leading trim | F3 at `d` |
| D6 | D6 | `M_(d-2)` |
| D7 | D1, with leading trim | Kold at `d` |
| M23/M34/M45/M56 | D1, with leading trim | Dold at `d` |
| M67 | D1, with leading trim | A at `d` |

In the induction row, the sixth coordinate is `d-1>=2`, so the
reply is legal. Writing `d=2n+1`, its target has rank `n-1` and the
rank drops exactly one. At `d=3`, the target is precisely the proved
M1; no hypothetical central-zero base or out-of-domain positive lemma
is substituted. A and B were established before this induction and do
not depend on M. These facts establish the full mex-two argument on
every positive odd d.

### K obstruction and U scope

The decisive edge was verified literally:

`K=(1,1,1,0,0,0,d,1) --M23--> (1,2,0,0,0,d,1)=M`.

It preserves all three following zeros. Since `M=2`, K cannot equal
two. K's two other diagnostic replies in the manuscript were also
verified, but their conclusions are not needed for this obstruction.
The same M23 identity at `d=1` reaches the actual M1 and supports the
optional statement about that proposed K1 anchor.

The independent script checked **12 literal edges**: nine secondary
support/diagnostic replies, the decisive K-to-M edge, the U-to-K terminal
edge, and the O-to-U local-D6 identification. The full edge records are
in the observations. This count deliberately includes the last two
source-identification edges beyond the draft's ten reply checks.

U's five P successor groups are exactly D7, D9, M23,
M34/M45/M56/M67, and M89. Its drop child K now avoids two. The six
remaining non-P rows with unassigned exact values are exactly
**D1, D2, D3, D8, M12, M78**. A direct value-two reply, if available,
must be in this list. No value-one witness for U is established by this
manuscript, and `U -> K -> M` is a two-edge path. M is not a
one-move option of U on that path. The draft preserves these limits.

## Exact imported domains

| Contract | Accepted domain | Actual use |
|---|---|---|
| Jold, Cgap Section 2 (5) | Every positive odd t | `t=d>=3` |
| Lold, Cgap Section 3 (6) | Every positive odd t | `t=d>=3` |
| Kold, Cgap Section 4 (7) | Odd `t>=3` | `t=d>=3` |
| F3, U1 Section 4 (4), odd half | Every positive odd t | `t=d>=3` |
| Dold, Second-zero-last-reply Section 2 (2) | Odd `t>=3` | `t=d>=3` |
| S2 F, Two-left-ones Section 3 (3.1) | Even `c>=4`, integer `q>=0` | Exactly `c=4,q=0` |

All source-to-call mappings are valid. In particular Kold and Dold
were not used at one; S2 was not used at `c=2`; the support A was
not silently substituted at `d-1=2`. The independent source-domain
note also inspected the old dependency boundaries and found no
dependency back to the new A/E/B/M families.

## Severity classification

| Severity | Finding | Disposition |
|---|---|---|
| P0 | None. No stated mathematical claim was made false by independent reconstruction. | No redraft required by this review. |
| P1 | None. No missing legal move, boundary collision, period identity, reply, base, rank condition, or positive-contract domain was found. | No blocking correction. |
| P2 | Local U-D6 and the larger positive-mex obligations remain unresolved; old positive theorems retain their exact domains. | Already acknowledged. Accept only the five stated conclusions and the complete one-step ledger. |

This is an independent review judgment on the frozen manuscript, not
a fresh-context implementation-verifier verdict and not Lean formalization.

## Evidence files and hashes

| Evidence | SHA-256 |
|---|---|
| `independent_review.py` | `2f5b8ad8cb636a25087f1a9f1184fb2ec1660ff7c4e7b7fafc2d44e912550d47` |
| `independent_observations.json` | `07195964ec7c2f1e44239a856c130ceee3b016076a7f0dc31d3961742c1ce0bf` |
| `contract_domains.md` | `fea843494dde43e18c2771ca261e0ebf94a8daeeb8b9121d035bd2bb333fb16a` |

All evidence is under
`/workspace/scratch/41e6a1a96562/reviewer_od6/`.

## Portable I/O revision and recorded rerun

The final script accepts explicit repository, manuscript and output-directory arguments; companion arguments are available where needed. Only I/O location handling was changed. All 45 assertion ASTs and all 18 function definitions are identical to the pre-portability script. The exact diff and comparison records are retained.

The script was then actually executed with every required path supplied explicitly. Its real return code is 0. Its new observations are byte-for-byte identical to the pre-portability observations, so the mathematical records and their hashes above remain unchanged. The exact argv, timestamps and hashes are in `portable_runs/terminal/execution.json`; the unedited captured streams and exit code are `stdout.txt`, `stderr.txt` and `exit_code.txt` in the same directory.

The pre-portability script and report bytes remain under `historical_before_portable/` with their original hashes. `PORTABILITY.md` documents use from another filesystem location. The fixed accepted-source commit requirement remains unchanged. This report grades only its named frozen manuscript; the later even-K review records the combined frontier after the two genuine O exclusions.
