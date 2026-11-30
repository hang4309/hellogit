# Independent Verifier verdict: the S endpoint conditional reduction

## Verdict and exact boundary

**ACCEPT for all odd integers d>=3, with the manuscript's conditional scope. P0: none. P1: none. P2: the explicitly unresolved witness conditions remain.**

The target is `CRIM4_Q_D4_SEND_CONDITIONAL_REDUCTION.md`, frozen at SHA-256

`b2761e65787497dd3c0c58d7995338abe0670c71c07603dee1ccb2622c86a2e5`.

The two complete tables correctly establish

\[
G(S_d)=1\iff
G(P_d)\ne1\land G(C^S_d)\ne1\land G(E^S_d)\ne1\land G(Z^S_d)\ne1,
\]

and

\[
G(P_d)=1\iff G(Q_d)\ne1\land G(J_d)\ne1.
\]

Consequently the manuscript's expanded condition is also correct:

\[
G(S_d)\ne1\iff
\bigl(G(Q_d)\ne1\land G(J_d)\ne1\bigr)
\lor G(C^S_d)=1\lor G(E^S_d)=1\lor G(Z^S_d)=1.
\]

Here all symbols refer to the exact displayed compositions in the target manuscript. In particular S is `(1,1,0,1,1,d,1,1)`, P is `(1,0,1,1,d,1,1)`, Q is `(1,0,0,1,d,1,1)`, and J is `(1,0,1,1,d,0,1)`.

No alternative on the right has been established by this manuscript. It proves no exact value for S, P, Q, J, C^S, E^S, Z^S, H, R, or the original parent. It does not close S's no-one obligation or original D4.

## Role separation and ordered isolation

This Verifier sealed the O report first and the R report second. Before any S content was displayed, the S staging program verified both prior seals and every file in their inventories. Only then did it read the S target bytes, compare the required SHA-256, and display the manuscript. The report, evidence, source copies, and executions for this task are confined to `s_logic/`.

The unchanged prior seals are:

- O seal: `d7857c4f4f70b551b316e7d63e941f268a39d37163daf44fffcbb615a8dd1389`.
- R seal: `b21e529e42b59b8a4a1970a4aeaa49aaa147d6368505f134449959d5e34759d2`.

These seals establish the requested processing order. The S mathematics itself uses only the fixed old source contracts. It does not depend on either new O or new R result.

I did not read the S author's programs, exploratory even table, execution outputs, or a new Reviewer verdict. I did not inspect or execute the author's reported failed source-navigation command. Its account of that failure is not used as mathematical evidence. The verification source is newly written and independently generates the local objects from the game rules.

No SG evaluator, SG recursion, game-tree expansion, numerical parameter sweep, old mathematical program/test/certificate execution, or CI was used. Only S and P were enumerated. Beyond them, only the seven expressly claimed single replies and three fixed OAE-prefix calculations were executed. The accepted old support proofs were not reexecuted.

## Fixed-source binding and actual domains read

All nine listed source hashes match blobs retrieved by `git show` at accepted commit `629f24039300527772a9952a8ee9517f85623701`. The observed repository HEAD matched that checkpoint when this task's input was staged.

| Source | SHA-256 | Precise imported statement |
|---|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` | Positive-coordinate decrement, leading-only zero trimming, adjacent merge, final-coordinate deletion; canonical word `E^c1 N ... E^cr N`. |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` | Literal 17-state transitions and accepting set only; initial 0, columns E/N, accepting states `{0,1,2,4,10,14,16}` under the accepted P/N theorem. |
| `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` | Definition of OAE, exact suffix `Y_d(n)=(d,1^n,0)`, and Theorem 3 for OAE mu, odd d>=3, odd n>=1. Meld is canonical-word concatenation. |
| `CRIM4_Q_D4_U2_OBSTRUCTION.md` | `20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975` | Equation (1) and Section 5: `G(1,1,0,1,1,d,1)>=3`, every odd d>=3. |
| `CRIM4_Q_FIRST_ZERO_LAST_REPLY.md` | `329b955f3fbc90dc2f33ce94eb7247c523e19b9e7773f30ce3d5d3a8715ac68a` | Equation (1): `G(1,0,1,1,d,1)=2`, odd d>=3. Equations (2) and (3) give the old P!=2 and J!=2 consequences, not no-one results. |
| `CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md` | `0b17e2660d89c2273a60a7b4dcda1410dc9707442ef96568c3658e851c992583` | Equation (1), Section 3: `G(1,0,1,0,d,1,0)=1`, every odd d>=3. |
| `CRIM4_Q_D4_TERMINAL_SUPPORTS.md` | `4e6ac4192d119a944fd372c759c36623fffd211910c5625dd5b23393c5890031` | Stated result, Section 3: `G(1,0,2,d,1,0)=1`, every odd d>=3. |
| `CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md` | `89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58` | Section 3, equation (3): `Theta_c=(1,0,1,1,c,0)` has value one. Its explicit global convention restricts Sections 2–5 to even c>=4. |
| `CRIM4_Q_ORIGINAL_D4_REDUCTION.md` | `e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2` | Contextual Section 9 H equivalence and the exact S endpoint. No H value is imported. |

The actual OAE definition was read from Old's opening section, the exact suffix definition from Section 2, and Theorem 3 from Section 3.3. Thus the call is tied to the accepted restricted suffix theorem rather than a proposed arbitrary positive-value prefix invariance.

## Independent complete tables, collisions, and DFA identities

The new verifier represents each coordinate exactly as an affine expression in d. It generates every positive-coordinate decrement, every adjacent merge, and final deletion. It retains internal and final zeros and removes only leading zeros after a decrement. Operation labels and their grouped duplicates are compared to the frozen manuscript, as are the complete generated tuples.

| Table | Raw operations | Distinct rows | P rows | Non-P rows | Pair systems |
|---|---:|---:|---:|---:|---:|
| S | 15 | 14 | 6 | 8 | 91 |
| P | 13 | 12 | 5 | 7 | 66 |
| Total | 28 | 26 | 11 | 15 | 157 |

The only S duplicate is M23=M34. The only P duplicate is M12=M23. For every pair of distinct rows, the program solves the exact simultaneous affine coordinate equalities and intersects their solution with odd integers d>=3. All 157 intersections are empty. This covers the endpoint without sampling and confirms no extra d=3 coincidence.

Every generated row yields its own canonical factorization `u E^(d+b) v`. For all 26 rows the verifier computes the fixed prefix state q, the seed state after `E^(3+b)`, the exact `EE` fixed-point identity, and the final suffix state. Every prefix, seed exponent, intermediate state, suffix, and final state matches the manuscript. The implication to all d=3+2k is exact.

S's six zero rows finish in state 14. P's five zero rows finish in state 2 or 14. States 5, 8, 9, and 12 are used only to identify non-P rows; the program and argument infer no particular positive nimber from them.

The first decrement of P correctly removes two leading zeros and yields the five-coordinate child `(1,1,d,1,1)`. Its reply index is therefore D5. All other reply indices were checked against the generated child's own length.

## Three exact OAE-prefix checks

The verifier reconstructed each prefix's bottom-to-top cumulative row lengths, reversed them to the specified top-to-bottom convention, and computed column heights directly. No DFA classification was substituted for the OAE condition.

| Prefix | Actual rows from top | Actual columns from left | Exact target after appending `(d,1,0)` |
|---|---|---|---|
| `(2,0,1,1)` | `(4,3,2,2)` | `(4,4,2,1)` | `(2,0,1,1,d,1,0)` |
| `(1,1,1,1)` | `(4,3,2,1)` | `(4,3,2,1)` | `(1,1,1,1,d,1,0)` |
| `(1,1)` | `(2,1)` | `(2,1)` | `(1,1,d,1,0)` |

In each row every odd-indexed row length and every odd-indexed column height is even. Each appended suffix is precisely Y_d(1), with n=1 odd and the unchanged odd d>=3. The accepted theorem therefore supplies the three value-one targets on the exact required domain. There is no call at d=1 and no arbitrary prefix-lifting assertion.

## Seven exact reply checks

| Parent and operation producing the child | Generated child | Reply | Verified SG-1 target and input |
|---|---|---|---|
| S D8 | `(1,1,0,1,1,d,1,0)` | M12 | `(2,0,1,1,d,1,0)`, first OldY prefix |
| S M12 | `(2,0,1,1,d,1,1)` | D7 | Same first OldY target |
| S M23/M34 | `(1,1,1,1,d,1,1)` | D7 | `(1,1,1,1,d,1,0)`, second OldY prefix |
| P D1 | `(1,1,d,1,1)` | D5 | `(1,1,d,1,0)`, third OldY prefix |
| P D4 | `(1,0,1,0,d,1,1)` | D7 | `(1,0,1,0,d,1,0)`, accepted D6V |
| P M34 | `(1,0,2,d,1,1)` | D6 | `(1,0,2,d,1,0)`, accepted D4V2 |
| P M56 | `(1,0,1,1,d+1,1)` | D6 | `(1,0,1,1,d+1,0)`, accepted Theta at c=d+1 |

All are one legal operation. All final zeros survive. Each move's partition-area decrease is strictly positive; no reply depends on a new unknown candidate.

The Theta call has c=d+1=4+2k, exactly in its even c>=4 domain. At d=3 it reaches c=4. The S central-decrement row with d-1=2 remains explicitly unknown. The P central-decrement row with d-1=2 is a P position by its own exact seed identity. Neither is assigned a positive value by extrapolating an even c>=4 theorem to c=2.

## Exhaustive residuals and logical meaning

For S, six rows are zero. Three non-P rows have the checked value-one replies. The final drop is the accepted A>=3 position and also avoids one. Exactly P, C^S, E^S, and Z^S remain. Therefore the complete option set omits one exactly when all four residual values differ from one; its zero options make this precisely the criterion for S=1. Negating that equivalence gives the four-candidate S!=1 witness condition.

For P, five rows are zero. Four non-P rows have checked value-one replies. Its drop is exactly FirstZero=2, so it too avoids one. Exactly Q and J remain. This proves the two-condition criterion for P=1. Substituting that criterion for the P=1 alternative in the S!=1 condition produces the manuscript's expanded equation (4) with the conjunction of Q!=1 and J!=1 inside a disjunction.

If Q or J were one, the P table would contain options of values zero, one, and two, so P>=3 would follow. That is a conditional implication; no such Q/J witness is supplied. The accepted J!=2 fact says nothing about J!=1 and is not used to erase J. Likewise, accepted A>=3 excludes one only from S's drop row; it is not an SG-1 reply from S and does not settle S's value.

The positive dependency direction is entirely from old accepted Game/DFA and the explicitly scoped old positive inputs to the two new tables, then to conditional formulas. No proof assumes a value of S, P, Q, J, C^S, E^S, Z^S, H, or R. The current O/R manuscripts are not mathematical premises of this object.

## Severity and evidence

- **P0: none.** No omitted move, wrong normalization, extra collision, incorrect DFA identity, illegal reply, invalid OAE prefix, source-domain violation, false logical equivalence, or circular positive assumption was found.
- **P1: none.** The frozen mathematical object requires no correction for its stated scope.
- **P2: acknowledged unresolved conditions.** S's no-one statement still requires an actual value-one witness among its candidates; P's conditional reduction leaves Q and J unresolved. In particular the d=3 central value two is not a licensed positive-theorem call. No original-parent obligation is discharged by the note alone. Author execution-history claims remain outside this independent mathematical verification.

Runs 001–005 retain commands, source snapshots, stdout, stderr, actual exits, and hashes. All executed checks exited 0 with no overwritten failures. The mathematical evidence is `s_independent_evidence.json`, SHA-256

`3eb13e2bf5d7ceb2bf28c2120ece94a2ad22d954357cec221325d19357a2b6fa`.

`S_SEAL.json` binds this report and the evidence-file inventory. Its administrative sealing run has a separate normal record and is excluded from the inventory it creates to avoid self-reference. The sealing program rechecks the complete O and R inventories, preserving both prior sealed mathematical objects.
