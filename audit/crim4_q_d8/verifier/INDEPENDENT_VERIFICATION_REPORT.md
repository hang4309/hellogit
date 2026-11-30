# Independent mathematical verification: the D8 child

## 1. Sealed decision and exact scope

**Decision: approve the two frozen manuscripts for their stated scopes and approve their combined consequence**

\[
G(1^6,d,0,1)=1 \qquad\text{for every odd }d\ge3.
\]

The combination is by two separate arguments: the main manuscript proves the infinite range of odd `d>=5`; the endpoint manuscript proves the missing fixed reply at `d=3`. The main manuscript's restriction remains intact. The accepted theorem with hypothesis `c>=4` has not been used at `c=2`.

No P0, P1, or P2 mathematical finding was found in these frozen claims. This is an independent mathematical and symbolic-transcription judgment, conditional on the explicitly fixed accepted source results. It does not certify every theorem in the repository anew.

The result concerns only the original parent's D8 child `K_d=(1^6,d,0,1)`. The original parent `X_3(6,2)` has a different D7 child `(1^6,2,1,1)`. That child, any other unresolved parent obligation, the parent equality, and full Q remain outside this approval.

The judgment was reached before opening any publication candidate, another reviewer's report, or the authors' checker/output files. The main manuscript includes its own quoted author-run claims; those claims were treated as assertions to check, not as verification evidence.

## 2. Frozen input binding

Every handed-off manuscript was hashed before its contents were inspected. All accepted source files were obtained by local `git show` at the exact commit

`b0d32b10887aee19d98c3dde1443591f208e63d5`.

Their bytes were hashed and matched against the manuscripts' source digests before the relevant proofs were inspected. The independent copies and binding metadata are retained beside this report.

| Frozen manuscript | Verified SHA-256 |
|---|---|
| Main D8 proof | `222c8d15b0ed5e384326cbeaab5f3dbd5561242b6830fd778c5e561f5864b2a1` |
| Separate d=3 endpoint | `5533bd729bd95ab99fbf0ab51463e54c0d11ab828ae9c7eef45157040ae0c4a4` |

| Accepted source under `research/` | Verified SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| `CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md` | `94e6abc2f8eb45f484538650b0eaca199c52bd30a403733b144112be6e479a8d` |
| `CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md` | `6c67668167c390e86075a00db03baf96cb8e2870e65e71e51b4d558eaa7f70b3` |
| `CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md` | `38c0d987aff092898520b51396e249a9350781ab3c3d5d10ca88ee59d6a7babc` |
| `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| `CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md` | `ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |

Only literal transition data and the literal argument of the accepting-state `frozenset` expression were extracted from the old Python file, using AST parsing. No old program, function, test, certificate, or CI job was imported or executed.

## 3. Exact accepted hypotheses checked

The source statements used by the new positive-value arguments are explicit and sufficient:

| Use | Exact accepted premise and checked instantiation |
|---|---|
| Legal operations | Composition Game Sections 1–2: every positive-coordinate decrement, every adjacent merge, and final deletion; trim all leading zeros after decrement; retain interior and trailing zeros. |
| P/N | The fixed 17-state DFA, with accepting set `{0,1,2,4,10,14,16}`. Its E/N column order agrees with Old Lemma 1's displayed transition table. |
| Protected ends | Old Lemma 1 gives P for initial EE, final NN, even canonical length. Old Corollary 1.1 gives value one for initial EEE, final NNN, odd canonical length. Each direct new application satisfies those exact conditions. |
| Accepted J3/J4 | FirstMerge Section 3.1 equation (5) proves `(2,1,1,1,d,0,0)` and `(2,1,1,1,1,d,0,0)` have value one for odd `d>=3`. Those proofs are independent of the unresolved K target. |
| Accepted five-left Z | FiveLeftZero equation (1) proves `(1^5,d,0)` has value one for odd `d>=3`. Its only self-reference is its accepted induction by decreasing odd `d` by two; it does not use the present K result or a hypothetical even-interface equality. |
| Main even reply | CentralR2 Section 2.1 equation (3) requires an OAE prefix and even `c>=4`. The main use has `S6`, word `(ENEN)^3`, and `c=d-1>=4`. |
| Endpoint PL | The same CentralR2 statement is used at actual `c=4`, prefix `S4` with word `(ENEN)^2`. The theorem is stated for every OAE prefix; this is within its domain. |
| Endpoint PM | TwoLeft Section 1 states an exact S2 all-P suffix lift. Both `W=(3,1,2,0,0)` and `W+2=(5,1,2,0,0)` have only P options, all still EE-initial. Its four legal prefix replies include the interface merge. |
| Endpoint terminal witness | Old Lemma 2 applies to `(3,1^5,0)` with odd spike 3 and odd tail length 5. |
| Endpoint accepted short witnesses | FourLeftBaseClosure Sections 2.1, 2.2, and 4 establish exactly `T2=(3,0,1,1)`, `TR=(3,0,3,1)`, and `T4=(3,0,1^4)` with value one. These are available fixed premises, independent of the new endpoint. |

No rejecting DFA state was used to assign an exact positive nimber. All positive values arise from an accepted positive theorem with checked hypotheses or from the new complete move-and-reply proof.

## 4. Main proof: complete symbolic ledgers and full domains

The independent checker regenerated the legal move list for every named parent directly from the game definition. It compared every operation label and every affine tuple to the frozen table. Each operation occurs exactly once, repeated operations agree literally with their grouped child, and no extra operation was omitted.

| Main family | Raw operations | Distinct children | P children | Checked non-P replies |
|---|---:|---:|---:|---:|
| J1 | 8 | 6 | 6 | 0 |
| J0 | 6 | 4 | 3 | 1 |
| J2 | 10 | 8 | 7 | 1 |
| R0 | 7 | 4 | 3 | 1 |
| R1 | 11 | 8 | 7 | 1 |
| R2 | 11 | 8 | 5 | 3 |
| R3 | 10 | 8 | 5 | 3 |
| H1 | 12 | 8 | 8 | 0 |
| H2 | 11 | 8 | 8 | 0 |
| H3 | 11 | 8 | 8 | 0 |
| H4 | 10 | 8 | 8 | 0 |
| A | 15 | 12 | 11 | 1 |
| B | 15 | 12 | 9 | 3 |
| C | 15 | 12 | 7 | 5 |
| U | 14 | 12 | 9 | 3 |
| V | 14 | 12 | 7 | 5 |
| K | 17 | 16 | 7 | 9 |
| **Total** | **197** | **154** | **118** | **36** |

The first sixteen families have domain odd `d>=3`; K in this manuscript has domain odd `d>=5`.

Every displayed DFA row has exactly one variable E block. The checker derived its actual prefix `u` and suffix `v`, and verified all 27 appendix profiles against the literal DFA. For each row it verified

\[
q=\delta(0,u),\quad r=\delta(q,E^{m+b}),\quad
\delta(r,EE)=r,\quad s=\delta(r,v).
\]

Every allowed parameter is `d=m+2k` with `k>=0`. The exact EE identity therefore proves the same final state for the entire stated infinite domain. The finite seed calculation is part of this algebraic proof, not a numerical parameter sample. All seed exponents are nonnegative. Every row's own prefix state, offset, tail, and terminal state agrees with its assigned profile.

The checker also solved all **701** pairwise affine equality systems between distinct symbolic rows. Their outcomes were 391 unequal tuple lengths, 292 constant-coordinate contradictions, one inconsistent system, and 17 isolated rational solutions outside the relevant odd domain. None gives an additional collision at any permitted parameter. Thus the stated distinct-child counts also hold at the support boundary `d=3`; they were not inferred from a generic case.

The main dependency order is acyclic:

`J1, J0, J2, R0, R1, R2, R3, H1, H2, H3, H4, A, B, C, U, V, K`.

Each new support reference is to an earlier exact tuple at a compatible domain. Every other reference is one of the accepted premises in Section 3. In particular no dependency returns to K, a larger parent, or a claimed odd interface value.

## 5. The nine K exclusions

The main K ledger has exactly the stated seven P children and nine non-P children. Its only duplicate operation group is `M78=M89`. The eighth coordinate of K is zero, so there is no local decrement D8.

These are the actual checked replies, with indices local to the child:

| K child operation | Child's reply | Value-one target |
|---|---|---|
| D1 | drop | accepted `(1^5,d,0)=Z_d` |
| D2 | D9 | main support `A_d` |
| D4 | D9 | main support `B_d` |
| D6 | D9 | main support `C_d` |
| D7 | D9 | `(1^6,d-1,0,0)`, accepted only for odd `d>=5` here |
| M12 | D8 | accepted `J4_d=(2,1^4,d,0,0)` |
| M34 | D8 | main support `U_d` |
| M56 | D8 | main support `V_d` |
| drop | D1, with leading-zero trim | accepted `Z_d` |

These are one-turn legal replies. Where a proof uses two leading D1 decrements on successive turns, they are checked separately on their respective parents; no two-turn composition is represented as one move.

A P child supplies value zero. A child with a value-one option cannot itself have value one. Hence one is excluded from the complete option set while zero is present, proving the main statement by mex. No exact value of a non-P child is needed.

## 6. Separate fixed endpoint

Endpoint names are local to that manuscript: its H1–H6, A, B, C, and J are distinct from similarly named main families.

The endpoint proves `J=(1^6,2,0,0)` has value one by the exact conjugation

\[
J^{\mathsf t}=T6=(3,0,1^6).
\]

The reversal-and-E/N-swap identity was checked literally. The checker additionally generated the two explicitly named one-step ledgers and verified equality of their complete distinct option sets under conjugation. J has 16 raw operations and 14 distinct children; T6 has 15 raw operations and 14 distinct children. Thus the raw-count difference does not conceal a missing option.

The six fixed H supports have the asserted counts `9/8, 8/6, 9/6, 10/8, 9/8, 8/6`. Each has odd word length 13, begins EEE, and ends in exactly NN. Each exceptional final-N deletion target has the exact stated block-state trace ending at accepting state 2. Every other actual child is EE-initial, NN-final, and of even length, satisfying Old Lemma 1. Every child is therefore P, and each H has value one.

The endpoint's A and B each have 11 raw operations, ten distinct children, five P children, and five literal replies. All ten replies were checked against the displayed coordinates and the exact H, T2/TR/T4, or protected-end premise. No extra child collision occurs.

The paired-zero targets are also correctly justified:

- `PL=(3,0,0,0,1^4)` is conjugate to `(1^4,4,0,0)`. Its accepted theorem call uses actual `c=4`.
- `PM=(3,0,1,1,0,0,1,1)` is conjugate to `(1,1,3,1,2,0,0)`. The exact S2 all-P suffix lift applies to W and W+2. The checker verified their protected-end hypotheses, the P/EE condition for every named suffix child, all four literal prefix replies, and the P condition for all suffix moves of the lift, including the interface accounting.
- `PR=(3,0,1^4,0,0)` satisfies Old Corollary 1.1 directly: odd length 15 and EEE/NNN ends.

T6's complete table has seven P children and seven non-P children. All seven displayed replies—to PL, PM, PR, `(3,1^5,0)`, A, B, and T4—are legal one-move replies to independently justified value-one targets. Thus its complete mex is one, conjugation gives `G(J)=1`, and the literal final-coordinate decrement

\[
(1^6,2,0,1)\xrightarrow{D9}(1^6,2,0,0)
\]

excludes value one for that central child of K3.

The nine principal endpoint tables account for **90 raw operations, 76 distinct children counted by parent, and 17 non-P reply checks**. The separate J conjugation, S2-instantiation, and K3 assembly checks are recorded separately and are not mixed into that denominator.

## 7. Exact K3 assembly and the boundary distinction

The checker treated `K3=(1^6,3,0,1)` as the specifically requested fixed endpoint, regenerated its complete move list, and verified each fixed DFA state. It has 17 raw operations, 16 distinct children, seven P children, and nine non-P children.

Eight non-P replies are the main proof's literal replies instantiated at their valid endpoint `d=3`. The ninth is the independently proved endpoint J above. The main proof's protected-even premise was not invoked in this ninth case. Consequently zero is present and one is excluded from the complete K3 option set, giving `G(K3)=1`.

Together with the independently checked odd `d>=5` proof, this establishes all odd `d>=3` for K. It does not address `(1^6,2,1,1)`, the original parent's D7 child at d=3. That tuple is different from both K3 and its central-decrement child `(1^6,2,0,1)`.

## 8. Execution record and limitations

The fresh checker was written in this isolated verifier workspace. It reads only the bound manuscripts, bound accepted literal DFA data, and its own input binding. It contains no SG evaluator, mex calculation routine, SG recursion, recursive game-tree expansion, parameter sweep, or import/execution of an old research script. Its complete one-step lists are restricted to the explicitly named proof supports and endpoint identities.

There was one execution of the mathematical checker, at `2026-11-30T10:20:01.434241+00:00`. It exited with code **0** and empty stderr. No failing checker run or checker revision was suppressed; there were no failed runs or revisions. The raw stdout, stderr, exit code, command receipt, input bindings, exact checker source, and detailed observations are preserved. Routine preliminary hash/source/data reads are distinct from this executed mathematical checker.

The finite checker verifies transcription and local proof obligations. The mathematical infinite inference is the exact DFA fixed-point argument and the acyclic complete-mex proof described above. No Lean or whole-project formalization is claimed.

## 9. Evidence hashes

| Artifact | SHA-256 |
|---|---|
| `independent_d8_verifier_v1.py` | `614797bb17cc9951063620dc4f960eb97456ce12446a05c06ffe640372d1b160` |
| `independent_evidence_v1.json` | `60181bf4b1ba835fc6c85c46cf5a148a2e959d5af7298943fc82e0f66d1d5f68` |
| `RUN_01.stdout.txt` | `b32f8ec775260f01d9cbfa72ebc7e571f0bd0259a918ea534f5e55bea8cd6399` |
| `RUN_01.stderr.txt` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `RUN_01.exit_code.txt` | `9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa` |
| `RUN_01.receipt.json` | `4a879c59d3b58a74bd410387e362574cfa67ce428a42db77fb10efe13c425d59` |
| `combined_input_binding.json` | `de26a9612528520ff9f9c33bbd12c7b1d67a39ec7bdbcb79208713b9a9283ade` |

This report and all the listed mathematical evidence are bound by `MATH_VERDICT_SEAL.json`. Any later publication-only byte or scope check belongs to a separate artifact and does not change this sealed mathematical judgment.
