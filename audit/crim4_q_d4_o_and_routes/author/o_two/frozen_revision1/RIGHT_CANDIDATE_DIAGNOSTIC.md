# Bounded right-side diagnostic for the proposed O=2 proof

**Coauthor diagnostic, not independently reviewed. No O=2 claim.**

Fixed source commit: `629f24039300527772a9952a8ee9517f85623701`.
All imported sources in `accepted/manifest.json` were retrieved by
`git show` and compared byte-for-byte with the working files. No old
mathematical program was executed.

Write P=(1,1,1,0,0,1). The assigned two children of
O_d=(P,d,1,1), odd d>=3, are

$$D_d=(P,d,0,1),\qquad M_d=(P,d+1,1).$$

No unconditional SG-2 reply from D or M was established in this
bounded diagnostic. The parent author proposed a shorter row

$$K_d=(P,d)=(1,1,1,0,0,1,d).$$

If K_d=2 were proved, it would provide the actual drop reply from
O's M89 child `(P,d,2)`. If K_(d+2)=2 were proved, the last merge
M78 in M_d would provide a reply to it. Neither premise is proved
here. Only K's single explicitly named one-step table was opened;
no other new family table was generated.

## 1. Four exact accepted replies in the K table

The positive source contracts are:

| Source | Exact statement used |
|---|---|
| `CRIM4_Q_D4_U2_OBSTRUCTION.md`, (3) | E(c)=(1,0,0,0,1,c) has value 2 at positive odd c. |
| `CRIM4_Q_D4_CGAP_OBSTRUCTION.md`, (6) | L_d=(1,1,0,0,0,d) has value 2 at positive odd d. |
| `CRIM4_Q_SIX_LEFT_D5_M23_REPLY.md`, Section 4.2, (7) | F_d=(1,2,0,1,d) has value 2 at odd d>=3. |
| `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, Part I Section 6 | G(1,1,0,0,c)=2 at positive even c. |

These produce four one-step exclusions of two:

$$\begin{aligned}
(1,1,0,0,0,1,d)&\xrightarrow{D1\text{ and trim}}
(1,0,0,0,1,d)=E(d),\\
(1,1,1,0,0,0,d)&\xrightarrow{D1\text{ and trim}}
(1,1,0,0,0,d)=L_d,\\
(1,2,0,0,1,d)&\xrightarrow{M34}
(1,2,0,1,d)=F_d,\\
(1,1,1,0,0,d+1)&\xrightarrow{D1\text{ and trim}}
(1,1,0,0,d+1).
\end{aligned}$$

The first three use the same odd d>=3; the last uses positive even
c=d+1>=4. Thus all four include d=3 without extending a source domain.

## 2. Complete K table and the exact residual

K has five positive coordinates, six merges and drop: 12 raw operations.
Only M34=M45=M56 coincide, leaving 10 distinct children.

| Move(s) | Exact child | DFA state | Information |
|---|---|---:|---|
| D1 | (1,1,0,0,1,d) | 14 | P, value 0 |
| D2 | A_d=(1,0,1,0,0,1,d) | 5 | OPEN no-two |
| D3 | (1,1,0,0,0,1,d) | 12 | D1 replies to accepted E(d)=2 |
| D6 | (1,1,1,0,0,0,d) | 5 | D1 replies to accepted L_d=2 |
| D7 | B_d=(1,1,1,0,0,1,d-1) | 5 | OPEN no-two; the d-2 candidate needs a valid base |
| M12 | C_d=(2,1,0,0,1,d) | 5 | OPEN no-two |
| M23 | (1,2,0,0,1,d) | 12 | M34 replies to accepted F_d=2 |
| M34,M45,M56 | E_d^*=(1,1,1,0,1,d) | 5 | OPEN no-two |
| M67 | (1,1,1,0,0,d+1) | 12 | D1 replies to accepted even Crow=2 |
| drop | (1,1,1,0,0,1) | 10 | P, value 0 |

Consequently K_d=2 is equivalent to both of the following conditions:

1. A_d, B_d, C_d and E_d^* all avoid two.
2. At least one of the eight non-P children in the table has value one.

The second condition remains essential. Having an SG-2 reply excludes
two from a child; it does not exclude one, and it does not prove one.
No one-valued child of K has been established in this diagnostic.

## 3. The proposed d=1 anchor is not two

The exact conjugation is

$$K_1=(1,1,1,0,0,1,1)\cong(1,1,3,1,1)=X_3(2,2).$$

The canonical word `ENENENNNENEN` reverses and exchanges E/N to
`ENENEEENENEN`, the word of the displayed conjugate.

S2 Section 2.4 gives G(1,1,d,2)=2 for odd d>=3. This domain is also
stated explicitly in `CRIM4_Q_TERMINAL_TWO_SUPPORT.md`, Section 1,
equation (4). Therefore

$$(1,1,3,1,1)\xrightarrow{M45}(1,1,3,2)=2,$$

and hence

$$\boxed{G(K_1)\ne2.}$$

This does not refute K_d=2 at odd d>=3. It does rigorously reject
using K1 as the value-two base of the natural double-decrement
induction. In particular the d=3 central child B3=(P,2) decrements
to K1, whose value is not two; that edge cannot settle B3's no-two
condition. No exact positive value of K1 is assigned.

## 4. Exact full-domain DFA and collision record

For a variable row write its word as u E^(d+b) v. The profile is
q=delta(0,u), r=delta(q,E^(3+b)), delta(r,EE)=r and s=delta(r,v).
For arbitrary d=3+2k, k>=0, these are complete-domain identities.

| Row | u | q | 3+b | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | ENENNNEN | 3 | 3 | 11 | N | 14 |
| D2 | ENNENNNEN | 5 | 3 | 8 | N | 5 |
| D3 | ENENNNNEN | 12 | 3 | 15 | N | 12 |
| D6 | ENENENNNN | 7 | 3 | 8 | N | 5 |
| D7 | ENENENNNEN | 10 | 2 | 2 | N | 5 |
| M12 | EENENNNEN | 5 | 3 | 8 | N | 5 |
| M23 | ENEENNNEN | 12 | 3 | 15 | N | 12 |
| M34,M45,M56 | ENENENNEN | 5 | 3 | 8 | N | 5 |
| M67 | ENENENNN | 3 | 4 | 9 | N | 12 |
| drop | fixed ENENENNNEN | — | — | — | — | 10 |

The accepted initial state is 0 and accepting states are
`{0,1,2,4,10,14,16}`. Rejecting states supply no positive nimber.
The 45 pairs of distinct affine row tuples were checked by their
simultaneous exact coordinate equations over odd d>=3. No additional
collision occurs, including at d=3.

## 5. Direct right-side obstructions and boundary of the diagnostic

Several very short candidate moves from the assigned two children
are P and cannot be SG-2 replies:

- D_d's M78 or M89 produces `(P,d,1)`, P. Its final decrement D9
  produces `(P,d,0,0)`, also P.
- M_d's central decrement D7 produces `(P,d,1)`, P. Its final
  decrement D8 produces `(P,d+1,0)`, P.

For these claims the fixed prefix P has state 10. E^d reaches 4
for odd d>=3, with EE fixing 4; both tails NEN and NNN finish at
state 2. E^(d+1) reaches 2, with EE fixing 2, and tail NN finishes
at state 2. These are direct literal DFA identities, not SG samples.

The longer repair proposals `(P,d-1,0,1)` from D_d and
`(1,1,1,0,0,0,d+1,1)` from M_d have no accepted value-two theorem
identified here. Their prefixes do not justify an automatic use of
the old restricted OAE/finite-prefix F theorems. No tables for these
families were opened and no positive values were guessed.

The diagnostic stops here. The only new complete named table is K.
No recursive SG evaluator, recursive game-tree expansion, parameter
sweep, old mathematical script/test/certificate or CI was run.
`run_01` retains the executed source, exact command, complete stdout,
stderr and true exit status 0. Its six literal reply identities and
one fixed conjugation are bookkeeping, not an independent grade.
