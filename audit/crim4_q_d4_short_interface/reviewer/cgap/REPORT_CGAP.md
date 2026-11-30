# Independent Reviewer judgment: Cgap exact value and terminal obstruction

## Verdict and binding

**APPROVE the frozen Cgap manuscript for its exact stated scope. P0: none. P1: none.**

The input is `CRIM4_Q_D4_CGAP_OBSTRUCTION.md`, SHA-256
`f7ee7c65095195ca590778a2ed261a905d88962b12e76773b95aeecfca0b99b2`.
Its hash was checked before reading. The independently reviewed U1 mathematical premise is
`a59686b57120a01968bc0b19ed0917c084d9488f071e2cd8a79e4e9bfe347a02`.
The old sources are fixed at `b7084d4cd0c3bdc12126109f3278a7b51a7d896c`; the published EvenL support is the exact main D4 file at `e4f01b60ba7d5db1d141c203be992667b8ca277f`, whole-file SHA-256
`e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2`.
The body from its fixed-input marker agrees with the separately frozen object
`c0890f4f98208aaee82b2afd04bd9435401bd747928b0ea0aa153c17d5e7ed75`.

All eight accepted source reads used the exact stated Git objects and matched their source-byte bindings. I did not draft or alter the manuscript, read the new author's programs/output/provenance, or read another new review. My U1 and U2 judgments were already sealed; the Cgap argument and this checker do not use the U2 theorem. This report is sealed before reading the proposed current-entry drafts.

## Accepted conclusions

For every odd d>=3,

- Cgap `(1,1,0,0,1,d,1)` has SG exactly 1;
- its terminal decrement candidate C0 `(1,1,0,0,1,d,0)` has SG different from 1, with no exact C0 value assigned;
- A `(1,1,0,1,1,d,1)` has SG at least 3, with no exact A value assigned.

The four new short supports are J=(2,0,0,0,d) of value 1 and local L=(1,1,0,0,0,d) of value 2 for positive odd d, and K=(2,0,0,0,d,0) of value 2 and N=(1,1,0,0,0,d,0) of value 1 for odd d>=3. The local L is distinct from the published even-parameter EvenL=(2,0,0,c,1).

No result for original D4, H, R, the original parent, general Q or a staircase follows from these claims, and the manuscript does not promote one.

## Full independent reconstruction

The new checker derives positive decrements, adjacent merges and deletion directly from the accepted composition rules, compares the generated rows and exact duplicate groups with the manuscript tables, and solves all affine coordinate equalities over odd d>=3.

| Family | Raw operations | Distinct rows | Complete pair obligations |
|---|---:|---:|---:|
| J | 7 | 4 | 6 |
| L | 9 | 6 | 15 |
| K | 8 | 4 | 6 |
| N | 10 | 6 | 15 |
| Cgap | 12 | 10 | 45 |
| Total | 46 | 30 | 87 |

Every table and duplicate group agrees. Length separation, constant contradictions, inconsistent exact roots or roots outside the integer/parity/lower-bound domain exclude every extra collision, including d=3. No parameter sampling or recursive game expansion is involved.

Only literal transition and accepting-state data were extracted from the accepted automaton source AST. For every variable child the checker derived its canonical prefix, exact seed exponent at d=3, q, r, EE(r), tail and final state. All 25 printed shared variable identities match, including equality of the literal tuples identified by shared labels. Every displayed variable r really is EE-fixed. The fixed J drop is word EENNNN, state 2; the fixed L drop is ENENNNN, state 13. All 30 table-row states agree. These states are used only for zero versus nonzero.

## Actual induction bases and boundary domains

Four independent cumulative-row transpositions and reversed/exchanged boundary words agree:

| Fixed object | Exact conjugate | Accepted value |
|---|---|---:|
| J1=(2,0,0,0,1) | (1,4,0) | 1 |
| L1=(1,1,0,0,0,1) | (1,4,1) | 2 |
| L's drop=(1,1,0,0,0) | (4,1) | 3 |
| C1=(1,1,0,0,1,1,1) | (1,1,1,3,1) | 1 |

The first three values are exact S2 positive-even parameter-4 statements. C1 uses the accepted Three theorem at its positive odd parameter 3. None is an SG lookup, an inferred nonzero value or an extrapolation of the theorem being proved.

All uses of Crow/Mrow are in their positive odd domains. Crect and MergeTwo are used only at odd d>=3. R4(d-1) is called at even d-1>=2, which is explicitly included in the separately accepted U1 formula. EvenL is called only at even d+1>=4; its unsupported c=2 case is never used. F3(d+1) is also inside its proved even domain. The d=3 induction steps reach the actual J1, L1 and C1 bases by legal decrements from a central coordinate 2.

## Complete mex and dependency checks

J has an exact zero drop, exact value-three hook/Mrow children and a central child with a legal reply to J(d-2)=1. This proves mex 1 by induction on (d-1)/2.

L has exact zero and one options, exact value-three hook/drop options and a central child with a legal reply to L(d-2)=2. This proves mex 2 by the same well-founded rank.

K has three independently verified zero rows and the proved J row of value one. Its full option-value set is exactly {0,1}, so its value is 2 without an even-K assumption.

N has a zero row; its remaining exact values are R4(d)=3, K(d)=2, Crect(d)=2 and L(d)=2. The remaining central child has a child-local D2 reply to R4(d-1)=1. Thus it has zero and no one, giving value 1. Consequently C0's literal D5 move to N proves C0!=1.

Cgap has its own zero rows and the exact MergeTwo value-two row. Every other row has the displayed legal value-one reply. I performed each operation on the child tuple and checked the resulting theorem shape, parity and least parameter. The central row alone invokes C(d-2), with the independently accepted C1 base and strictly lower rank. All other support theorems are already established before that induction. The full table therefore has zero and no one, proving Cgap=1.

The dependency order enforced by the checker is old inputs -> J; old inputs plus J -> L and K; U1 R4 plus old Crect plus L/K -> N; then N plus old inputs, published EvenL and U1 F3 -> Cgap. The only self-references are the three d-2 induction replies. No support depends on the final Cgap, Bgap, U2, A, H or R conclusions.

For A, the literal operations D6, D4 and drop produce values 0,1,2. I independently rebuilt the D6 zero profile as prefix ENENNENEN, q=12, seed exponent 2, r=12, EE(12)=12, tail NEN and final state 14. The one witness is the proved Cgap; the two witness is the accepted OldB theorem at the same odd d>=3. These are sufficient for A>=3 without a complete exact A evaluation and without importing any Bgap/U2 value.

## Execution and limitations

`runs/symbolic_review_01` contains the full executed source, stdout, stderr and numeric exit status. The checker had one actual mathematical execution, exit 0 with empty stderr. `EVIDENCE.json` retains all generated rows, 87 pair equations/results, four conjugations, exact DFA profiles, proof coverage for every row, legal replies and the A witness derivation. `ACCEPTED_SOURCE_READS.json` records the exact fixed Git reads and hashes; all eight reads succeeded.

No author executable, old mathematical program/test/certificate, SG evaluator, game-tree recursion, parameter sweep, or CI ran. The proof checks use exact one-step objects, symbolic domains, source contracts and mex coverage. No positive value is inferred from a rejecting DFA state.

**P2 scope limitation:** author execution-history assertions were deliberately not independently checked during this mathematical phase. This report certifies the bound mathematics and my own preserved checks. It depends on the separate acceptance of the bound U1 and published EvenL inputs. Later rewrites or publication headers require byte binding and scope verification.

No correction to this frozen mathematical body is required. The old short A=1 route is refuted; no alternate original-D4 closure is certified.
