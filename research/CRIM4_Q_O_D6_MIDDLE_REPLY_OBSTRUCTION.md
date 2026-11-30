# Q: the middle-decrement candidate cannot supply the O-D6 value-two reply

**Mathematical manuscript.** Independent acceptance is recorded in the
accompanying audit, not asserted by the author checker.
Fixed repository input: `72d33fcc7e748547fafff40c010b604be76cd7a2`.
The exact new companion premise below must be independently accepted
before the conditional result is promoted.

For every odd integer d>=3, set

$$U_d=(1,1,1,0,0,0,d,1,1),\quad
P_d=(1,0,1,0,0,0,d,1,1),\quad
J_d=(1,0,1,0,0,0,d,2).$$

Here U is the local D6 child of
`O=(1,1,1,0,0,1,d,1,1)`, and P is U's local D2 child.
Under the separately frozen L premise in Section 1, this note proves

$$\boxed{G(J_d)=2,\qquad G(P_d)\ne2\quad(d\ge3\text{ odd}).}\tag{1}$$

The actual value-two reply is `P --M89--> J`. Thus P cannot supply
a value-two option of U. The two-edge chain `U -> P -> J` is not
a single legal move from U to J. No value of U, O, original D4,
the original parent, or general Q is proved here.

## 1. Rules and exact dependency boundary

All indices are local to the displayed tuple. The legal moves are
a positive-coordinate decrement with only leading-zero trimming,
an adjacent merge, and final-coordinate deletion. Internal and
terminal zeros remain. These are the rules in
`CRIM4_COMPOSITION_GAME.md`, Sections 1-2.

Only two positive-nimber contracts are needed:

| Contract | Exact statement, source, and domain |
|---|---|
| Old row L | `CRIM4_Q_D4_CGAP_OBSTRUCTION.md`, Section 3, (6): G(1,1,0,0,0,t)=2 for every positive odd t. The calls below use t=d>=3 and t=d+2>=5. |
| New terminal-two L | Separately frozen `CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md`, Section 4, (4): G(1,1,0,0,0,d,2)=1 for every odd d>=3. Its proof uses four direct short mex arguments and no value of U, P, or J. |

The new companion's SHA-256 is

`dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d`.

Its hash was checked before its mathematical text was read. This
identifies the premise precisely; it is not a claim that the author
has independently certified that premise. Acceptance of (1) requires
independent acceptance of this exact companion statement and the
present proof. No pending terminal-zero T or Y result is used.

Zero values come from the accepted P/N automaton, initial state 0,
columns E,N, accepting states `{0,1,2,4,10,14,16}`, whose literal
table is parsed from `crim4_family_automaton_check.py`. No old
checker is executed. A rejecting state supplies no positive value.

## 2. Two explicit old-row replies

For positive odd t, let

$$E_t=(1,0,1,0,0,0,t).$$

Its first adjacent merge is the literal legal move

$$E_t\xrightarrow{M12}(1,1,0,0,0,t).$$

The target has value two by Old row L, so

$$G(E_t)\ne2\qquad(t\ge1\text{ odd}).\tag{2}$$

Only t=d and t=d+2 are used below. The merge removes exactly the
zero between the initial two 1s; it neither decrements the parameter
nor drops a final coordinate. No exact value of E is assumed.

## 3. Complete direct mex proof for J

J has four positive coordinates, seven adjacent pairs, and a final
coordinate: twelve raw legal operations and eight distinct children.
Exactly the displayed merge groups coincide on the whole domain.

| Operation(s) in J | Complete child | DFA state | Complete exclusion of two |
|---|---|---:|---|
| D1, with leading trim | (1,0,0,0,d,2) | 2 | P, value 0 |
| D3 | (1,0,0,0,0,0,d,2) | 2 | P, value 0 |
| D7 | (1,0,1,0,0,0,d-1,2) | 2 | P, value 0 |
| D8 | (1,0,1,0,0,0,d,1) | 2 | P, value 0 |
| M12,M23 | (1,1,0,0,0,d,2) | 9 | Exactly 1 by the new terminal-two L premise |
| M34,M45,M56,M67 | (1,0,1,0,0,d,2) | 2 | P, value 0 |
| M78 | E_(d+2)=(1,0,1,0,0,0,d+2) | 8 | Its M12 reply has value 2 by (2) |
| drop | E_d=(1,0,1,0,0,0,d) | 8 | Its M12 reply has value 2 by (2) |

The first decrement removes the initial 1 and the following newly
leading zero. The next 1 becomes the first entry, while the original
three later zeros remain. The D3 row retains all five now-internal
zeros. The D7 row uses the actual even parameter d-1>=2; its zero
value follows from its own whole-domain automaton identity, including
d=3. No positive theorem with a higher endpoint is applied there.

The table supplies zero and one, and all eight distinct children
avoid two. Consequently its mex is two:

$$G(J_d)=2\qquad(d\ge3\text{ odd}).\tag{3}$$

This is direct for each parameter. It does not use an induction,
an asserted J1 value, or any larger-current-family conclusion.

## 4. Exact source identification and candidate exclusion

The legal local D2 move of U and final merge of P are

$$U_d\xrightarrow{D2}(1,0,1,0,0,0,d,1,1)=P_d
\xrightarrow{M89}(1,0,1,0,0,0,d,2)=J_d.$$

Only the second edge is an SG-2 reply, by (3). It proves
`G(P_d)!=2`, so P is eliminated as a possible value-two option of U.
It does not prove `G(U_d)!=2` and does not close an O residual row.

For a complete record of this candidate, P's five positive decrements,
eight merges, and deletion give fourteen raw operations and ten
distinct children:

| Operation(s) in P | Complete child | DFA state |
|---|---|---:|
| D1, with leading trim | (1,0,0,0,d,1,1) | 5 |
| D3 | (1,0,0,0,0,0,d,1,1) | 5 |
| D7 | (1,0,1,0,0,0,d-1,1,1) | 5 |
| D8 | (1,0,1,0,0,0,d,0,1) | 5 |
| D9 | (1,0,1,0,0,0,d,1,0) | 5 |
| M12,M23 | (1,1,0,0,0,d,1,1) | 12 |
| M34,M45,M56,M67 | (1,0,1,0,0,d,1,1) | 5 |
| M78 | (1,0,1,0,0,0,d+1,1) | 5 |
| M89 | J_d=(1,0,1,0,0,0,d,2) | 5 |
| drop | (1,0,1,0,0,0,d,1) | 2 |

The last row is zero. All other displayed DFA states are rejecting,
which by itself gives only nonzero status. The mathematical argument
uses only the exact value of the M89 child; no exact P value or other
positive child value is assigned by this inventory.

## 5. Whole-domain DFA identities and exact collisions

For each variable row the canonical boundary word has form
`u E^(d+b) v`. The columns below give

$$q=\delta(0,u),\quad r=\delta(q,E^{3+b}),\quad
\delta(r,EE)=r,\quad s=\delta(r,v).$$

Since every odd d>=3 is 3+2k for k>=0, the EE identity establishes
the stated final state on the full unbounded domain. These are exact
transition identities, not sampled parameter checks.

| J operation(s) | u | q | 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | ENNNN | 7 | 3 | 8 | NEEN | 2 |
| D3 | ENNNNNN | 7 | 3 | 8 | NEEN | 2 |
| D7 | ENNENNNN | 2 | 2 | 2 | NEEN | 2 |
| D8 | ENNENNNN | 2 | 3 | 4 | NEN | 2 |
| M12,M23 | ENENNNN | 13 | 3 | 15 | NEEN | 9 |
| M34,M45,M56,M67 | ENNENNN | 5 | 3 | 8 | NEEN | 2 |
| M78 | ENNENNNN | 2 | 5 | 4 | N | 8 |
| drop | ENNENNNN | 2 | 3 | 4 | N | 8 |

| P operation(s) | u | q | 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | ENNNN | 7 | 3 | 8 | NENEN | 5 |
| D3 | ENNNNNN | 7 | 3 | 8 | NENEN | 5 |
| D7 | ENNENNNN | 2 | 2 | 2 | NENEN | 5 |
| D8 | ENNENNNN | 2 | 3 | 4 | NNEN | 5 |
| D9 | ENNENNNN | 2 | 3 | 4 | NENN | 5 |
| M12,M23 | ENENNNN | 13 | 3 | 15 | NENEN | 12 |
| M34,M45,M56,M67 | ENNENNN | 5 | 3 | 8 | NENEN | 5 |
| M78 | ENNENNNN | 2 | 4 | 2 | NEN | 5 |
| M89 | ENNENNNN | 2 | 3 | 4 | NEEN | 5 |
| drop | ENNENNNN | 2 | 3 | 4 | NEN | 2 |

Every pair of distinct named rows was compared by exact coordinate
equations. Different lengths preclude equality; for equal lengths,
the affine equations have no joint solution in odd d>=3. Hence the
listed duplicate groups are complete, with no hidden d=3 collision.
The accompanying author observations record 26 legal operations,
18 distinct children, all 73 row-pair comparisons, 18 uniform DFA
profiles and four specified legal source/reply edges. They identify
source bytes and the frozen companion hash, and contain no SG
evaluator, recursive game tree or parameter sweep.
