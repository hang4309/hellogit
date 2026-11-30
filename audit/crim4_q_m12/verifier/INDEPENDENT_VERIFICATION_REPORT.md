# Independent fresh-context verification of the M12 support manuscripts

## Verdict and severity

**Accept the two frozen manuscripts for their exact stated mathematical scope, relative to the accepted source premises at commit `e3bf7bd655826ed87601ad3cf81e2b456bc33f2b`.** No P0 or P1 defect was detected. No P2 manuscript correction is requested.

This judgment combines an independent reading of the mathematical arguments with an independently written and actually executed symbolic checker. It is not an endorsement of an author's self-test. No author checker, other review role's evidence, or archived review program was read or executed. No repair to either candidate manuscript was drafted.

The accepted conclusions are:

\[
G(2,1,2,c)=G(2,1,1,2,c)=G(2,1,0,1,1,c)=1
\quad(c\ge0\text{ even});
\]

\[
G(W_d)=1,\quad W_d=(2,1,1,1,1,d),\qquad d\ge3\text{ odd};
\]

\[
G(T_d)\ne1,\quad T_d=(2,1,1,1,1,d,1),\qquad
G(L_d)=1,\quad L_d=(2,1,1,1,1,d,1,1),
\]

for every odd `d >= 3`. The last equality uses the already accepted first-merge equivalence. Thus the original M12 child of `X_d(6,2)` avoids SG 2 on that full odd domain, including `d = 3`. The even-support manuscript also correctly gives `G(2,1,1,2,d) != 1` for odd `d >= 3`.

No exact value of `T_d`, no exact value of `X_d(6,2)`, no D7 result at `d = 3`, and no general Q or staircase conclusion is accepted from these manuscripts. These are limits of the proved scope, not claims that the corresponding statements are false.

## Frozen objects

Both SHA256 values were verified before the respective manuscript contents were read. The executed checker repeats these hash checks before decoding either manuscript.

| Frozen manuscript | SHA256 |
|---|---|
| `m12_author/CRIM4_Q_SIX_LEFT_M12_ODD_SUPPORT.md` | `888f2966b824ba75629cf66b0891e5b708a7f8407c1066cfff0d95af8ab8c6d7` |
| `m12_c_author/CRIM4_Q_M12_EVEN_TERMINAL_SUPPORT.md` | `6047b19b2715336034040bc99fff6516266c0dcef9e43e03f6d9119320d025c3` |

All accepted mathematical sources used by the checker were fetched as `git show e3bf7bd655826ed87601ad3cf81e2b456bc33f2b:research/<path>`. The moving checkout was not used as the mathematical reference. The hash bindings, including the composition rules, DFA data, all positive source statements, original parent ledger, and prior central closure, are preserved in `symbolic_evidence.json` and the raw output. Every source hash supplied by the odd manuscript matched.

## Independent mechanical method

The new program is `verify_m12.py`. It accepts `--repo`, `--odd-manuscript`, `--even-manuscript`, and `--evidence`; the exact executed argument vector is preserved in `run_01.command.json`.

The only complete one-step lists generated are the five new named proof parents: `M0`, `M_even`, `C_even`, `A_even`, and `W_odd`. The implementation derives legal positive decrements, adjacent merges, and final deletion from the composition rules. It trims leading zeros only. It parses the manuscript table tuples and compares every listed operation and image with the independent generated result.

For an even positive parameter it uses the affine symbol `c = 2 + 2h`; for the odd parameter it uses `d = 3 + 2h`, with arbitrary integer `h >= 0`. Pairwise tuple equality is solved coordinate by coordinate using rational affine equations. There is no list of sampled parameter values. Legality is established from the minimum affine coordinate and no parameter-dependent branch is hidden.

The old automaton file is not imported or executed. Only its `TRANSITIONS` literal and the literal argument of its `ACCEPTING = frozenset(...)` assignment are interpreted. Each variable block is proved using a finite initial exponent and an exact `EE` fixed point. The final state, prefix state, minimum exponent, fixed-point state, and P membership are recorded for every generated operation.

The program checks ten named replies that discharge non-P children, three induction boundary identities, the literal odd-J reply, `T_d -> W_d`, and the original parent's `M12 -> L_d`. It checks source-domain inclusions and exact source text bindings. The positive source theorems are reused as accepted premises; those old proofs are not recomputed.

No SG evaluator, SG recursion, game-tree expansion, parameter sweep, old test or certificate execution, or CI run is present in this verification.

## Observed complete one-step coverage

| Parent | Domain | Raw operations | Distinct children | P children | Only duplicate pair |
|---|---|---:|---:|---:|---|
| `M0 = (2,1,2,0)` | fixed position | 7 | 6 | 6 | `M34 = drop` |
| `M_c = (2,1,2,c)` | even `c >= 2` | 8 | 8 | 7 | none |
| `C_c = (2,1,1,2,c)` | even `c >= 2` | 10 | 10 | 8 | none |
| `A_c = (2,1,0,1,1,c)` | even `c >= 2` | 11 | 10 | 8 | `M23 = M34` |
| `W_d = (2,1,1,1,1,d)` | odd `d >= 3` | 12 | 12 | 6 | none |

The run solved **215 pairwise affine comparisons**: 21, 28, 45, 55, and 66 respectively. There were no isolated parameter collisions and no additional all-parameter duplicates. The full domains include the endpoints `c = 2` and `d = 3`.

The fixed base `M0` has all six distinct children in accepting DFA state 2. This is a complete new base proof: its nonempty option-value set is exactly `{0}`, hence its mex is 1. The old bases `C0` and `A0` are reused by exact identity, rather than replacing their retained final zeros by shortened tuples.

## DFA identities and positive-value exclusions

The accepted state set is `{0,1,2,4,10,14,16}`, with initial state 0. All manuscript state labels checked successfully.

For the even M/C/A tables, each variable P row ends at state 2. The exceptional C/A first-decrement row has prefix state 12, fixed under `EE`, and final state 9. Each even induction predecessor has prefix state 2, odd minimum exponent 1, state 4 fixed under `EE`, and final state 8. The A `M56` row starts its variable block at state 8, uses minimum exponent 3, reaches state 5 fixed under `EE`, and then state 2 after `N`.

For W, the observed all-parameter identities are:

| W operation(s) | Prefix | Minimum E exponent | State fixed by EE | Final state |
|---|---:|---:|---:|---:|
| D1 | 3 | 3 | 11 | 14 |
| D2, D4, M34 | 8 | 3 | 5 | 2 |
| D3, D5, M12, M23, M45 | 2 | 3 | 4 | 8 |
| D6 | 5 | 2 | 5 | 2 |
| M56 | 5 | 4 | 5 | 2 |

The W final deletion is the fixed tuple `(2,1,1,1,1)` and has state 5. Its exclusion of 1 comes from the accepted lower bound at least 3, not from rejection by the DFA.

The ten required literal replies are exactly:

| Table and child | Legal response | Established SG-1 target |
|---|---|---|
| M_even D4 | local D4 | `M_(c-2)` |
| C_even D1 | local M12 | `M_c` |
| C_even D5 | local D5 | `C_(c-2)` |
| A_even D1 | local M12 | fixed `V_c = (2,0,1,1,c)` |
| A_even D6 | local D6 | `A_(c-2)` |
| W_odd D3 | local D6 | `A_(d-1)` |
| W_odd D5 | local D6 | fixed `Gcal_(d-1) = (2,1,1,1,0,d-1)` |
| W_odd M12 | local D5 | fixed `R_(d-1) = (3,1,1,1,d-1)` |
| W_odd M23 | local D4 | fixed `Ycal_d = (2,2,1,0,d)` |
| W_odd M45 | local D5 | `C_(d-1)` |

Each listed response changes exactly the indicated coordinate or adjacent pair. Each decrement has a positive coordinate throughout its full domain. None uses a move on two unrelated coordinates, an unproved odd value, or an out-of-domain theorem.

## Source identities, induction bases, and dependency direction

The accepted even-base note's helper **D**, `(2,1,1,2,0)`, is precisely this new note's `C0`; its helper **A**, `(2,1,0,1,1,0)`, is precisely the new `A0`. Its equation (2) supplies both values 1. The old helper letter C denotes a different tuple, and the candidate does not confuse them.

For each of M, C, and A, the new induction proceeds in steps of two from the actual zero-parameter tuple. The first predecessor reply at `c = 2` retains its final zero and reaches respectively:

\[
(2,1,2,0),\qquad (2,1,1,2,0),\qquad (2,1,0,1,1,0).
\]

These boundary checks are exact identities, not numerical SG tests. The induction rank `c/2` decreases by one; no value of an odd predecessor is assigned. The predecessor's actual SG-1 option alone excludes it from SG 1.

The old even-row equation (2) gives the precise V and R tuples on all even `c >= 0`. The old G-response even half gives the precise Gcal tuple on the same even domain. The middle-one support gives the exact Ycal tuple for odd `d >= 3`. In the new W proof, all even substitutions are `c = d-1 >= 2`, while Ycal keeps the original odd `d >= 3`.

The old terminal obstruction's Section 4 supplies the required bound on `P0 = (2,1,1,1,1)`. The accepted first-merge equation (1) uses exactly the present L and T tuples on odd `d >= 3`. Its logical equivalence is proved without the optional premise `I_d = 1`; the new proof does not use that premise.

The new dependency order is acyclic after the explicitly decreasing induction steps are separated:

1. Accepted old premises and the independent new M0 calculation.
2. M_even; independently A_even using the fixed A0 and V_even.
3. C_even using fixed C0 and the completed M_even theorem.
4. W_odd using completed A_even/C_even and accepted Gcal/R/Ycal/P0 inputs.
5. The actual final deletion `T_d -> W_d`.
6. The accepted L/T equivalence and the identification of L as the original M12 child.

Reading the old base, even-row, G-even, middle-support, and first-merge arguments revealed no dependency on the new W equality. The accepted source declarations are consistent with this order. No parent equality is used as an input.

## Mex reasoning and final original-parent ledger

For each new complete mex, every child is either P, has a literal SG-1 option, or is the fixed W-drop position with SG at least 3. A child with an option of SG 1 cannot itself have SG 1. Therefore each table omits 1 and includes 0, which proves mex 1. No positive SG value is inferred from any rejecting DFA state.

The literal final deletion of T reaches W. Thus T avoids 1. The accepted iff then gives L = 1. Merging the first two ones of the original parent `X_d(6,2) = (1^6,d,1,1)` produces exactly L, so the original parent M12 child is now excluded from SG 2.

The accepted original ledger has eight closed labels:

`D1, D2, D9, M56, M67, M78, M89, final deletion`.

The already accepted central closure adds D7 only for odd `d >= 5`; its substituted even parameter is `d-1 >= 4`. Adding this new M12 result gives:

| Original parent domain | Closed count | Exact remaining no-two obligations |
|---|---:|---|
| odd `d >= 5`, including selected `d = 5` | 10 | `D3, D4, D5, D6, D8, M23, M34, M45` |
| `d = 3` | 9 | `D3, D4, D5, D6, D7, D8, M23, M34, M45` |

At `d = 3`, the central substitution gives `c = 2`, outside the accepted `c >= 4` central theorem. The candidate states this limitation correctly. The W and M12 results themselves do include `d = 3`.

## Actual execution and evidence

The independent run occurred at `2026-11-30T09:37:17.350227+00:00` and finished at `2026-11-30T09:37:17.435091+00:00`.

- Checker: `verify_m12.py`.
- Exact executed arguments: `run_01.command.json`.
- Full raw standard output: `run_01.stdout.txt`.
- Full raw standard error: `run_01.stderr.txt`, empty.
- Actual checker exit code: `run_01.exit_code.txt`, **0**.
- Execution receipt: `run_01.receipt.json`.
- Structured observed identities and source bindings: `symbolic_evidence.json`.

The executed checker SHA256 is `d4d6ba37ec7eaf7c392ebec9d676f3692ea501a47f87e7f37625b295c1964f87`.
The raw stdout SHA256 is `f62767c668440ba45eb2d9c97081cde02b51dcd5cf21847835841330ef11e251`.
The empty stderr SHA256 is `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

There were no failed checker runs and no manuscript changes during verification. `SHA256SUMS.txt` seals this report and the execution artifacts.

This is independent mathematical and symbolic verification relative to the accepted source theorem boundary. It is not Lean kernel certification, human certification, or a new proof of the accepted DFA's global correctness.
