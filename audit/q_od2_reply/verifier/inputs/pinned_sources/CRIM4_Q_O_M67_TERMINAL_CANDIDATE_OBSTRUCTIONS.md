# Q: two terminal candidates inside O-M67 cannot have value two

**Mathematical manuscript.** Fixed accepted repository input:
`40ef6b9aef3663d4e1efbb1dd70541d7291ef0de`.
Independent acceptance is a separate task. The author bookkeeping
does not certify its own proof.

For positive odd t and positive even c define

$$A_t=(1,0,1,0,0,t,1),\qquad B_c=(1,0,1,0,0,c,2).$$

The exact new support formulas are

$$\boxed{G(A_t)=2\quad(t\ge1\text{ odd}),\qquad
G(B_c)=2\quad(c\ge2\text{ even}).}\tag{1}$$

For the actual O-M67 child

$$V_c=(1,1,1,0,0,c,1,1),\qquad c\ge4\text{ even},$$

its local terminal-merge candidates satisfy

$$\boxed{G(1,1,1,0,0,c+1,1)\ne2,\qquad
G(1,1,1,0,0,c,2)\ne2.}\tag{2}$$

Each candidate has its own D2 reply to a value-two family in (1).
These are two-edge paths from V and do not prove G(V)!=2. No
O=2, original-parent value or general Q result is assumed or concluded.

## 1. Exact inputs and dependence boundary

The legal moves are those in `CRIM4_COMPOSITION_GAME.md`, Sections
1-2: positive-coordinate decrement with leading-zero trimming only,
adjacent merge, and final-coordinate deletion. Internal and final
zeros remain. All operation indices are local.

| Contract | Exact positive assertion, source and domain |
|---|---|
| Actual odd terminal-two bases | `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`, Section 2.4: G(t,2)=G(1,1,t,2)=2 for odd t>=3. Both fixed uses below are at t=3. |
| F2 odd | `CRIM4_Q_TERMINAL_TWO_SUPPORT.md`, Section 2, (6): G(1,0,0,t,1)=1 for every positive odd t. |
| F4 odd | `CRIM4_Q_D4_U1_OBSTRUCTION.md`, Section 4, (5): G(1,0,0,0,0,t,1)=1 for every positive odd t. |
| T4 even | Already accepted `CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md`, Section 3, (3): G(1,0,0,0,0,c,2)=1 for every even c>=2, including its explicit c=2 argument. |
| New T2 even | The separately frozen companion `CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md`, Section 2, (2): G(1,0,0,c,2)=1 for every even c>=2. |

The new companion hash is

`e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e`.

It was hashed before use; acceptance of the B assertion requires
independent acceptance of this exact companion. Its proof does not
use A, B or any value of V. The already accepted T4 file has hash

`dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d`.

For zero values we use only the literal adopted 17-state DFA in
`crim4_family_automaton_check.py`: start 0, columns E,N, accepting
states {0,1,2,4,10,14,16}. Its program is not executed. Rejecting
states are never assigned positive nimbers.

## 2. The actual A1 base and a fixed deletion target

Conjugation preserves the game and G. Its boundary-word operation
reverses the word and exchanges E with N. The actual identities are

$$A_1=(1,0,1,0,0,1,1)\cong(1,1,3,2),\qquad
Q_*=(1,0,1,0,0)\cong(3,2).$$

Both right-hand positions have value two by the accepted Section
2.4 contracts at parameter 3. Thus

$$G(A_1)=G(Q_*)=2.\tag{3}$$

The first pair of words is `ENNENNNENEN` and `ENENEEENEEN`;
the second pair is `ENNENNN` and `EEENEEN`. These are literal
conjugations, not numerical evaluations or zero-parameter aliases.

## 3. Strict odd-parameter induction for A=2

For odd t>=3, A has four positive-coordinate decrements, six
adjacent merges and one final deletion: eleven raw operations and
eight distinct children.

| Operation(s) | Complete child | Exclusion of value two |
|---|---|---|
| D1, with leading trim | (1,0,0,t,1) | Exactly 1 by F2 odd |
| D3 | (1,0,0,0,0,t,1) | Exactly 1 by F4 odd |
| D6 | (1,0,1,0,0,t-1,1) | Its D6 reaches A_(t-2)=2 by induction |
| D7 | (1,0,1,0,0,t,0) | P, value 0 |
| M12,M23 | (1,1,0,0,t,1) | P, value 0 |
| M34,M45,M56 | (1,0,1,0,t,1) | P, value 0 |
| M67 | (1,0,1,0,0,t+1) | P, value 0 |
| drop | (1,0,1,0,0,t) | Its drop reaches the actual Q_*=2 from (3) |

Induct on (t-1)/2, starting at the actual A1 in (3). In the
central row the source parameter t-1 is at least 2, so its second
decrement is legal and reaches the smaller positive odd t-2.
The t=3 step reaches precisely A1. No value is assumed for the
even-parameter central child; its own option of value two suffices.

The canonical-word profiles in Section 6 prove every zero row
on the whole domain. A zero and a one occur, and every child
avoids two. Complete mex therefore establishes

$$G(A_t)=2\quad(t\ge1\text{ odd}).\tag{4}$$

In particular, for even c>=2 the literal move

$$(1,0,1,0,0,c,1)\xrightarrow{D6}A_{c-1}$$

shows that this even source is not of value two. At c=2 this
uses the same real A1 base. No exact even value of A is asserted.

## 4. Complete direct proof for B=2

For even c>=2, B has four positive-coordinate decrements, six
adjacent merges and one final deletion: eleven raw operations and
eight distinct children.

| Operation(s) | Complete child | Exclusion of value two |
|---|---|---|
| D1, with leading trim | (1,0,0,c,2) | Exactly 1 by the new T2 companion |
| D3 | (1,0,0,0,0,c,2) | Exactly 1 by accepted T4 even |
| D6 | (1,0,1,0,0,c-1,2) | P, value 0, including c=2 |
| D7 | (1,0,1,0,0,c,1) | D6 reaches A_(c-1)=2 by (4) |
| M12,M23 | (1,1,0,0,c,2) | P, value 0 |
| M34,M45,M56 | (1,0,1,0,c,2) | P, value 0 |
| M67 | (1,0,1,0,0,c+2) | P, value 0 |
| drop | (1,0,1,0,0,c) | P, value 0 |

The central zero child at c=2 has the actual parameter 1 and
is covered by its seed/EE identity below. The two positive
contracts both include c=2. The only A call is at the positive
odd c-1, so the least case uses A1, not an unproved extension.

The complete option list contains zero and one and excludes two,
proving directly

$$G(B_c)=2\quad(c\ge2\text{ even}).\tag{5}$$

## 5. Literal candidate obstruction and exact scope

For the relevant even c>=4, the source/candidate/reply edges are

$$\begin{aligned}
V_c&\xrightarrow{M67}(1,1,1,0,0,c+1,1)
\xrightarrow{D2}A_{c+1},\\
V_c&\xrightarrow{M78}(1,1,1,0,0,c,2)
\xrightarrow{D2}B_c.
\end{aligned}$$

In each D2 step the second 1 becomes an internal zero; it is not
trimmed. The first line uses positive odd c+1>=5 in (4), and the
second uses even c>=4 in (5). Both are within the proved domains.

It follows that neither displayed terminal candidate can itself
have value two, proving (2). Each value-two reply originates at
the candidate, not at V. Consequently this note does not close
O-M67 and does not prove O=2 or any original-parent equality.

## 6. Whole-domain identities and complete collision checks

For A's table write t=3+2n, n>=0; for B's table write c=2+2n.
Each child has word u E^(parameter+b) v. The appended profile
records q=delta(0,u), the state r after the minimum E exponent,
delta(r,EE)=r, and the suffix state. Hence each zero assertion
holds over its entire stated parity domain. The minimum exponents
are 2 for A's table and 1 for B's table. The actual A1 base is
handled separately by the exact conjugation in Section 2.

The two merge groups are literally identical full tuples. Every
other distinct pair is separated by tuple length or by an
inconsistent affine coordinate equation, or has its only possible
solution outside the domain. All 56 pairs are solved exactly in
the author ledger, with no additional endpoint collision.

The two actual conjugations and all displayed induction, deletion
and candidate-chain edges are also recorded. No recursive game
evaluation, parameter sweep, old checker execution, or CI is used.

## 7. Complete canonical-word profiles
A uses t=3+2n; B uses c=2+2n. Every recorded run state is fixed by EE.
| Table/operations | u | q | Minimum exponent | r=delta(r,EE) | v | Final state |
|---|---|---:|---:|---:|---|---:|
| A D1 | `ENNN` | 3 | 3 | 11 | `NEN` | 9 |
| A D3 | `ENNNNN` | 3 | 3 | 11 | `NEN` | 9 |
| A D6 | `ENNENNN` | 5 | 2 | 5 | `NEN` | 8 |
| A D7 | `ENNENNN` | 5 | 3 | 8 | `NN` | 2 |
| A M12,M23 | `ENENNN` | 10 | 3 | 4 | `NEN` | 2 |
| A M34,M45,M56 | `ENNENN` | 2 | 3 | 4 | `NEN` | 2 |
| A M67 | `ENNENNN` | 5 | 4 | 5 | `N` | 2 |
| A drop | `ENNENNN` | 5 | 3 | 8 | `N` | 5 |
| B D1 | `ENNN` | 3 | 2 | 9 | `NEEN` | 9 |
| B D3 | `ENNNNN` | 3 | 2 | 9 | `NEEN` | 9 |
| B D6 | `ENNENNN` | 5 | 1 | 8 | `NEEN` | 2 |
| B D7 | `ENNENNN` | 5 | 2 | 5 | `NEN` | 8 |
| B M12,M23 | `ENENNN` | 10 | 2 | 2 | `NEEN` | 2 |
| B M34,M45,M56 | `ENNENN` | 2 | 2 | 2 | `NEEN` | 2 |
| B M67 | `ENNENNN` | 5 | 4 | 5 | `N` | 2 |
| B drop | `ENNENNN` | 5 | 2 | 5 | `N` | 2 |

## 8. Fixed accepted-source hashes
| Repository path | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| `research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md` | `63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f` |
| `research/CRIM4_Q_D4_U1_OBSTRUCTION.md` | `144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0` |
| `research/CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md` | `dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d` |
