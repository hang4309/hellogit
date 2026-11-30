# Independent review of the V-star / Delta obstruction

## Verdict and binding

**APPROVE the stated short theorem and failed-certificate scope.**
The frozen draft is `CRIM4_Q_SIX_LEFT_V2_ZERO_REPLY_OBSTRUCTION.md`,
SHA-256 `4eb8d10a9c5c063d340acbc156072cd59254ad3680afbe87b48f1d0a622f5310`.
The accepted-source checkpoint is
`5275716774783ba7434176e07e4f6d64d6062fac`; its four actual inputs are
bound by `delta_source_manifest.json`. I verified the handed-off hash
before reading the draft, and did not consult any author program/result
or sibling review.

The result is exactly

`G(2,0,1,1,d,0)=1` and `G(1,1,0,1,1,d,0)!=1`, for odd d>=3.

It gives no exact value for the latter tuple, E5, its D3 child,
or the original six-left/two-right parent.

## Independent code and actual execution

`check_delta.py` was newly written and actually returned **exit 0**.
It constructs only the two named one-step inventories, checks all
111 child-pair affine collision systems, evaluates finite DFA
orbits, verifies protected-end length identities, and checks the
four explicit single-move identities. It contains no SG evaluator
or recursive traversal.

| Artifact | SHA-256 |
|---|---|
| `check_delta.py` | `7e5bd2631df61f89240baec48b94a22b5a57b5ad0d011cfa5e9b617dbfca2d95` |
| `static_core.py` | `15e36ad2524a93052e0de72f591becf7021d54198da76c8ca8e2ca9090425125` |
| `delta_raw.log` | `fe7a15eb2bc821fe0478a1b08bb80269a184375db413dff5fe21de4bff0302cf` |

The complete command/exit receipt and observations are
`delta_execution_receipt.json` and `delta_observations.json`.

## Complete V-star mex

The V-star parent has four positive increments, five adjacent
pairs, and one final deletion: exactly ten raw operations and
eight distinct children. The only collision groups are
`M12=M23` and `M56=Drop`. There are no isolated endpoint
collisions over odd d>=3.

The actual draft table equals the newly generated table.
Six distinct protected children retain EE/NN and have even
canonical length d+9. All six are P; there is no canonical
trimming that would invalidate the length assertion.

The initial-decrement child's prefix `(1,0,1,1)` reaches state
5; the least E^3 run reaches 8, further EE fixes 8, and the
literal remaining suffix NN ends in accepting state 2. This
proves its P classification for the entire odd domain.

The sole remaining child class is `(2,0,1,1,d)`. Its local
last-coordinate decrement reaches `(2,0,1,1,d-1)`, value one
by accepted Evenrow equation (2). The substitution is even
`c=d-1>=2`, within the source domain `c>=0`. At d=3 the
target is precisely the permitted c=2 value. Thus that child
cannot be one. Seven distinct children are zero, the eighth
avoids one, and the complete mex is one.

## Delta inventory and failed reply

Delta has twelve raw operations and ten distinct children.
The only repeated groups are `M23=M34` and `M67=Drop`.
The separate complete inventory is checked for all affine
collisions, but no extra Delta-child value is used in the proof.

Delta's M12 move reaches V-star exactly, so Delta is not one.
The E5 D3 child is exactly `(1,1,0,1,1,d,1)`, and its final
decrement reaches Delta. Therefore that particular decrement
is unavailable as a value-one reply. It does not establish
that the D3 child itself is one, that E5 is not one, or any
exact positive value for Delta. The draft states the limitation
correctly.

The dependency order is accepted even V row, new complete
V-star mex, Delta exclusion, then failed-certificate conclusion.
It has no dependence on the central reduction or any unproved
E5/parent value. **P0=0, P1=0, P2=0** for this draft.

No parameter sweep, SG computation, game-tree expansion,
old program/test execution or CI run was performed. This
completed mathematics is frozen for later byte/diff-only
publication checking.
