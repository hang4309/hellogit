# Independent Reviewer judgment: D4 U1 obstruction

## Verdict and exact input

**APPROVE the frozen U1 manuscript for its stated mathematical scope. P0: none. P1: none.**

The approved object is `CRIM4_Q_D4_U1_OBSTRUCTION.md`, SHA-256
`a59686b57120a01968bc0b19ed0917c084d9488f071e2cd8a79e4e9bfe347a02`.
The accepted source commit is `b7084d4cd0c3bdc12126109f3278a7b51a7d896c`.
The separately accepted odd-gap mathematical text used only for the Bgap consequence has SHA-256
`c59dc979f2eacfa1289d9c85786c37f0844f07bf2729b9bf4cb72930f754f51b`.
Both manuscript hashes were checked before their contents were read. The four mathematical accepted notes and the literal automaton source were then retrieved at the exact accepted Git commit and hash checked before use. Snapshots and commands are in `INPUT_BINDINGS.json` and `accepted/`.

I held the Reviewer role and did not edit or draft this manuscript. I did not read the new author's checkers, outputs, execution histories, or another new review. This review was completed and sealed before reading the adjacent U2 mathematical draft. No author PASS contributed to the judgment.

## Accepted mathematical statements

The four new parity formulas are correct for every positive integer c:

| Family | Odd c | Even c |
|---|---:|---:|
| R3(c)=(1,0,0,0,c,0) | 0 | 2 |
| R4(c)=(1,0,0,0,0,c,0) | 3 | 1 |
| F3(c)=(1,0,0,0,c,1) | 2 | 1 |
| F4(c)=(1,0,0,0,0,c,1) | 1 | 2 |

The actual D4 move from U1(d)=(1,0,0,1,0,d,1) reaches F4(d), retaining all four internal zeros. For every odd d>=3, its target has value one. Therefore **G(U1(d)) is not one**. No other exact U1 value follows from this move and none is claimed.

Relative to the separately frozen odd-gap equivalence,

`Bgap=1 iff (U1!=1 and U2!=1)`,

the new result gives **Bgap=1 iff U2!=1**, and equivalently **Bgap!=1 iff U2=1**. The manuscript correctly preserves this direction. Within this U1 manuscript alone, neither side of the latter equivalence is established. The original D4 obligation remains open; no larger exact value is supplied.

## Complete tables and collision proof

My new checker generated every positive-coordinate decrement, every adjacent merge and final deletion directly from the accepted composition rules, trimming only leading zeros. It compared the resulting grouped operations against the frozen manuscript's parsed table rows.

| Family, c>=2 | Raw operations | Distinct children | All distinct-row pairs |
|---|---:|---:|---:|
| R3 | 8 | 4 | 6 |
| R4 | 9 | 4 | 6 |
| F3 | 9 | 6 | 15 |
| F4 | 10 | 6 | 15 |
| Total | 36 | 20 | 42 |

The groups agree exactly. Each same-length pair was compared by all affine coordinate equations. Length differences, constant contradictions, incompatible rational roots, or roots outside integer c>=2 discharge every pair. There is no extra collision at c=2 or elsewhere in the stated recurrence domain. These are whole-domain equations, not sampled parameter values.

## Actual bases and source domains

I independently constructed the cumulative row lengths of all four c=1 positions, transposed their partitions, and converted the conjugate back into increments. The results are:

| Actual base | Conjugate increments | Accepted exact value |
|---|---|---:|
| R3(1) | (2,4) | 0 |
| R4(1) | (2,5) | 3 |
| F3(1) | (1,1,4) | 2 |
| F4(1) | (1,1,5) | 1 |

The S2 Section 2.2 two-row and S2-row contracts cover every positive parameter and therefore include 4 and 5. Conjugation invariance is explicit in the accepted terminal-two note. These are the actual retained-zero/final-one bases, not values invented for a zero-parameter substitute.

The other accepted contracts were read from their actual fixed source clauses: two-row rectangles and two-increment values in S2 Section 2.1, hooks in Four Part III, R2 in Four III.2 equation (2.3), and F2 in terminal-two equation (6). Their domains cover every positive parameter used. The first c=2 induction steps call c-1=1 and the explicitly proved bases; no c>=4 theorem is extended to 2.

## All-parameter mex induction and dependency direction

For each table and each parity, the checker recognized the generated child tuple against the accepted contract or the earlier support theorem, carried its affine parameter and minimum through the contract, and derived the exact child values. The resulting lists are:

| Family | Even c>=2 child values; mex | Odd c>=3 child values; mex |
|---|---|---|
| R3 | 0,0,1,0; mex 2 | 2,2,3,3; mex 0 |
| R4 | 0,3,2,3; mex 1 | 2,1,0,0; mex 3 |
| F3 | 3,2,2,2,3,0; mex 1 | 0,1,0,1,0,3; mex 2 |
| F4 | 3,1,1,1,0,3; mex 2 | 0,2,3,2,3,0; mex 1 |

Together with the actual bases, these eight symbolic parity implications prove the four formulas by ordinary induction. The cross-family dependency order is R2 -> R3 -> R4, F2 and R3 -> F3, and R4 and F3 -> F4. Every same-family call is c-1. There is no same-parameter cycle, no dependency on U1, U2, Bgap, A or D4, and no hidden assumption of a desired value.

The d=3 obstruction uses F4(3), already covered by the full positive-c induction starting with F4(1), and requires no exceptional theorem.

## DFA and the disclosed exploratory flag

Only literal `TRANSITIONS` and the literal argument of `ACCEPTING` were extracted from the accepted source AST. No procedural code from that source ran. I independently derived the prefix, seed exponent, q, r, EE transition, tail, and exact finite EE-state orbit for the named parents and children. All resulting zero/nonzero classifications agree with the exact recurrence values. A transient seed is handled as a finite orbit followed by its cycle; it is never asserted to be EE-fixed when it is not. These P/N checks supply no positive nimber.

The draft's specifically disclosed U2 central-predecessor tuple has prefix `ENNNENEN`, q=3, seed exponent 1, r=6, and EE(r)=11. The EE-fixed flag is indeed false. The tails from the two orbit states end at 3 and 9, both rejecting. The manuscript does not promote that false fixed-point flag into an all-parameter certificate or use it to assign a U2 value. No repair of that historical flag is needed for the U1 theorem.

## Evidence and limits

`check_u1.py` was written independently for this review. The captured mathematical invocation `runs/symbolic_review_01` exited 0 with empty stderr; it contains the exact executed source, full stdout, hashes and numeric status. `EVIDENCE.json` contains generated tuples, collision equations, four conjugations, eight symbolic parity steps, domain checks, dependency edges, literal U1 reply, abstract Bgap truth table, and DFA orbit details. The separate captured intake invocation also exited 0. Initial direct hash/content reads and source-content inspection commands are retained in the conversation tool transcript, while source bytes and fixed Git read commands are archived here.

No SG evaluator, memoized recursion, game-tree expansion, parameter sweep, old mathematical program/test/certificate, or CI ran. The finite mex helper takes only the already justified symbolic option-value lists. It never accepts a game position as input.

**P2 scope limitation:** author execution-history claims were intentionally excluded from the mathematical input policy. This review certifies the frozen mathematical statements and the reviewer's own recorded work, not an independently reconstructed history of the author's tooling. The Bgap corollary is conditional on the separately accepted odd-gap mathematical statement; the new support and U1 proofs do not depend on it.

No manuscript repair is requested. Stop the U1 mathematical review at this seal; any later theorem or publication rewrite needs its own explicit binding.
