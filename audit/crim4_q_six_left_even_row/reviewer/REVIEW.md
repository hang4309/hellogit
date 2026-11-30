# Independent Reviewer: six-left even row

## Verdict and frozen objects

**Mathematical content approved, relative to the accepted fixed theorem inputs.**
No blocking mathematical defect remains in either frozen object. Two citation
clarifications are listed below; they do not alter a theorem, move, parameter
domain, or dependency. This is the Independent Reviewer's result only, not a
claim that the separate fresh-context Verifier or publication binding is done.

| Object | SHA-256 checked before reading |
|---|---|
| `CRIM4_Q_SIX_LEFT_EVEN_BASE.md` | `37ebf4e32869455f82d638b4f23b77bcfad1f6b6da03e464f503fce7e89b6725` |
| `CRIM4_Q_SIX_LEFT_EVEN_ROW.md` | `0f549e2229910f22a00287298286cddcde1d0e46dd41ff108fd0f2aa2f6505ba` |

All old inputs were read at commit
`9061df7a0679e423c644145caa33c061f113dff5`. Their exact blob hashes are in
`source_manifest.json`. I did not read either author's checker/results or the
sibling Verifier's evidence. I made no repository edit or external action.
The original drafts remain unchanged; the integrating parent archives them.

## What is established

The short note proves `G(K)=1` for `K=(2,1,1,1,1,1)`, independently of the
new parameter families. The family note proves

`G(1,1,1,1,1,1,c)=1` for every even `c>=2`.

Consequently `X5(6,0)` has the actual legal SG-1 option `X4(6,0)` by final
coordinate decrement. This settles its witness and also removes D7 from its
no-two ledger. The six remaining exclusions are precisely
`D4,D5,D6,M12,M23,M34`. Neither `G(X5(6,0))=2`, an exact odd-row value,
general Q, nor the staircase conclusion is established by these notes.

For every odd `d>=3`, the proved even-row target `X_(d-1)(6,0)=1` and the
fixed final-deletion target `S6=0` imply only `G(X_d(6,0))>=2`. The same
helper theorem gives `V6=(2,0,1,1,6)=1`; the accepted B6 conditional theorem
therefore gives `G(1,1,0,1,1,6)>=3`. This resolves that single older local
condition, not the other five conditions of the direct-D3 route.

## Independent mathematical review

### Base and boundary values

For each new short terminal-zero helper E, C, D, A, I checked that its
canonical word has odd length, exactly two initial E letters and exactly
two final N letters. Deleting any other letter leaves a canonical even
word with protected EE/NN ends, hence a P child by the accepted lemma.
Both initial-E deletions coincide, and both final-N deletions coincide.
The final-N child is P in every case. The exceptional initial children
are respectively P; fixed H of value 2; the Interface `c=2` child of
value at least 3; and Z with a literal merge to the already proved E.
This proves each helper's mex 1 without a row-family premise.

K has 12 legal operations and 12 distinct children. Its six P children
are D1,D2,D4,D6,M34,M56. The other five nonterminal children have the
specific SG-1 replies to A, C, D, old Y3(3), or its exact conjugate; the
final-deletion child is old P0 of value at least 3. This exhausts the
options. The user-specified base edges are literal:

`X2(6,0) --D7--> S7 --M12--> K`.

No exact positive value is inferred for S7. Its option K=1 is sufficient
to exclude 1 from S7.

### All-parameter tables, collisions and replies

The independently transcribed complete tables have these counts:

| New family, even `c>=2` | Raw operations | Distinct children | Exact duplicates |
|---|---:|---:|---|
| V | 9 | 8 | M12=M23 |
| U | 9 | 8 | M34=M45 |
| R | 10 | 10 | None |
| W | 6 | 6 | None |
| S | 10 | 10 | None |
| T | 11 | 10 | M12=M23 |
| J | 11 | 10 | M34=M45 |
| X | 14 | 14 | None |

Every positive decrement, adjacent merge and final deletion is present.
An exact affine collision calculation excludes any extra coincidence at
`c=2` or at larger even c. Leading-zero trimming is implemented explicitly;
trailing zeros are retained.

For V/U/R/W, every noncentral distinct child is in DFA state 2. Their
remaining child replies by one last-coordinate decrement to the same
family at `c-2`. Their four bases at `c=0` are supplied separately and
in the correct source domains.

For S, the non-P children have the three literal replies to fixed
`(3,1,c)=1`, already proved W_c, and S_(c-2). Its c=0 base is exactly
an OAE ENEN prefix melded with old Y3(1). This uses the specific
terminal-zero lifting theorem, not general preservation of positive SG
values by an OAE prefix.

For T/J, each complete table has eight distinct P children, including the
central-decrement child at c=2. The merge at the right interface reaches
V_(c+1) or U_(c+1), which decrements to the already proved even V_c/U_c.
Their final-deletion children are conjugate to Interface `(1,1,1,2,0)`
of value at least 3 and H=`(1,2,1,1,0)` of value 2, respectively.
Thus the proofs do not need an odd-parameter T/J theorem or induction.

For X, the eight P rows are D2,D4,D6,M12,M34,M56,M67,drop. The other
six children have the stated replies: D1 to S5, D3 to T_c, D5 to J_c,
M23 to R_c, M45 to S_c, and D7 to K through S7 at c=2 or directly to
X_(c-2) at c>=4. The two D7 DFA states are correctly split: 3 at c=2,
8 at every even c>=4. No rejecting DFA state is used to assign a
positive nimber.

### Source domains and well-foundedness

The positive values are imported only in the following exact domains:

| Use | Checked fixed theorem domain |
|---|---|
| R0 and K's Y3(3) reply | Old Lemma 2 with odd d=3,n=3 |
| W0 | Old Lemma 2 with odd d=5,n=1 |
| S0 | Old §3.3, Theorem 3 with OAE S2 and odd d=3,n=1 |
| U0 | Conjugate `(3,1,1,0)`; Four III.4 includes positive odd d=1 |
| S first reply | Four III.4 `(3,1,c)=1` for even c>=2 |
| D's exception and T's terminal child | Interface §4.2 at its included even endpoint c=2 |
| C's exception and J's terminal child | Endpoint equation (1), H=2 |
| K final deletion | Endpoint §4, P0>=3 |
| X first reply | Four II.1, S5=1 |
| Rejected alternate L2 | Interface equation (1), odd parameter 3 |
| Six remaining parent obligations | Fixed Q ledger §19, with D7 removed |
| New V6 consequence | Fixed B6 conditional theorem, premise V=1 |

Conjugations were checked independently by both reversal/E-N interchange
of the canonical word and transposition of the corresponding partition.

The positive dependency order is old inputs; E,C,D,A; K; V,U,R,W; S;
T,J; X. A depends only on earlier E. Each helper induction has a
separate c=0 base and decreases c by two. Main X starts at c=2 and its
inductive reply is used only for c>=4, so its target remains c>=2.
There is no call to X0, forward theorem call, or cycle through the
parent X5 or unresolved D3 witness.

The previously considered alternate L_c is correctly rejected in the
frozen main text. Its c=2 decrement child is exactly conjugate to
`(1,1,1,3,1)=1`, so L2 cannot have value 1. This observation does not
refute X2 and is not used as a positive premise in the accepted proof.

## Executed checker and limits

`check_even6.py` is independently written. It reads the frozen proof
bytes and fixed source blobs by explicit paths and hashes before using
them. The old automaton file is parsed only for its literal transition
and accepting-state data; no old program is imported or executed.

Finite base positions are checked by both the complete composition
operation map and independent boundary-letter deletion. Infinite tables
use affine coordinates `a*h+b` for all integers `h>=0`. Distinctness is
proved by solving the exact linear collision equations, not by choosing
sample parameters. For DFA classification, this checker verifies the
global transformation identity `E^2=E^4` on all 17 states, then uses it
to cover the two exact domains h=0 and h>=1. This is an alternative
independent finite-state justification of the author's EE-orbit method;
it is not a parameter sweep.

The checker was actually executed once from `/tmp` with all input and
output paths explicitly supplied. It exited 0 on 2026-11-30 UTC, and the
captured stdout/stderr and command are in `execution.txt`. The result is
`observations.json`. Its assertion count is diagnostic bookkeeping,
not a measure of mathematical strength.

No SG evaluator, SG recursion, exploratory game-tree expansion, numerical
parameter sweep, old test/certificate execution, or CI run occurred.
The checker guards the new literal tables, moves, exact finite-state
identities and domain arithmetic. Manual source review above supplies the
meaning and allowed domains of the old positive-SG theorems; those old
proofs were not re-proved.

## Citation-only publication corrections

1. In the main note, replace the two occurrences of “Old Theorem 3.3”
   with “Old §3.3, Theorem 3”. Section 3.3 contains Theorem 3.
2. In the base source table, separate the composition move rules from
   the conjugation citation: the word reversal/interchange description
   is explicit in Old §3.2 and the accepted Endpoint §1, rather than
   in Composition §§1–2 alone.

These are nonblocking source-label corrections. Original frozen bytes
must remain archived. A later byte/diff binding of publication copies,
ledger summaries and HANDOFF should be separate from this frozen
mathematical bundle and must not be represented as another mathematical
checker execution.

## Evidence files

- `check_even6.py`: one independent checker for both frozen objects.
- `observations.json`: exact table, reply, domain and dependency observations.
- `source_manifest.json`: accepted source commit and blob hashes.
- `execution.txt`: actual command, working directory, timestamps, exit, stdout and stderr.
- `SHA256SUMS.txt`: hashes of this report and the four evidence files above.
