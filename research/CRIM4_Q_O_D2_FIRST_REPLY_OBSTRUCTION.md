# Q: the first-decrement reply for local O-D2 cannot have value two

**Status:** author draft, pending independent review and verification.
**Fixed accepted input:** `6495f318a05ab106f31f42c5a8a606964a938a08`.
This is a new unbounded obstruction derived from complete legal successors
and old proved values. It is not a finite-value report.

For every odd integer d>=3, define

$$\begin{aligned}
U^{O2}_d&=(1,0,1,0,0,1,d,1,1),\\
W_d&=(1,0,0,1,d,1,1),\\
J_d&=(1,0,0,1,d,2),\\
S_d&=(3,0,0,1,d,1,1).
\end{aligned}$$

Here U^{O2} is the local D2 child of
`O_d=(1,1,1,0,0,1,d,1,1)`. We prove

$$\boxed{G(J_d)=2,\qquad G(W_d)\ne2,\qquad G(S_d)=0
\quad(d\ge3\text{ odd}).}\tag{1}$$

The first-decrement proposal

$$U^{O2}_d\xrightarrow{D1\text{ and leading trim}}W_d$$

is a legal edge but cannot be an SG-2 reply. Likewise, the proposed
first-pair-merge replies from the local O-M12 and O-M23 children both
reach S_d=0 and cannot supply value two. None of these obstructions
assigns a value to its source child or closes an O no-two obligation.

## 1. Exact old contracts and rules

All move indices are local to the displayed tuple. The complete game
operations are positive-coordinate decrement with only leading-zero
trimming, adjacent merge, and deletion of the final coordinate.
Internal and final zeros remain. See `CRIM4_COMPOSITION_GAME.md`,
Sections 1-2.

The following positive values are imported on their exact domains:

| Name | Accepted statement and source |
|---|---|
| BareTwo | `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`, Section 2.4, first paragraph: G(d,2)=2 for every odd d>=3, proved from its complete two-row options. |
| F2 | `CRIM4_Q_TERMINAL_TWO_SUPPORT.md`, Section 2, (6): G(1,0,0,c,1)=2 for every positive even c. The only new use is c=d+1>=4. |
| H | `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, Part II Section 2, (2.2): G(1,0,0,1,c)=1 for every positive odd c. Used at c=d>=3 and c=d+2>=5. |
| Actual W1 | The same Four manuscript, Part II / Part IV (4): G(1,1,1,1,c)=1 for every positive odd c. Used only at c=3. |

Zero statements use the accepted public 17-state P/N automaton,
initial state 0, E/N transitions as transcribed in
`crim4_family_automaton_check.py`, accepting states
`{0,1,2,4,10,14,16}`. Rejection supplies only nonzero status; all
positive values below come from these accepted contracts or the
complete mex proof. The program's literal transition data are parsed
by AST, without executing the old program.

No result in the separately reconstructed O-D3 manuscript is needed.
In particular there is no dependency on its K theorem, and no value
of O, W, S, U^{O2}, or the original parent is an input.

## 2. Complete mex proof that J has value two

J has four positive coordinates 1,4,5,6, five adjacent pairs, and a
last coordinate: ten raw legal operations. Exactly the three zero-block
merges M12=M23=M34 coincide, leaving eight distinct successors.

| Operation(s) in J | Complete successor | DFA state | Complete exclusion of two |
|---|---|---:|---|
| D1 with leading trim | (1,d,2) | 12 | Its D1 reaches (d,2)=2 by BareTwo |
| D4 | (1,0,0,0,d,2) | 2 | P, value 0 |
| D5 | (1,0,0,1,d-1,2) | 2 | P, value 0 |
| D6 | (1,0,0,1,d,1) | 2 | P, value 0 |
| M12,M23,M34 | (1,0,1,d,2) | 2 | P, value 0 |
| M45 | (1,0,0,d+1,2) | 9 | Its D5 gives (1,0,0,d+1,1)=2 by F2 |
| M56 | (1,0,0,1,d+2) | 8 | Exactly 1 by H at positive odd d+2 |
| drop | (1,0,0,1,d) | 8 | Exactly 1 by H at positive odd d |

The first row's reply is a **second** first-coordinate decrement from
its displayed child. It leaves precisely `(d,2)`, whose odd-parameter
lower bound is satisfied. In the M45 row, D5 decrements the last
increment from 2 to 1; its target parameter d+1 is even and at least
4, so there is no substitution of c=2 into a c>=4 theorem.

The four zero rows have their own exact whole-domain identities in
Section 5. At d=3, the D5 child has d-1=2 and is P directly; no
positive theorem at an excluded endpoint is used.

Zero and one both occur in the complete option set, and every option
avoids two. Therefore

$$\boxed{G(J_d)=2\quad(d\ge3\text{ odd}).}\tag{2}$$

This is a direct mex proof for each parameter, not an induction or a
claim extrapolated from a short finite range.

## 3. The W candidate is rigorously excluded

The final two coordinates of W are adjacent 1s. Their legal merge is

$$(1,0,0,1,d,1,1)\xrightarrow{M67}(1,0,0,1,d,2)=J_d.$$

The target has value two by (2), so

$$\boxed{G(W_d)\ne2\quad(d\ge3\text{ odd}).}\tag{3}$$

For the local O-D2 child, the actual first decrement is

$$(1,0,1,0,0,1,d,1,1)
\xrightarrow{D1\text{ and leading trim}}
(1,0,0,1,d,1,1)=W_d.$$

Both resulting leading zeros are removed; all later internal zeros
remain. Equation (3) proves that this candidate cannot supply the
required value-two reply. The fact that W itself has an SG-2 reply
only excludes W from two; it does not exclude its parent U^{O2} from
two. In particular the two-edge chain `U^{O2} -> W -> J` is not a
legal single move from U^{O2} to J.

The actual d=1 endpoint would not support a value-two induction either:

$$W_1=(1,0,0,1,1,1,1)\cong(1,1,1,1,3),\qquad G(W_1)=1.\tag{4}$$

The canonical words are `ENNNENENENEN` and `ENENENENEEEN`;
reverse-and-exchange E,N gives exactly this conjugation. The right-hand
value is the old Four odd-row theorem at c=3. This endpoint calculation
is a fixed theorem application, not an SG computation. It is independent
of, and unnecessary for, the all-d>=3 obstruction (3).

## 4. The common S reply is P on the whole domain

For S the canonical word is

$$uE^dv,\qquad u=\texttt{EEENNNEN},\quad v=\texttt{NENEN}.$$

The literal DFA gives

$$\delta(0,u)=8,\qquad\delta(8,EEE)=5,\qquad
\delta(5,EE)=5,\qquad\delta(5,v)=2.$$

Every odd d>=3 is 3+2k, k>=0, so the displayed EE fixed point proves
that S always ends in accepting state 2. Hence

$$\boxed{G(S_d)=0\quad(d\ge3\text{ odd}).}\tag{5}$$

The proposed common edges from O's two local merge children are

$$\begin{aligned}
(2,1,0,0,1,d,1,1)&\xrightarrow{M12}(3,0,0,1,d,1,1)=S_d,\\
(1,2,0,0,1,d,1,1)&\xrightarrow{M12}(3,0,0,1,d,1,1)=S_d.
\end{aligned}$$

They are legal zero replies, not two replies. No exact value of either
source is concluded. The equality S=W with its first increment increased
by two does not preserve this positive nimber: S is zero, while W is
non-P by its own DFA profile and in any case is excluded from two by (3).
There is no general license to transfer positive values by such an
initial-increment shift.

## 5. Whole-domain profiles and exact affine collisions

For each J successor write its word `u E^(d+b) v`. The following
columns record q=delta(0,u), r=delta(q,E^(3+b)), delta(r,EE)=r, and
s=delta(r,v). Since d=3+2k, these exact transition identities prove all
states for the entire unbounded odd domain.

| J operations | u | q | 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | `EN` | 3 | 3 | 11 | `NEEN` | 12 |
| D4 | `ENNNN` | 7 | 3 | 8 | `NEEN` | 2 |
| D5 | `ENNNEN` | 10 | 2 | 2 | `NEEN` | 2 |
| D6 | `ENNNEN` | 10 | 3 | 4 | `NEN` | 2 |
| M12,M23,M34 | `ENNEN` | 5 | 3 | 8 | `NEEN` | 2 |
| M45 | `ENNN` | 3 | 4 | 9 | `NEEN` | 9 |
| M56 | `ENNNEN` | 10 | 5 | 4 | `N` | 8 |
| drop | `ENNNEN` | 10 | 3 | 4 | `N` | 8 |

For successor collisions, compare all 28 pairs of distinct named rows.
Equal lengths and every coordinate equation are necessary. Each equation
is affine in d; their joint solution sets have empty intersection with
odd d>=3, so no extra collision is omitted. The only repeated operations
are the three zero-block merges explicitly grouped above.

## 6. Progress boundary and author evidence

This note proves one new positive-value family, J=2, and uses it to
refute one candidate reply. It also proves by the accepted P/N automaton
that the proposed common S reply is zero. The three local O exclusions
D2, M12 and M23 remain open. This note removes no row from O's
remaining no-two ledger and changes no original-parent count.

The newly written author checker verifies the full J table (10 raw
operations / 8 distinct children), all 28 affine pair comparisons,
eight J successor profiles plus S's exact fixed-point profile, six
literal edges, and the W1 conjugation. It reads old source bytes at the
pinned commit without running any old test or certificate. No SG
solver, recursive game tree, parameter sweep, or CI is used.

Author structural checks are not an independent verdict or a Lean
formalization. Independent review and fresh verification must assess
these actual mathematical contracts and claims before publication.

### Fixed accepted source hashes

| Path | SHA-256 |
|---|---|
| `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `research/crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| `research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md` | `63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f` |
| `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
