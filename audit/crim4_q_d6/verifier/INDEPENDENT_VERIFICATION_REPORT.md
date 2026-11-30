# Original D6: combined independent verification report

## Sealed mathematical verdict

**ACCEPTED for every odd integer d >= 3.** The two frozen manuscripts
prove the exact value

\[
\boxed{G(H_d)=1,\qquad H_d=(1,1,1,1,1,0,d,1,1).}
\]

The original D6 move from X_d(6,2)=(1^6,d,1,1) reaches exactly H_d.
Consequently this original child is excluded from value two on the
full claimed domain, including d = 3. The proof does not determine
the parent's exact value or close any other original row, general Q,
or a staircase conjecture.

There are **no P0, P1 or P2 mathematical findings** against the frozen
claims. No formatting correction is required for mathematical acceptance.
This is an independent verification judgment, not an acceptance of the
authors' quoted execution claims. Publication binding is not yet covered
by this report.

## 1. Frozen inputs and accepted sources

Each handed-off manuscript hash was matched before its mathematical
contents were read.

| Input | SHA-256 |
|---|---|
| Main `CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md` | `3a7f326d3cedd8170b53ccaa446e6c7d57d04e6d6d439e574d577e3e9f2db3a4` |
| Auxiliary `CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md` | `45b163fbb4c7951a0822659eb09737f31e5b6044fcd5147b267747a67b3e21de` |

All accepted sources were obtained through git show at exactly
`6eacee8f915d56d170e84354bb65e81f395f6e90`. Their exact bytes and
SHA-256 values are retained in `frozen_inputs/accepted`,
`INPUT_HASH_MANIFEST.json`, and `MAIN_INPUT_HASH_MANIFEST.json`.
The source assumptions are the accepted composition-game rules,
complete P/N DFA, and the exact stated old positive-value theorems.
This report does not claim to re-prove those accepted inputs.

The independently sealed auxiliary judgment was completed before the
main manuscript was received. Its seal remains exactly
`39fdfe955cfe5641b63d06dfee4b5dc367b6fe294aa4b0ecf2b89205d91c964a`.
No auxiliary mathematics was rerun during main verification; the
main check only confirmed the prior seal's listed byte hashes.

## 2. Actual independent execution and complete ledgers

I wrote and ran two new narrow checkers. They reconstruct only the
explicitly named parents' complete one-step symbolic move tables and
apply each prescribed reply once. They compare the resulting tuples,
operation groups, profile identities and dependency targets against
the frozen mathematical manuscripts. They do not execute an author
checker or use its machine-readable ledger.

| Family | Raw operations | Distinct children within its table | P children | N children with an actual SG-1 reply |
|---|---:|---:|---:|---:|
| Auxiliary V | 11 | 8 | 7 | 1 |
| Auxiliary J | 10 | 8 | 7 | 1 |
| Auxiliary P3 | 11 | 8 | 8 | 0 |
| Auxiliary P4 | 10 | 8 | 8 | 0 |
| Auxiliary T1 | 15 | 12 | 11 | 1 |
| Auxiliary T2 | 15 | 12 | 9 | 3 |
| Auxiliary T3 | 14 | 12 | 11 | 1 |
| Auxiliary T4 | 14 | 12 | 9 | 3 |
| Main B | 8 | 6 | 6 | 0 |
| Main Ev | 9 | 6 | 6 | 0 |
| Main Ej | 9 | 6 | 6 | 0 |
| Main Ep | 8 | 6 | 6 | 0 |
| Main Wv | 10 | 8 | 5 | 3 |
| Main Wj | 10 | 8 | 6 | 2 |
| Main Wp | 9 | 8 | 6 | 2 |
| Main A | 13 | 12 | 5 | 7 |
| Main H | 17 | 16 | 7 | 9 |
| **Sum over the 17 named tables** | **193** | **156** | **123** | **33** |

These are counts of symbolic parent-child records summed over the
named tables, not globally distinct evaluated game positions.
Identical children within each table are grouped exactly by their
actual affine tuples. All 376 auxiliary and 330 main pairwise
distinctness obligations were solved as exact affine equations on
the full domain: **706 within-table collision checks** in total.
There is no parameter sweep or inference from finitely many games.

For each actual child, the checkers derive its fixed prefix u,
variable exponent d+b and fixed tail v. They verify all four
quantities q=delta(0,u), r=delta(q,E^(3+b)), delta(r,EE)=r and
s=delta(r,v). Because d=3+2k for arbitrary integer k>=0, the exact
EE fixed point proves the classification for the whole domain.
The seed exponent can be one in the new even support decrements;
that exact case is present and verified. Rejecting DFA states are
never assigned exact positive values.

The legal operations include all positive decrements, all adjacent
merges and the final deletion. Leading zeros are trimmed only when
created at the start. Internal and trailing zeros are preserved
unless removed by an actual merge or final deletion. All 33 replies
were directly applied to their displayed children, with local move
indices and exact equality to the already proved target.

## 3. Source calls, OAE hypotheses and d = 3

The main proof's old positive-value calls were checked against the
actual accepted theorem statements, rather than inferred from names.

| Target | Accepted source and domain | Argument used; value at the least d |
|---|---|---|
| (2,1,0,d) | Four-left reduction, Part II.4, equation (4.3), odd d>=3 | d; least 3 |
| (1,1,0,0,d) | Four-left reduction, Part I.6 / Part II (0.1), positive odd parameter | d; least 3 |
| (1,1,1,d,1) | Three-left interface (1), positive odd parameter | d; least 3 |
| (2,1,1,0,d,0) | Five-left odd terminal zero, section 2 (3), odd d>=3 | d; least 3 |
| (2,1,1,0,d+1) | Six-left even row, section 2 (2), even c>=0 | c=d+1; least 4 |
| (1,1,1,1,d) | Four-left reduction, Part II statement, positive odd parameter | d; least 3 |
| (1^5,0,d,0,0) | D8 support, section 5, family C, odd d>=3 | d; least 3 |
| (1^5,d+1,1) | Five-left even interface (1), even c>=4 | c=d+1; least 4 |

The D8 call is specifically the accepted C support on odd d>=3.
It does not extend the different D8 main theorem's parameter range.
The old five-left even interface is never called at c=2.

The new families Ev, Ej and Ep are directly proved all-P support
parents on c=d-1=2+2k. This bijectively covers every even c>=2.
Their central-decrement children have c-1=d-2=1+2k, so the full
symbolic proof includes their actual boundary increment one.
At d=3, the W proofs consequently use the newly established
Ev_2, Ej_2 and Ep_2. No old c>=4 theorem is being extended.

Old Theorem 3 is invoked only with the exact suffix (d,1,0), with
n=1 and unchanged odd d>=3. Its three concrete prefixes are:

| Reply target | Prefix increments | Prefix word | Rows from top | Columns from left |
|---|---|---|---|---|
| Auxiliary OldRect | (2,0) | EENN | (2,2) | (2,2) |
| Auxiliary OldS4 | (1,1,1,1) | ENENENEN | (4,3,2,1) | (4,3,2,1) |
| Main T5 | (1,1,1,1,0,0) | ENENENENNN | (4,4,4,3,2,1) | (6,5,4,3) |

I independently reconstructed the rows and columns. Every
odd-indexed row length and column height is even. The exact
canonical prefix concatenated with the specified suffix gives
each stated target. The proof therefore uses the restricted Old
suffix theorem within its hypotheses, not a general OAE rule for
arbitrary positive Grundy values.

The central H child with d-1=2 at d=3 is P by its own seed/EE
profile. It requires no positive-value source at parameter two.

## 4. Dependency order and final mex argument

The auxiliary proof depends only on accepted Game/DFA and the two
exact Old OAE calls. It establishes V, J, P3 and P4 before the
four T families. It has no dependency on the main manuscript.

In the main proof, B, Ev, Ej and Ep have complete all-P option
tables and are therefore one. Their W successors use only those
earlier exact values and accepted OldT / OldCRow. A uses those W
values and its four exact accepted targets. H then uses the proved
A, the four auxiliary T families, direct Old T5, accepted D8C and
the accepted five-left even interface. This is a finite acyclic
dependency order, with no induction in d and no circular parent
or shared-candidate assumption.

For H itself, the zero sixth increment permits no local D6.
The sole duplicate move group is M56=M67, and its child is the
P position X_d(5,2). The complete P groups are
D3, D7, D9, M23, M45, M56=M67 and M89.

The remaining nine groups have these actual replies:

| H move group | Local reply | Exact SG-1 target |
|---|---|---|
| D1 | drop | A_d |
| D2 | D9 | T1_d |
| D4 | D9 | T2_d |
| D5 | D9 | T5_d, exact Old OAE lift |
| D8 | D9 | accepted D8 C_d |
| M12 | D8 | T3_d |
| M34 | D8 | T4_d |
| M78 | M56 | FiveEven at d+1 |
| drop | D1, with leading-zero trimming | A_d |

The two endpoint replies genuinely reach the newly proved A_d.
The old shared D5/D6 candidate is merely H's D5 child; its actual
edge to T5 excludes value one, and its exact positive value is
neither assumed nor claimed.

Every table has a zero option. Each other option has a legal
option of value one and therefore cannot itself have value one.
Thus the complete option set contains zero and omits one, making
the mex one at each stage. This reasoning proves H_d=1 on the
whole stated domain. The numerical ledger totals are transcription
evidence; the all-domain conclusion comes from this complete mex
argument and the exact transition and source-domain identities.

## 5. Execution evidence, failures and isolation

| Run | Actual exit | stderr | Frozen executed checker SHA-256 | Actual stdout SHA-256 |
|---|---:|---|---|---|
| AUX_01 | 0 | empty | `bf3cc84e50b49a4fb0293fc5ddb6e51bdf829511fbf57938dc9cdea1bb204d32` | `5480254298007bafb8b51a351f7049648fc5bd300037f658491611475ce7d77e` |
| MAIN_01 | 0 | empty | `ae468f12c043c4d6209ec61798b8191c4f73fabdcb709fb2230e67e75fb0d857` | `e5f7b4e1d7659b5b7f22202d0433f68d6c67cd21f7c2792cda0ea472ff37191e` |

The scripts actually executed are frozen within their respective
run directories, together with raw stdout, stderr, exit-code files
and command/timestamp receipts. Full row observations, equality
checks, source domains and dependency labels are retained in
`auxiliary_observations.json` and `main_observations.json`.
There were no failed checker executions and no checker revisions
before this combined mathematical judgment.

No author checker, author machine ledger, author execution-output
file, reviewer artifact/report, root publication preview or root
publication summary was read before this judgment. The allowed
frozen manuscripts contain embedded author-run claims; those were
encountered as part of reading the proofs and were not counted as
evidence. This exposure distinction does not alter or reseal the
earlier auxiliary judgment.

The old automaton file was read through AST literal extraction
only. No old program was executed or imported. No SG evaluator,
SG recursion, game-tree expansion, parameter sampling/sweep, old
test, old certificate or CI was run. No repository edits, external
service access, messaging to third parties or commits were made.

This report and its evidence are sealed in
`MATHEMATICAL_EVIDENCE_SEAL.json`; the complete hash inventory is
`SHA256SUMS.txt`. Subsequent publication verification is a separate
byte-and-scope task and must not change this mathematical judgment
or rerun its mathematics.
