# Original M45 exploration: stopped without a new theorem

Fixed accepted input: `b7084d4cd0c3bdc12126109f3278a7b51a7d896c` in
`/workspace/scratch/ed9e1de5dec9/open-math-research`.
Role: author exploration only. Original M45 is
`U_d=(1,1,1,2,1,d,1,1)`, for every odd integer d>=3.

The parent selected original D4 for the current research turn. This
exploration was stopped before any new positive-value proof was completed.
Nothing below closes M45 or any original-parent exclusion.

## Exact scope of the one actual execution

`inspect_named.py` constructs one-step move tables only for these three
explicitly named families:

| Name | Tuple | Raw operation count | P rows | N rows |
|---|---|---:|---:|---:|
| U / original M45 | `(1,1,1,2,1,d,1,1)` | 16 | 6 | 10 |
| L / proposed drop reply | `(1,1,1,2,1,d,1)` | 14 | 6 | 8 |
| C / proposed short support | `(1,1,2,1,d,1)` | 12 | 4 | 8 |

All coordinates of each displayed parent are positive, hence the raw
counts follow from n decrements, n-1 merges, and final deletion. The
script emits each raw operation without a collision-solving stage.
No fresh complete affine collision checker or positive mex checker was
written. The old accepted conditional L note already proves its fourteen
children distinct over the full domain; that old checker was not rerun.

Every P/N row is justified mechanically in the new script by the exact
finite seed at d=3 and a verified EE fixed-point identity, proving the
result for d=3+2k with arbitrary k>=0. This is not a parameter sweep.
It reads the accepted DFA assignments through AST literal extraction only;
it never imports or executes the old source. All raw profiles are in
`inspect_named.json`, and all printed states are in `run01/stdout.txt`.

There was precisely one mathematical execution, `run01`, exit 0. There
were no failed mathematical executions, fixes, or repeated runs. The
executed source snapshot, stdout, stderr and exit metadata are retained.
No SG evaluation, SG recursion, game-tree expansion, parameter sampling,
old test/certificate execution, or CI execution occurred.

## Current exact gap in the accepted L route

The accepted source
`research/CRIM4_Q_SIX_LEFT_V2_INTERFACE_REDUCTION.md`, Section 2, gives
the complete conditional reduction for L. Its P rows are
`D3,D6,M23,M34,M45,M56`. Its `M67` row has existing actual 0,1,2
witnesses, so is at least 3; its final-deletion row has an actual
SG-2 final-deletion reply. Those two rows avoid 2.

The unclosed no-two rows are exactly `D1,D2,D4,D5,D7,M12`, and a
value-one option must also be established. No value of L was proved in
this exploration. In particular, the old failed S2 terminal-two lift
remains a failed certificate: the shifted bare target is P and may not
be assigned 2.

## Narrow proposed C support, explicitly unproved

C is L's D1 child. The new one-step table has P rows
`D3,D4,D6,M56`. Four of its eight N rows already have valid old SG-1
replies:

| C child | Reply | Accepted SG-1 target |
|---|---|---|
| D1: `(1,2,1,d,1)` | D2 | `(1,1,1,d,1)`; three-left interface |
| M23: `(1,3,1,d,1)` | D4 | `(1,3,1,d-1,1)`; M34 J at even c=d-1>=2 |
| M34: `(1,1,3,d,1)` | D5 | `(1,1,3,d,0)`; five-left-zero M45 support |
| drop: `(1,1,2,1,d)` | D3 | `(1,1,1,1,d)`; four-left odd row |

These source matches were identified by reading accepted prose. No
independent review or separate mechanical reply checker was completed
for this exploratory report. The remaining C rows `D2,D5,M12,M45`
have no completed exclusion of 1 here. Their exact children are:

- `(1,0,2,1,d,1)`;
- `(1,1,2,1,d-1,1)`;
- `(2,2,1,d,1)`;
- `(1,1,2,d+1,1)`.

Consequently neither `G(C_d)=1` nor `G(L_d)=2` nor `G(U_d)!=2`
is asserted. Merely proving C=1 would still leave the other L
no-two obligations; it is not a complete M45 reduction by itself.

No speculative successor or suffix-preservation value was promoted into
a theorem, and no current proof from another author directory was read.
