# Independent review: the six-left, two-right parent and its M45 interface

## Verdict and frozen scope

**APPROVE AS CONDITIONAL REDUCTIONS. No P0 or P1 finding.** This review does
not prove the target equality for `X_d(6,2)`, `X5(6,2)`, `L_d`, `H_d`, or the
parent M45 child. The explicit unresolved conditions in both drafts are
mathematically essential and remain unresolved.

The reviewed repository input is exactly
`5275716774783ba7434176e07e4f6d64d6062fac`. Before reading the handed-off
drafts, I recomputed their SHA-256 hashes and checked the repository HEAD.
The following byte objects are the approved mathematical texts:

| Draft | SHA-256 |
|---|---|
| `CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md` | `8c505c73dd2cd9f411cd2b1a5db2598c34bf90e7ed9644c077af7c83ca02bd8c` |
| `CRIM4_Q_SIX_LEFT_V2_INTERFACE_REDUCTION.md` | `8696f01d11c7a778e0d9bb2ee601af0cd52fd7c401a14a5fe3bf57d30c7adf4b` |

`source_manifest.json` and `input_sha256.txt` bind exact frozen copies of
these drafts and all nine fixed source files actually consulted. The
accepted sources were retrieved from the fixed git object and compared
byte-for-byte with the working tree. I read no author checker, author
JSON/result, or sibling review. The only old Python content interpreted
was the literal `DELTA` and `ACCEPTING` assignments via AST and
`ast.literal_eval`; that program was never imported or executed.

## Independent execution evidence

I wrote the new `static_core.py` and `check_parent_interface.py` from the
move rules and frozen prose. The checker parses the two actual Markdown
tables, constructs the complete one-step lists independently, compares
the full affine tuples, solves every child-pair equality over the entire
odd domain, checks the explicitly named replies, and verifies finite
automaton transition identities. It never evaluates a Grundy function.

Actual execution on 2026-11-30 returned **exit 0**. Evidence:

| Evidence | SHA-256 |
|---|---|
| `check_parent_interface.py` | `b2a8435371f4271eb9d0b868bf22f2e3f21fd1c66da28da72fc146caa67a2872` |
| `static_core.py` | `15e36ad2524a93052e0de72f591becf7021d54198da76c8ca8e2ca9090425125` |
| `parent_interface_raw.log` | `473b0da3aa605d3349ca3f8fb3e6b464ca384cb5244c5d8998f99893b88e060c` |

The command, interpreter, timestamp, actual exit code and hashes are
recorded in `parent_interface_execution_receipt.json`. The complete
observations are in `parent_interface_observations.json`; the raw output
contains every affine collision record and all DFA seeds, suffixes and
closed `EE` orbits. It is evidence of this new static review, not an old
certificate rerun.

## Parent reduction

For odd `d>=3`, the nine positive increments yield exactly nine
decrements, eight adjacent merges and one final deletion. The generated
18 tuples agree with every displayed row. All 153 pairwise affine
collision systems have no solution in the domain. This establishes
distinctness uniformly, including `d=3`, rather than by an endpoint
sample.

The five claimed replies are literal single moves:

| Parent child | Local reply | Accepted target |
|---|---|---|
| D2 | D1 followed by leading-zero trimming | `X_d(4,2)=2` |
| M56 | M56 | `X_(d+2)(4,2)=2` |
| M67 | M56 | `X_(d+2)(4,2)=2` |
| M78 | M78 | `X_(d+2)(6,0)=2` |
| M89 | Final deletion | `X_d(6,0)=2` |

Here the old four-left theorem applies at odd parameters `d>=3` and
`d+2>=5`; the fixed odd-boundary theorem applies at the same exact
ranges. No unproved smaller six-left, two-right instance is a target.

The two zero children are D1=`X_d(5,2)` and
Drop=`X_d(6,1)`, both with odd outer total seven and odd `d>=3`.
The final-decrement child is exactly
`S6 meld Y_d(1)=(1^6,d,1,0)`. `S6` satisfies the OAE definition,
and Old Theorem 3 applies at odd `d>=3` and odd `n=1`. This is a
specific terminal-zero lift, so no unrestricted positive-value
preservation is assumed.

The DFA table also agrees exactly: D1 ends in 14, Drop in 2;
D3/D5/M23/M45/M67 end in 12; the other eleven children end in 5.
For every affine word, the independently computed least-exponent seed
is fixed by `EE`. Only states 14 and 2 are accepting here. The
rejecting states are used solely for N status.

The eight exclusions are therefore D1, D2, D9, M56, M67, M78,
M89 and Drop. Zero and one are already present among the options, so
the exact remaining criterion is that

`D3,D4,D5,D6,D7,D8,M12,M23,M34,M45`

all avoid 2. The reduction proves the lower bound 2 and this
equivalence; it does not prove the no-two condition or the parent
equality. The text states this limitation correctly.

## L candidate and M45 interface

The displayed M45 child `U_d=(1,1,1,2,1,d,1,1)` really deletes its
last coordinate to `L_d=(1,1,1,2,1,d,1)`. This is a conditional
reply: no value of L is used as an established premise.

The L parent has seven positive coordinates, hence 14 operations.
The generated complete table matches all fourteen tuples in the
frozen draft. All 91 pairwise affine collision systems have no
solution over odd `d>=3`. In particular the D6 variable coordinate
is `d-1>=2` and remains positive at the least endpoint.

All fourteen final DFA states match the main table. I also compared
every entry of the separate prefix-state/offset/seed-state/suffix
table against newly calculated transitions. Every claimed seed is
indeed fixed by `EE`; the six accepting children are exactly
D3, D6, M23, M34, M45 and M56.

The two other exclusions have valid fixed inputs:

* M67 is `(1,1,1,2,1,c)` with even `c=d+1>=4`. Its D1 reply
  `(1,1,2,1,c)` is P; its M34 reply `(1,1,3,1,c)` has value 1
  by Evenrow Section 3, whose theorem covers all even `c>=0`;
  and its final deletion is `E_2=(1,1,1,2,1)=2` by Interface.
  All are literal moves. Thus M67 has actual 0,1,2 options and
  is at least 3.
* L's final-deletion child `(1,1,1,2,1,d)` deletes `d` to the
  same accepted `E_2=2`, so it avoids 2. Its exact value remains
  unspecified.

The six remaining no-two rows are therefore exactly D1, D2, D4,
D5, D7 and M12. A one-option can occur only in those six or in
the final-deletion row: the six P rows are zero and M67 is at
least 3. Because a zero option is already present, the displayed
conjunction is both necessary and sufficient for `G(L_d)=2`.
In particular, N status of D4=`X_d(5,1)` gives no value-one
conclusion. The draft does not make that inference.

## Failed H certificate and dependency check

Merging U's final pair reaches
`H_d=(1,1) meld W_d`, where `W_d=(1,2,1,d,2)` has accepted
value 2 for odd `d>=3`. The S2 prefix reply lemma requires
both W and its first-increment-plus-two companion to have the
same target value. The companion is exactly `(3,2,1,d,2)`.
Its fixed prefix reaches state 5, its least odd E-run reaches
8, `EE` fixes 8, and suffix `NEEN` ends in accepting state 2.
Consequently that companion has value zero, so the specific
sufficient hypothesis fails. This refutes the certificate; it
does not refute `G(H_d)=2`. The frozen text explicitly preserves
that distinction and assigns no exact value to H.

The new dependency graph contains only applications of fixed
Old/V2/Odd6/Interface/Evenrow/Terminal-two/S2 results, fresh DFA
zero classifications, and conditional reductions. A Kahn
topological elimination succeeds. No new target value or unproved
smaller parent is a premise. The already accepted proofs are
reused at their stated domains, not rerun or silently enlarged.

## Severity and publication boundary

No false mathematical claim or missing hypothesis was found in
these frozen reductions: **P0=0, P1=0**. The explicitly open
parent/L/H obligations are retained scope limits, not successful
theorems. Publication may identify these texts as independently
reviewed reductions, while preserving every unresolved condition.
Any later publication edits require separate byte/diff binding;
this completed mathematics should not be rerun for status changes.

No SG recursion or evaluation, game-tree expansion, parameter
sweep, old test/certificate execution or CI run was performed.
