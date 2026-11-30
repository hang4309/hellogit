# Independent Reviewer verdict: O has a value-one terminal reply

**Verdict: APPROVE the exact mathematical scope below. P0: none. P1: none. P2: author execution-history certification is outside this review.**

The reviewed frozen manuscript is `CRIM4_Q_D4_O_TERMINAL_REPLY.md`, SHA-256:

`50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206`

The manuscript and all five accepted source files were hash-checked before mathematical reading. Accepted inputs were retrieved using `git show` at the fixed checkpoint `629f24039300527772a9952a8ee9517f85623701`. This review did not read the author's programs, actual stdout/stderr, manifest, or any new Verifier verdict. Statements about the author's runs contained within the frozen mathematical text were not treated as independent evidence.

## 1. Accepted conclusions and limits

For every odd integer d>=3, the six new families below have Grundy value one:

\[
\begin{aligned}
Z^0_d&=(2,0,0,0,1,d,0),&Z^1_d&=(3,0,0,1,d,0),\\
F^0_d&=(2,0,0,0,1,d,1,0),&F^1_d&=(3,0,0,1,d,1,0),\\
E_d&=(2,1,0,0,d+1,1,0),&T_d&=(1,1,1,0,0,1,d,1,0).
\end{aligned}
\]

For the original-D4 local child

\[
O_d=(1,1,1,0,0,1,d,1,1),
\]

its actual D9 move reaches T_d. Thus **G(O_d)!=1** on the same odd domain. This assigns no exact positive value to O.

Substitution into the already accepted complete H equivalence is valid:

\[
G(H_d)=1\quad\Longleftrightarrow\quad
G(S^{end}_d)\ne1\ \text{and}\ G(R_d)\ne1,
\]

where

\[
H_d=(1,1,1,0,1,1,d,1,1),\quad
S^{end}_d=(1,1,0,1,1,d,1,1),\quad
R_d=(1,1,1,0,1,1,d,1).
\]

Neither remaining inequality is asserted by this verdict. It does not assign H or R a value, close original D4, close an original-parent row, or settle the original parent, general Q or the staircase conjecture. E's central entry is even d+1>=4; no E assertion at central entry 2 is accepted here. The other new supports are accepted only on the stated odd d>=3 domain.

## 2. Accepted-source contracts and absence of circularity

The positive-value imports are precisely:

| Source | Contract used | Actual call domain |
|---|---|---|
| Published Cgap obstruction, equation (1) | G(1,1,0,0,1,d,1)=1 | Same odd d>=3, including d=3 |
| Published D6 odd support, Section 4.2 and equation (4) | G(Wj_d)=G(2,1,0,0,d,1)=1 | Same odd d>=3, including d=3 |

I read the actual source statements and dependency boundaries. The published Cgap proof uses its old sources and accepted U1 short formulas; its mention of the present T5 tuple is explicitly unpromoted exploration, not a premise. Wj's complete accepted proof uses its earlier Ej support and OldCRow and has no dependency on the later O/T5 construction. The old D6 note also uses a different local object named T5, with tuple `(1,1,1,1,0,0,d,1,0)`; that object is not substituted for this manuscript's T.

The five source hashes are:

| Source | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `CRIM4_Q_D4_CGAP_OBSTRUCTION.md` | `b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1` |
| `CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md` | `1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973` |
| `CRIM4_Q_ORIGINAL_D4_REDUCTION.md` | `e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2` |

The accepted Game and DFA contracts are reused. Their old code is not run. Only the literal TRANSITIONS assignment and the literal set argument of ACCEPTING's `frozenset(...)` construction were extracted with AST. The resulting table has 17 states, columns E/N, initial state 0 and accepting states `{0,1,2,4,10,14,16}`.

## 3. Complete named tables and exact collisions

I wrote a new independent generator for the permitted one-step operations on each of the six named affine parents. It does not expand their children recursively. It generates every decrement at a positive coordinate, every adjacent merge and the final deletion, trimming only leading zeros. The frozen mathematical tables were parsed separately and compared operation by operation with the generated results. All row groupings are exact, including zero-block merge coincidences and final-merge/drop coincidences caused by a retained final zero.

| Family | Raw operations | Distinct children | P children | Distinct-row pairs |
|---|---:|---:|---:|---:|
| Z0 | 10 | 6 | 6 | 15 |
| Z1 | 9 | 6 | 6 | 15 |
| F0 | 12 | 8 | 7 | 28 |
| F1 | 11 | 8 | 7 | 28 |
| E | 11 | 8 | 7 | 28 |
| T | 15 | 12 | 8 | 66 |
| Total | 68 | 48 | 41 | 180 |

For every pair of different displayed rows, I compared tuple lengths and solved all coordinate equalities using exact affine coefficients and rational arithmetic. No pair has a solution for odd d>=3. This is an all-domain calculation, including the endpoint; it is not a test on a finite list of d values. Canonicality and the exact positive-coordinate sets hold throughout the domain. No new collision or disappearing variable coordinate occurs at d=3.

These counts identify the finite symbolic obligations. They are not counts of numerically evaluated game positions.

## 4. Full-domain DFA identities and the endpoint

For each of the 48 distinct child tuples I independently reconstructed its canonical boundary word as `u E^(d+b) v`, directly from the accepted composition encoding. I recomputed all printed values:

\[
q=\delta(0,u),\qquad
r=\delta(q,E^{3+b}),\qquad
\delta(r,EE)=r,\qquad
s=\delta(r,v).
\]

All 48 reconstructed prefixes, seed exponents, states, tails and final states match the frozen manuscript. All 48 EE fixed-point identities hold. Since each odd d>=3 equals 3+2k with k>=0, these finite exact identities establish the stated final states for the entire unbounded domain.

All 41 accepting rows end in state 2. The seven other rows end in rejecting states 8, 9 or 12 and are handled by their actual positive replies below. No rejecting state is interpreted as an exact positive nimber.

At d=3 every identity is its actual displayed seed. The least variable entry d-1 is 2; the largest d+2 seed is 5. This is a symbolic endpoint certificate, not a sampled SG evaluation. No parameter induction is used for a positive assertion, so there is no unproved smaller-parameter base or mutual induction to fill.

## 5. All seven positive replies are literal and valid

| Parent row | Displayed non-P child | Local reply | Already established value-one target |
|---|---|---|---|
| F0 M78/drop | `(2,0,0,0,1,d,1)` | D7 | Z0_d |
| F1 M67/drop | `(3,0,0,1,d,1)` | D6 | Z1_d |
| E M67/drop | `(2,1,0,0,d+1,1)` | D5 | Wj_d |
| T D1 | `(1,1,0,0,1,d,1,0)` | drop | Cgap_d |
| T D3 | `(1,1,0,0,0,1,d,1,0)` | M12 | F0_d |
| T M23 | `(1,2,0,0,1,d,1,0)` | M12 | F1_d |
| T M67 | `(1,1,1,0,0,d+1,1,0)` | M12 | E_d |

Each equality was independently checked as exactly one legal move. The F replies decrement a positive final 1 and retain the resulting final zero. The E reply decrements its central d+1, giving the accepted Wj at the same odd d; at d=3 this is the literal decrement 4 to 3. The T D1 reply deletes its retained final zero and reaches the accepted Cgap tuple exactly.

The proof order is acyclic:

`Game/DFA -> Z0,Z1 -> F0,F1`; separately `accepted Wj -> E`; then `accepted Cgap + F0 + F1 + E -> T`.

Z0 and Z1 have only zero-valued options and at least one option. Each of F0, F1, E and T has a zero option, and every remaining option has a literal value-one option of its own. Therefore every option avoids one, and the complete mex is one. This reasoning does not require an exact value of any of the seven non-P children.

The final D9 edge from O reaches T exactly. Consequently O avoids one. No complete O table or assertion about its other children is needed or certified.

## 6. H residual logic

The accepted original-D4 Section 9 has the complete H=1 equivalence with the three inequalities on S_end, O and R. I read that exact source statement and checked its tuple identities. I independently checked H D1 with leading-zero trimming reaches S_end, H D5 reaches O, and H drop reaches R.

Substituting the newly proved O!=1 removes exactly that condition and leaves the conjunction S_end!=1 and R!=1. This does not justify removing either endpoint condition, inferring an H value, or converting the separate possible R=2 route into a completed theorem. No old H or R mathematical program was rerun.

## 7. Captured execution and scope limitations

One newly written mathematical checker was executed once. It exited 0 with empty stderr. The hash-first intake and remaining accepted-source retrieval were separate captured read-only runs and also exited 0. Every run retains the exact executed source, command, stdout, stderr, real exit status and stream hashes. No failed execution occurred in these new review runs, and no run was overwritten.

The new mathematical checker source SHA-256 is:

`c2a4a477a4c715c2ef3b34709b0a392c69228c775d6851af308b45d995d918ee`

Its stdout SHA-256 is:

`91e109b6021dbb32b7a036fdd16b7883594a204d72bdb2962038814956e87ff9`

Its stderr is empty, SHA-256:

`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

Detailed evidence is in [EVIDENCE_O.json](EVIDENCE_O.json), SHA-256:

`cd5230c048936a7aba4345605c8e6679242b3f149693065d995a7c033b608663`

**P0/P1:** no mathematical gap, false declared profile, domain violation, missing operation, hidden collision, incorrect reply or circular positive dependency found in the exact accepted scope.

**P2:** author execution-history claims were not audited. The author source, actual outputs and manifest were intentionally not read; their run descriptions do not contribute to this independent verdict. The accepted older mathematical sources are fixed premises, not reopened theorem projects. Publication assembly, remote state and any later S_end or R manuscript remain outside this sealed verdict.

There was no SG evaluation, SG recursion, recursive game-tree expansion, numerical parameter sweep, old mathematical script/test/certificate execution, CI request or repository modification. This is independent symbolic mathematical review, not Lean formalization. The exact frozen O/T5 manuscript needs no correction within the reviewed scope.
