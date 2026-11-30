# Q: an even zero-gap reply excludes the C zero-merge child from two

**Author mathematical manuscript; independent acceptance is separate.**
Fixed accepted input: `ad41ccec394051a4014da064dd8f3180041d728f`.

For even c>=4 define

$$N_c=(1,0,1,0,c),\qquad T_c=(1,0,1,0,c,0,0),\qquad
P_c=(1,0,1,0,c,0,1).$$

We prove

$$\boxed{G(N_c)=2,\quad G(T_c)=1,\quad G(P_c)=2
\qquad(c\ge4\text{ even}).}\tag{1}$$

For every odd d>=3 the actual move

$$G_d=(1,0,1,0,1,d,0,1)\xrightarrow{M56}P_{d+1}$$

therefore proves

$$\boxed{G(G_d)\ne2\quad(d\ge3\text{ odd}).}\tag{2}$$

The position symbol G_d here is local; the function G denotes its
Grundy value. G_d is the common M34/M45/M56 child of
`C_d=(1,0,1,0,0,1,d,0,1)`. No exact value of G_d or C_d is asserted.
The proof uses only old accepted contracts and three complete new
tables. It has no new companion premise or induction.

## 1. Exact source contracts and rules

The rules in `CRIM4_COMPOSITION_GAME.md`, Sections 1-2, are decrement
a positive coordinate, trim only resulting leading zeros, merge
adjacent coordinates by summing them, or drop the final coordinate.
All move indices in a reply refer to its displayed source. Internal
and terminal zeros remain.

Abbreviate `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` by Four and
`CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` by S2. The only imported positive
contracts are:

| Contract | Exact source, full tuple and domain |
|---|---|
| Row pair | Four Part I Section 6, also summarized in Part II (0.1): G(1,1,0,t)=2 for positive odd t and 1 for positive even t. Used at t=c-1>=3 and t=c>=4. |
| First zero rectangle | Four Part III Section 2, the A_t argument following (2.2): G(1,0,t,0)=2 for positive even t. Used at t=c>=4. |
| Three-zero rectangle | `CRIM4_Q_D4_U1_OBSTRUCTION.md`, Section 3, (2): G(1,0,0,0,t,0)=2 for positive even t. Used at t=c>=4. |
| Odd gap rectangle | `CRIM4_Q_LEFT_ZERO_C_REPLY.md`, Section 2, (3): G(1,0,1,0,t,0)=2 for odd t>=3. Used at t=c-1>=3. |
| S2 F | S2 Section 3, (3.1): G(1,1,c,1^q,0,1)=2 for even c>=4 and q>=0. Used only at q=0. |
| S2 terminal-zero one | The same S2 Section 3, the exact terminal-decrement witness preceding its q=0 base: G(1,1,c,0,0)=1 for even c>=4, by its all-P suffix lift with q=0 and k=1. |

In the final contract, the prefix denoted by a hat in S2 is exactly
(1,1). Its terminal-decrement witness is the full tuple displayed
here. We use this already proved specific value; we do not infer
arbitrary preservation of positive values under OAE prefixes.

Zero claims use the accepted literal 17-state DFA, initial state 0,
E/N transition columns, accepting states {0,1,2,4,10,14,16}. Only its
literal data are read from `crim4_family_automaton_check.py`; that old
program is not executed. Rejecting states supply no positive values.

## 2. The short N family equals two

N has three positive coordinates, four adjacent pairs and drop:
eight raw operations and six distinct children.

| Operation(s) | Complete child | Why its value is not two |
|---|---|---|
| D1 and leading trim | (1,0,c) | P, value 0 |
| D3 | (1,0,0,0,c) | P, value 0 |
| D5 | (1,0,1,0,c-1) | M12 reaches (1,1,0,c-1)=2 by the odd row-pair contract |
| M12,M23 | (1,1,0,c) | Exactly 1 by the even row-pair contract |
| M34,M45 | (1,0,1,c) | P, value 0 |
| drop | (1,0,1,0) | P, value 0; fixed word ENNENN |

The central reply is legal at c=4 and uses odd c-1=3. The table
contains zero and one and every child avoids two. Its complete mex
is two, establishing the first formula of (1). No value of an odd N
or of N at c=2 is assumed or needed.

## 3. The terminal-zero T family equals one

T has three positive coordinates, six adjacent pairs and drop:
ten raw operations and six distinct children.

| Operation(s) | Complete child | Why its value is not one |
|---|---|---|
| D1 and leading trim | (1,0,c,0,0) | P, value 0 |
| D3 | (1,0,0,0,c,0,0) | P, value 0 |
| D5 | (1,0,1,0,c-1,0,0) | P, value 0 |
| M12,M23 | (1,1,0,c,0,0) | M23 reaches (1,1,c,0,0)=1 by the exact S2 terminal-zero-one contract |
| M34,M45 | (1,0,1,c,0,0) | P, value 0 |
| M56,M67,drop | (1,0,1,0,c,0) | P, value 0 |

The exceptional child has a single legal move to a value-one
position and therefore is not one. Every other child is zero.
Thus the full table contains zero and excludes one, so G(T_c)=1.
The suffix has two terminal zeros throughout the exceptional reply;
neither is deleted or silently trimmed.

## 4. Complete P mex and the G exclusion

P has four positive coordinates, six adjacent pairs and drop:
eleven raw operations and eight distinct children.

| Operation(s) | Complete child | Why its value is not two |
|---|---|---|
| D1 and leading trim | (1,0,c,0,1) | Drop reaches (1,0,c,0)=2, first zero rectangle |
| D3 | (1,0,0,0,c,0,1) | Drop reaches (1,0,0,0,c,0)=2, three-zero rectangle |
| D5 | (1,0,1,0,c-1,0,1) | Drop reaches (1,0,1,0,c-1,0)=2, odd gap rectangle |
| D7 | T_c=(1,0,1,0,c,0,0) | Exactly 1 by Section 3 |
| M12,M23 | (1,1,0,c,0,1) | M23 reaches (1,1,c,0,1)=2, S2 F |
| M34,M45 | (1,0,1,c,0,1) | M12 reaches the same S2 F tuple (1,1,c,0,1)=2 |
| M56,M67 | (1,0,1,0,c,1) | Drop reaches N_c=2 by Section 2 |
| drop | (1,0,1,0,c,0) | P, value 0 |

Every displayed reply starts in the option written in its row and
is one legal operation. Thus each value-two reply excludes two for
that child, rather than supplying a two-valued option of P itself.
All old calls use c>=4 even or c-1>=3 odd, exactly inside their
stated domains. At the least case c=4 the odd gap call is at 3;
there is no c=2 boundary in this argument.

The complete table supplies zero and one and excludes two everywhere.
Therefore G(P_c)=2. For odd d>=3, G_d's fifth and sixth coordinates
are 1,d; merging them gives exactly P_(d+1). The parameter d+1 is
even and at least four, so this is an actual value-two option of
G_d and proves (2).

## 5. Completeness, domains and evidence boundary

All three tables enumerate every decrement of a positive coordinate,
every adjacent merge and drop. The duplicates are exactly the groups
shown. Comparing all lengths and every affine coordinate equation
for distinct rows yields no collision on even c>=4. There are
respectively 15,15,28 unordered pairs, 58 in total, including the
fixed-versus-variable comparisons in N. No extra collision at c=4
is omitted.

For a variable child write its canonical word u E^(c+b) v. Appendix A
records q=delta(0,u), the actual minimum exponent 4+b,
r=delta(q,E^(4+b)), delta(r,EE)=r, and the final state. Since every
even c>=4 is 4+2n, n>=0, this proves the whole domain. There are
19 variable child profiles and one separate fixed child word.
The fixed word is not counted as a variable EE profile.

The author bookkeeping checks exactly three tables, 29 raw operations,
20 rows summed within tables, 58 pair equations, 19 EE profiles,
one fixed child word and nine literal reply/application edges.
The actual pre-execution scripts, UTC timestamps, argv, exit code
and raw streams are retained in `runs/even_author/`.

No nimber is computed by that bookkeeping. Positive values come from
the exact source contracts and complete mex proofs above. No SG
evaluator, recursive game tree, numerical parameter sweep, old
mathematical checker/certificate or CI is run. Author observations
are not an independent acceptance.

This note excludes one child of C from two and supplies the three
exact supports (1). It proves no value of C, O-local D2, O, the
original parent, general Q or a staircase, and it does not alter
any larger parent count.

## Appendix A. Exact child profiles

### N_even

| Operations | u | q | Minimum exponent | r=EE(r) | v | Final |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENN` | 7 | 4 | 5 | `N` | 2 |
| D3 | `ENNNN` | 7 | 4 | 5 | `N` | 2 |
| D5 | `ENNENN` | 2 | 3 | 4 | `N` | 8 |
| M12,M23 | `ENENN` | 13 | 4 | 12 | `N` | 9 |
| M34,M45 | `ENNEN` | 5 | 4 | 5 | `N` | 2 |
| drop | fixed `ENNENN` | — | — | — | — | 2 |

### T_even

| Operations | u | q | Minimum exponent | r=EE(r) | v | Final |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENN` | 7 | 4 | 5 | `NNN` | 2 |
| D3 | `ENNNN` | 7 | 4 | 5 | `NNN` | 2 |
| D5 | `ENNENN` | 2 | 3 | 4 | `NNN` | 2 |
| M12,M23 | `ENENN` | 13 | 4 | 12 | `NNN` | 9 |
| M34,M45 | `ENNEN` | 5 | 4 | 5 | `NNN` | 2 |
| M56,M67,drop | `ENNENN` | 2 | 4 | 2 | `NN` | 2 |

### P_even

| Operations | u | q | Minimum exponent | r=EE(r) | v | Final |
|---|---|---:|---:|---:|---|---:|
| D1 | `ENN` | 7 | 4 | 5 | `NNEN` | 5 |
| D3 | `ENNNN` | 7 | 4 | 5 | `NNEN` | 5 |
| D5 | `ENNENN` | 2 | 3 | 4 | `NNEN` | 5 |
| D7 | `ENNENN` | 2 | 4 | 2 | `NNN` | 5 |
| M12,M23 | `ENENN` | 13 | 4 | 12 | `NNEN` | 12 |
| M34,M45 | `ENNEN` | 5 | 4 | 5 | `NNEN` | 5 |
| M56,M67 | `ENNENN` | 2 | 4 | 2 | `NEN` | 5 |
| drop | `ENNENN` | 2 | 4 | 2 | `NN` | 2 |

## Appendix B. Fixed accepted source hashes

| Source under research/ | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| `CRIM4_Q_D4_U1_OBSTRUCTION.md` | `144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0` |
| `CRIM4_Q_LEFT_ZERO_C_REPLY.md` | `0afa86c6772847d0ad2301007e89831c67b931c30282121686f103f1b3e41055` |
