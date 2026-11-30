# Fresh Verifier report: first-decrement obstruction for local O-D6

## Verdict

**Accept on the stated domains, relative to the fixed accepted repository. No P0, P1 or P2 defect was found in this frozen mathematical manuscript.**

Frozen artifact: `CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md`, SHA-256 `c7e6df9c3f4b0cd2e80b2ffaea771cc7c443b62d37c3ff83205c4b7b66237055`. The hash was checked before reading. The repository input is commit `72d33fcc7e748547fafff40c010b604be76cd7a2`; all seven specified source hashes match the fixed bytes and the working files at the final verification run.

The main accepted conclusion is

\[
G(T_d)=2,\quad T_d=(1,1,0,0,0,d,1,0),\qquad
G(Y_d)\ne2,\quad Y_d=(1,1,0,0,0,d,1,1)
\]

for every odd d>=3. The exact response is Y's local D8 to T. The note also proves its stated finite list of double-zero supports, even A3=2, and the odd A4!=2 obstruction. It does not itself prove U^(O6)!=2, close an O residual row, or assign a value to original D4 or general Q. The separately checked fifth manuscript subsequently closes U by a different actual reply; that is not an input here.

The verification is independent of Reviewer materials, author code and author exploration. No old checker, SG evaluator, recursive game tree, parameter sweep or CI was used. Only literal old DFA data were parsed by AST.

## Independent table and transition observations

The portable verifier independently generated all legal operations for the eleven stated table instances. For the four D_k family types it constructed the closed-form four-child rule separately and also checked the manuscript's explicit local-label table for each k=1,2,3,4. It did not extend the claim to arbitrary k.

| Table instance | Raw operations | Distinct rows | Pair comparisons |
|---|---:|---:|---:|
| H even>=4 | 4 | 2 | 1 |
| D1 odd | 7 | 4 | 6 |
| D2 actual c=2 | 8 | 4 | 6 |
| D2 odd | 8 | 4 | 6 |
| D2 even>=4 | 8 | 4 | 6 |
| D3 odd | 9 | 4 | 6 |
| D4 actual c=2 | 10 | 4 | 6 |
| D4 odd | 10 | 4 | 6 |
| D4 even>=4 | 10 | 4 | 6 |
| A3 even>=2 | 10 | 6 | 15 |
| T odd | 12 | 8 | 28 |
| Total | 96 | 48 | 92 |

All raw labels, full tuples and duplicate groups match. Every pair of distinct named children is separated over its complete domain by length or incompatible affine equations. In the two fixed c=2 tables, comparisons are literal fixed-tuple comparisons. No extra endpoint collision occurs.

All 40 variable table profiles and eight fixed-word rows agree with independently derived DFA computations. There is no nontrivial EE transient in these profiles. The direct P assertions for H at odd c>=3 and D1/D3 at even c>=2 were also independently derived from their literal tuple words.

For A3's central predecessor at c=2, the run exponent is exactly 1 after prefix `ENNNN`, giving run state 8; EE fixes 8, and suffix `NENN` ends at accepting state 2. Thus the claimed even range really starts at 2. It is not inferred from a c>=4 result.

All eight response/source obligations identified by the manuscript were checked; the final code also records the redundant A4 response separately from its T-table occurrence for clarity. These are scoped edge assertions, not a claim that every recorded occurrence is a different graph edge.

## Actual boundaries and conjugations

Four fixed conjugations were independently checked both by reverse/exchange boundary words and by conjugating the finite partition:

| Actual source | Exact conjugate | Use |
|---|---|---|
| H(2)=(2,0,0) | (3,0) | Accepted odd two-row rectangle gives value 2 |
| D2(1)=(1,0,0,1,0,0) | (3,3) | Source word has accepting DFA state 10, hence value 0 |
| D4(1)=(1,0,0,0,0,1,0,0) | (3,5) | Source word has accepting DFA state 10, hence value 0 |
| A4(1)=(1,0,0,0,0,1,1,0) | (2,1,5) | Old Four II (4.2) applies at odd t=5, giving diagnostic value 2 |

In particular the proof never assigns H(2)=1 or D2(1)=D4(1)=2. Those false substitutions would invalidate the recurrences, and the frozen text correctly avoids both.

For D0(d), the independent symbolic word-block check gives

\[
E\,N\,E^d\,N^3\quad\longmapsto\quad E^3\,N^d\,E\,N.
\]

The latter is exactly `(3,0^(d-1),1)`. Bare F is invoked with leading increment 3, k=d-1>=2 even and q=0, so a+k=d+2 is odd. These are its actual source hypotheses. The identity is symbolic in d, not checked on a finite parameter list.

## The two strict inductions

H is zero for every odd c>=3 by its uniform DFA identity. Its actual c=2 value is 2 as above; for even c>=4 both distinct options are zero, so H=1. D0 odd=2 follows from the symbolic conjugation. D1 and D3 even are directly P and do not require their odd cases.

D1 odd has complete child values `(0,0,2,0)` from H, its even P predecessor, D0 and the old odd R1 theorem. Hence D1 odd=1.

For D2, the actual c=2 complete child values are `(2,0,0,1)`: H(2)=2, D2(1)=0, D1(2)=0 and old R2(2)=1. Therefore the base value is 3. At odd c>=3 the complete values are `(0,3,1,3)`, giving value 2; at even c>=4 they are `(1,2,0,1)`, giving value 3. The only same-family call is the actual central decrement from c to c-1. Rank c-2 decreases by one, and c=3 calls exactly D2(2)=3.

D3 odd now has complete values `(0,0,2,0)`, hence value 1, using the already established D2 odd theorem. D4 repeats the valid alternating argument only after D3 is known: actual D4(1)=0, actual c=2 option values `(2,0,0,1)` and therefore value 3, then the same odd/even option-value lists and strict c-1 descent. Its c=3 step calls exactly D4(2)=3.

Thus the dependency order is H and D0, D1, D2, D3, D4; no step assumes the later T or Y conclusion. The odd value-two formulas for D2 and D4 start at 3 and are never extended to c=1.

## A3 and T

Even A3(c) has P children in D1, D5, D6 and M56, a zero-merge child with a legal drop to old F2(c)=2, and its M67/drop child is exactly old F3(c)=1. The complete table supplies zero and one and excludes two, proving A3=2 for every even c>=2.

The odd A4(d) candidate has the literal D7 option B=D4(d)=2, proving A4!=2 for d>=3 despite its true diagnostic A4(1)=2. The diagnostic base is not needed to prove T.

In T's complete table, D1 is zero. The M12 and zero-merge children equal one by the old theorem only for its specified suffix `(d,1,0)`, with odd d>=3 and n=1. The two prefixes were checked by the OAE definition as well as by their tile words:

| Prefix | Word/tile decomposition | Top-to-bottom rows | Column heights |
|---|---|---|---|
| (2,0,0,0) | EE NN NN | (2,2,2,2) | (4,4) |
| (1,1,0,0) | ENEN NN | (2,2,2,1) | (4,3) |

Every odd-indexed row length and odd-indexed column height is even. Hence both satisfy the exact old OAE-Y theorem. No general preservation rule for positive nimbers is assumed.

All other T children have literal one-step value-two replies: D2 and D7 to B(d); the central child to A3(d-1), including even 2; M67 to old R3(d+1), an even parameter at least 4; and M78/drop to old F3(d), odd at least 3. The prefixes, zero counts and retained final zeros match the claimed targets. Thus T has zero and one options and every option avoids two, proving T=2 without any T induction or T1 assumption.

Finally, U's local D1 with leading trim is exactly Y, and Y's local D8 changes the final 1 to 0, giving T. Only the second edge proves Y!=2. The two-edge chain does not itself prove U!=2.

## Source domains and reproducible evidence

The accepted R1/R2, R3/R4, F2/F3 formulas were checked at their fixed source declarations, including every c=1 or c=2 boundary used. The old rectangle use is the positive odd width 3. The diagnostic `(2,1,t)` use is t=5, inside odd t>=3. Bare F and OAE Y were read with their exact hypotheses, and the two concrete prefixes were independently validated.

The final explicit-argument `verify_all.py` run exited 0 with empty stderr. Per-table tuples, all 92 pair equations, all profile states, four fixed conjugations, the symbolic D0 identity, two OAE checks and both rank certificates are retained in `final_run/observations.json`. Source, code, reports and execution artifacts are separately hashed in `SHA256SUMS_FINAL.txt`.
