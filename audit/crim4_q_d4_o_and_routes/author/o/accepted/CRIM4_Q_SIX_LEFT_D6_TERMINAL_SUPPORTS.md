# Q: eight terminal-zero supports for the original D6 child

**Status:** independently reviewed for the stated scope. See the
[D6 review record](../audit/CRIM4_Q_D6_REVIEW.md) for separate
Reviewer and fresh-context Verifier judgments. Frozen author
statements below are retained as historical provenance; the
current result and remaining obligations are in
[Q Section 26](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#26-complete-zero-gap-replies-close-original-d6-30-november-2026).
The fixed accepted repository source is
`6eacee8f915d56d170e84354bb65e81f395f6e90`.

Every parameter below is an arbitrary odd integer d>=3. Define

\[
\begin{aligned}
V_d&=(1,0,1,0,d,1,0),&J_d&=(2,1,0,d,1,0),\\
P3_d&=(3,0,1,0,d,1,0),&P4_d&=(4,1,0,d,1,0),\\
T1_d&=(1,0,1,1,1,0,d,1,0),\\
T2_d&=(1,1,1,0,1,0,d,1,0),\\
T3_d&=(2,1,1,1,0,d,1,0),\\
T4_d&=(1,1,2,1,0,d,1,0).
\end{aligned}
\]

This note proves the eight unconditional statements

\[
\boxed{G(V_d)=G(J_d)=G(P3_d)=G(P4_d)
=G(T1_d)=G(T2_d)=G(T3_d)=G(T4_d)=1
\quad(d\ge3\text{ odd}).}
\tag{1}
\]

The labels P3 and P4 are local support names. They are not claims
about original-parent move numbers or about any older family bearing
a similar name. T1,T2,T3,T4 supply respectively the final-decrement
replies for the local D2,D4,M12,M34 rows of
H_d=(1^5,0,d,1,1). The complete H theorem is outside this auxiliary
note; no value of H, of X_d(6,2), of general Q, or of a staircase is
assumed here.

## 1. Accepted inputs and exact positive-value calls

The accepted [composition rules](CRIM4_COMPOSITION_GAME.md), Sections
1-2, give all moves: decrement any positive increment, trimming only
leading zeros; merge adjacent increments; delete the final increment.
Internal and trailing zeros remain. Every move label in a reply is
local to the displayed child.

The accepted 17-state P/N DFA is read from the literal `TRANSITIONS`
and the literal set inside `ACCEPTING` in
`crim4_family_automaton_check.py`, through Python AST parsing only.
Its accepting states are {0,1,2,4,10,14,16}. Accepting means SG 0;
a rejecting state alone supplies no exact positive value.

The sole accepted positive-value theorem invoked is
[Old Theorem 3](CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md#33-the-sg-1-lifting-theorem):

\[
G\bigl(\mu\diamond(d,1^n,0)\bigr)=1
\quad(\mu\text{ OAE},\ d\ge3\text{ odd},\ n\ge1\text{ odd}).
\]

Only n=1 and the following two fixed OAE prefixes are used:

| Name | Exact target | Prefix word | Prefix top-to-bottom rows | Prefix left-to-right column heights |
|---|---|---|---|---|
| OldRect | `(2,0,d,1,0)` | `EE NN` | `(2,2)` | `(2,2)` |
| OldS4 | `(1,1,1,1,d,1,0)` | `ENEN ENEN` | `(4,3,2,1)` | `(4,3,2,1)` |

Spaces separate OAE tiles and are not letters. In each prefix every
odd-indexed row length and odd-indexed column height is even, directly
verifying the OAE definition. The suffix in both calls is exactly
Y_d(1)=(d,1,0), with its original odd d>=3. Therefore both targets
have value one, including at d=3. No assertion that an OAE prefix
preserves arbitrary positive values is used.

## 2. Uniform classification and complete-table proof rule

For any child tuple x, write its canonical word as
u E^(d+b) v, where u is the fixed word before its unique variable
increment and v includes the N immediately after that increment.
The profile attached to its row records

\[
q=\delta(0,u),\qquad r=\delta(q,E^{3+b}),\qquad
\delta(r,EE)=r,\qquad s=\delta(r,v).
\]

Since every allowed d is 3+2k with k>=0, the displayed EE fixed point
proves the final state s on the whole domain. Seed exponents are
2,3,4; all are nonnegative. This is an exact finite transition
identity, not parameter sampling.

Each table below lists every positive decrement, every adjacent
merge, and the final deletion. Several operation labels in one row
mean identical affine child tuples. For different rows, equality
would require matching lengths and all coordinate equations
(a_i-a'_i)d+(b_i-b'_i)=0. The new checker solves these equations
exactly: every pair is unequal throughout odd d>=3. Thus the listed
collisions are exhaustive, including at d=3.

The complete mex rule used for each family is the following. A P row
is an option of value zero. Every N row has the displayed single
legal move to a position already known to have value one, so that N
child cannot itself have value one. A zero option exists and no option
has value one; hence the parent has value one.

The dependency order is

\[
\text{OldRect,OldS4};\quad V,J,P3,P4;\quad T1,T2,T3,T4.
\]

There is no induction in d and no dependency on any additional
same-task draft.

## 3. V: `(1,0,1,0,d,1,0)`

Domain: odd d>=3. There are 11 raw operations and 8 distinct children: 7 P and 1 N.

| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,0,d,1,0)` | 2 / p1 | P, hence SG 0 |
| D3 | `(1,0,0,0,d,1,0)` | 2 / p1 | P, hence SG 0 |
| D5 | `(1,0,1,0,d-1,1,0)` | 2 / p2 | P, hence SG 0 |
| D6 | `(1,0,1,0,d,0,0)` | 2 / p3 | P, hence SG 0 |
| M12, M23 | `(1,1,0,d,1,0)` | 9 / p4 | M12 to `(2,0,d,1,0)` = 1 (OldRect) |
| M34, M45 | `(1,0,1,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M56 | `(1,0,1,0,d+1,0)` | 2 / p6 | P, hence SG 0 |
| M67, drop | `(1,0,1,0,d,1)` | 2 / p7 | P, hence SG 0 |

The table contains a P option, and every N option has the stated value-one reply. Thus G(V_d)=1 for every odd d>=3.

## 4. J: `(2,1,0,d,1,0)`

Domain: odd d>=3. There are 10 raw operations and 8 distinct children: 7 P and 1 N.

| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,0,d,1,0)` | 9 / p4 | M12 to `(2,0,d,1,0)` = 1 (OldRect) |
| D2 | `(2,0,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| D4 | `(2,1,0,d-1,1,0)` | 2 / p2 | P, hence SG 0 |
| D5 | `(2,1,0,d,0,0)` | 2 / p3 | P, hence SG 0 |
| M12 | `(3,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M23, M34 | `(2,1,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M45 | `(2,1,0,d+1,0)` | 2 / p6 | P, hence SG 0 |
| M56, drop | `(2,1,0,d,1)` | 2 / p7 | P, hence SG 0 |

The table contains a P option, and every N option has the stated value-one reply. Thus G(J_d)=1 for every odd d>=3.

## 5. P3: `(3,0,1,0,d,1,0)`

Domain: odd d>=3. There are 11 raw operations and 8 distinct children: 8 P and 0 N.

| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(2,0,1,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| D3 | `(3,0,0,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| D5 | `(3,0,1,0,d-1,1,0)` | 2 / p2 | P, hence SG 0 |
| D6 | `(3,0,1,0,d,0,0)` | 2 / p3 | P, hence SG 0 |
| M12, M23 | `(3,1,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M34, M45 | `(3,0,1,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M56 | `(3,0,1,0,d+1,0)` | 2 / p6 | P, hence SG 0 |
| M67, drop | `(3,0,1,0,d,1)` | 2 / p7 | P, hence SG 0 |

The table contains a P option, and every N option has the stated value-one reply. Thus G(P3_d)=1 for every odd d>=3.

## 6. P4: `(4,1,0,d,1,0)`

Domain: odd d>=3. There are 10 raw operations and 8 distinct children: 8 P and 0 N.

| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(3,1,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| D2 | `(4,0,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| D4 | `(4,1,0,d-1,1,0)` | 2 / p2 | P, hence SG 0 |
| D5 | `(4,1,0,d,0,0)` | 2 / p3 | P, hence SG 0 |
| M12 | `(5,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M23, M34 | `(4,1,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M45 | `(4,1,0,d+1,0)` | 2 / p6 | P, hence SG 0 |
| M56, drop | `(4,1,0,d,1)` | 2 / p7 | P, hence SG 0 |

The table contains a P option, and every N option has the stated value-one reply. Thus G(P4_d)=1 for every odd d>=3.

## 7. T1: `(1,0,1,1,1,0,d,1,0)`

Domain: odd d>=3. There are 15 raw operations and 12 distinct children: 11 P and 1 N.

| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,1,0,d,1,0)` | 2 / p1 | P, hence SG 0 |
| D3 | `(1,0,0,1,1,0,d,1,0)` | 2 / p1 | P, hence SG 0 |
| D4 | `(1,0,1,0,1,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| D5 | `(1,0,1,1,0,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| D7 | `(1,0,1,1,1,0,d-1,1,0)` | 2 / p2 | P, hence SG 0 |
| D8 | `(1,0,1,1,1,0,d,0,0)` | 2 / p3 | P, hence SG 0 |
| M12, M23 | `(1,1,1,1,0,d,1,0)` | 9 / p4 | M45 to `(1,1,1,1,d,1,0)` = 1 (OldS4) |
| M34 | `(1,0,2,1,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M45 | `(1,0,1,2,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M56, M67 | `(1,0,1,1,1,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M78 | `(1,0,1,1,1,0,d+1,0)` | 2 / p6 | P, hence SG 0 |
| M89, drop | `(1,0,1,1,1,0,d,1)` | 2 / p7 | P, hence SG 0 |

The table contains a P option, and every N option has the stated value-one reply. Thus G(T1_d)=1 for every odd d>=3.

## 8. T2: `(1,1,1,0,1,0,d,1,0)`

Domain: odd d>=3. There are 15 raw operations and 12 distinct children: 9 P and 3 N.

| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,0,1,0,d,1,0)` | 12 / p8 | D1 to `(1,0,1,0,d,1,0)` = 1 (V) |
| D2 | `(1,0,1,0,1,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| D3 | `(1,1,0,0,1,0,d,1,0)` | 2 / p1 | P, hence SG 0 |
| D5 | `(1,1,1,0,0,0,d,1,0)` | 2 / p1 | P, hence SG 0 |
| D7 | `(1,1,1,0,1,0,d-1,1,0)` | 2 / p2 | P, hence SG 0 |
| D8 | `(1,1,1,0,1,0,d,0,0)` | 2 / p3 | P, hence SG 0 |
| M12 | `(2,1,0,1,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M23 | `(1,2,0,1,0,d,1,0)` | 9 / p9 | M12 to `(3,0,1,0,d,1,0)` = 1 (P3) |
| M34, M45 | `(1,1,1,1,0,d,1,0)` | 9 / p4 | M45 to `(1,1,1,1,d,1,0)` = 1 (OldS4) |
| M56, M67 | `(1,1,1,0,1,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M78 | `(1,1,1,0,1,0,d+1,0)` | 2 / p6 | P, hence SG 0 |
| M89, drop | `(1,1,1,0,1,0,d,1)` | 2 / p7 | P, hence SG 0 |

The table contains a P option, and every N option has the stated value-one reply. Thus G(T2_d)=1 for every odd d>=3.

## 9. T3: `(2,1,1,1,0,d,1,0)`

Domain: odd d>=3. There are 14 raw operations and 12 distinct children: 11 P and 1 N.

| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,1,1,1,0,d,1,0)` | 9 / p4 | M45 to `(1,1,1,1,d,1,0)` = 1 (OldS4) |
| D2 | `(2,0,1,1,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| D3 | `(2,1,0,1,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| D4 | `(2,1,1,0,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| D6 | `(2,1,1,1,0,d-1,1,0)` | 2 / p2 | P, hence SG 0 |
| D7 | `(2,1,1,1,0,d,0,0)` | 2 / p3 | P, hence SG 0 |
| M12 | `(3,1,1,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M23 | `(2,2,1,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M34 | `(2,1,2,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M45, M56 | `(2,1,1,1,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M67 | `(2,1,1,1,0,d+1,0)` | 2 / p6 | P, hence SG 0 |
| M78, drop | `(2,1,1,1,0,d,1)` | 2 / p7 | P, hence SG 0 |

The table contains a P option, and every N option has the stated value-one reply. Thus G(T3_d)=1 for every odd d>=3.

## 10. T4: `(1,1,2,1,0,d,1,0)`

Domain: odd d>=3. There are 14 raw operations and 12 distinct children: 9 P and 3 N.

| Operation(s) | Exact child | State / profile | Exclusion of SG 1 |
|---|---|---|---|
| D1 | `(1,2,1,0,d,1,0)` | 12 / p8 | D1 to `(2,1,0,d,1,0)` = 1 (J) |
| D2 | `(1,0,2,1,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| D3 | `(1,1,1,1,0,d,1,0)` | 9 / p4 | M45 to `(1,1,1,1,d,1,0)` = 1 (OldS4) |
| D4 | `(1,1,2,0,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| D6 | `(1,1,2,1,0,d-1,1,0)` | 2 / p2 | P, hence SG 0 |
| D7 | `(1,1,2,1,0,d,0,0)` | 2 / p3 | P, hence SG 0 |
| M12 | `(2,2,1,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M23 | `(1,3,1,0,d,1,0)` | 9 / p9 | M12 to `(4,1,0,d,1,0)` = 1 (P4) |
| M34 | `(1,1,3,0,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M45, M56 | `(1,1,2,1,d,1,0)` | 2 / p5 | P, hence SG 0 |
| M67 | `(1,1,2,1,0,d+1,0)` | 2 / p6 | P, hence SG 0 |
| M78, drop | `(1,1,2,1,0,d,1)` | 2 / p7 | P, hence SG 0 |

The table contains a P option, and every N option has the stated value-one reply. Thus G(T4_d)=1 for every odd d>=3.

## 11. The shared long-support reply and endpoint accounting

The common N child in the four T tables is

\[
X_d=(1,1,1,1,0,d,1,0).
\]

Its local M45 merges the fourth 1 with the fifth 0 and gives exactly
(1,1,1,1,d,1,0)=OldS4. This is one legal move; its zero is internal
and is removed by that merge. It is not deleted by a normalization
rule. The local M56 would give the same target, but only M45 is used
as the prescribed reply.

Every central decrement row has variable increment d-1>=2 and is
classified P by its displayed seed/EE profile. No positive-value
theorem is called at parameter d-1. All accepted positive-value calls
retain d>=3 odd. Therefore (1) has its full advertised domain,
including d=3, without an endpoint exception.

## Appendix A. Exact DFA profiles

For each row the q value is the state after its own fixed prefix u,
recoverable from the complete child tuple. The machine-readable
ledger additionally records that prefix string for every row.
All profiles have seed parameter m=3.

| Profile | q | Seed E exponent 3+b | r | delta(r,EE) | Exact tail v | Last state |
|---|---:|---:|---:|---:|---|---:|
| p1 | 7 | 3 | 8 | 8 | `NENN` | 2 |
| p2 | 2 | 2 | 2 | 2 | `NENN` | 2 |
| p3 | 2 | 3 | 4 | 4 | `NNN` | 2 |
| p4 | 13 | 3 | 15 | 15 | `NENN` | 9 |
| p5 | 5 | 3 | 8 | 8 | `NENN` | 2 |
| p6 | 2 | 4 | 2 | 2 | `NN` | 2 |
| p7 | 2 | 3 | 4 | 4 | `NEN` | 2 |
| p8 | 9 | 3 | 11 | 11 | `NENN` | 12 |
| p9 | 12 | 3 | 15 | 15 | `NENN` | 9 |

## Appendix B. Provenance and fixed source binding

The new `check_d6_terminal_supports.py` constructs only the complete
one-step tables of the eight named parents above. It applies each
prescribed reply directly, without constructing a child table or
searching for a reply. It checks all listed affine collisions,
row-specific seed/EE identities, reply equalities, earlier-support
dependencies, and the exact two fixed OAE prefixes. It reads the old
DFA only as AST literal data. It contains no SG evaluator, SG
recursion, game-tree expansion, parameter sampling or sweep, and
does not execute any old checker, certificate, test, or CI.

The actual author run exited with code 0 and reported:

```text
{"distinct_children": 80, "families": 8, "literal_nonP_replies": 10, "raw_operations": 100}
Author provenance only: stated symbolic table, collision, DFA, and literal-reply obligations hold. No independent-review conclusion is asserted.
```

The JSON ledger retains every tuple, grouped operation, fixed prefix,
DFA profile, and prescribed reply. Earlier drafting runs and the
rejected OAE-prefix candidate are preserved separately in the author
provenance directory. These author checks guard transcription; the
infinite inference is the EE fixed-point proof and complete mex
argument stated above. Independent review is still required.

Accepted source files at the fixed commit are bound by these SHA-256
digests:

| Accepted source | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
