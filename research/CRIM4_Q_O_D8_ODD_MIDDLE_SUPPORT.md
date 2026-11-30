# Q: the odd middle reply for O's D8 child

**Author mathematical manuscript, frozen for independent review.**
Accepted-source input: e223fab2ac62853f5fba48fcc040e4f5ea14294a.
All labels below refer to the displayed complete source tuple.

For odd d>=3 define

\[
T_d=(2,1,0,0,d,0,0),\qquad
F_d=(2,1,0,0,d,0,1).
\]

We prove the exact values

\[
\boxed{G(T_d)=1,\qquad G(F_d)=2\quad(d\ge3\text{ odd}).}\tag{1}
\]

This gives two explicitly scoped replies needed by a separate complete
proof of E_d=(2,1,0,0,1,d,0,1). It does not itself assign E a value or
close O-D8.

## 1. Fixed accepted contracts

Game means CRIM4_COMPOSITION_GAME.md, Sections 1-2. A move decrements
one positive increment, trimming only newly leading zero increments;
merges one adjacent pair; or drops the last increment. All internal and
terminal zero increments remain.

DFA means the accepted 17-state classification with literal transition
table in crim4_family_automaton_check.py, initial state 0 and accepting
states {0,1,2,4,10,14,16}. No code in that old module is executed.
Only accepting states yield a zero-value conclusion; a rejecting state
does not specify a positive nimber.

The positive contracts used are exactly:

| Contract name here | Full accepted position and value | Exact domain and source |
|---|---|---|
| Crect_t | G(1,1,0,0,t,0)=2 | Odd t>=3; CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md, Part I Section 6, C-prefix rectangle |
| Kold_t | G(2,0,0,0,t,0)=2 | Odd t>=3; CRIM4_Q_D4_CGAP_OBSTRUCTION.md, Section 4, equation (7) |
| CF_c | G(1,1,0,0,c,0,1)=2 | Even c>=4; Four-left reduction, Part I Section 7, C-prefix F with q=0,k=1 |
| CF_2 | G(1,1,0,0,2,0,1)=2 | Separate fixed base: CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md, Section 3.6 |
| W_t | G(3,0,t,0,1)=2 | Odd t>=3; Four-left reduction, Part I Section 4.3 |
| Wj_t | G(2,1,0,0,t,1)=1 | Odd t>=3; CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md, Section 4.2, equation (4) |

The even CF family and its fixed c=2 base are separate accepted inputs.
No c>=4 theorem is extended to 2 by assumption. Crect, Kold, W and Wj
are called at the unchanged odd parameter d>=3.

## 2. The terminal support has value one

T_d has three positive decrements, six adjacent merges and drop:
ten raw operations and six distinct children.

| Operation(s) | Complete child | DFA final state | Value |
|---|---|---:|---:|
| D1 | (1,1,0,0,d,0,0) | 2 | 0 |
| D2 | (2,0,0,0,d,0,0) | 2 | 0 |
| D5 | (2,1,0,0,d-1,0,0) | 2 | 0 |
| M12 | (3,0,0,d,0,0) | 2 | 0 |
| M23,M34,M45 | (2,1,0,d,0,0) | 2 | 0 |
| M56,M67,drop | (2,1,0,0,d,0) | 2 | 0 |

All six zero assertions hold on the complete odd domain by Section 4.
The complete option-value set is {0}; therefore G(T_d)=1.
There is no smaller-parameter T hypothesis.

## 3. The complete F table has mex two

F_d has four positive decrements, six adjacent merges and drop:
eleven raw operations and eight distinct children.

| Operation(s) | Complete child | DFA final state | Exact value or one actual reply excluding two |
|---|---|---:|---|
| D1 | (1,1,0,0,d,0,1) | 5 | drop reaches Crect_d=(1,1,0,0,d,0)=2 |
| D2 | (2,0,0,0,d,0,1) | 5 | drop reaches Kold_d=(2,0,0,0,d,0)=2 |
| D5 | (2,1,0,0,d-1,0,1) | 5 | D1 reaches CF_(d-1)=(1,1,0,0,d-1,0,1)=2, with the fixed CF_2 base at d=3 |
| D7 | (2,1,0,0,d,0,0) | 5 | Exactly 1 by the complete T proof in Section 2 |
| M12 | (3,0,0,d,0,1) | 5 | M23 reaches W_d=(3,0,d,0,1)=2 |
| M23,M34,M45 | (2,1,0,d,0,1) | 5 | M12 reaches W_d=(3,0,d,0,1)=2 |
| M56,M67 | (2,1,0,0,d,1) | 5 | Exactly 1 by Wj_d |
| drop | (2,1,0,0,d,0) | 2 | Exactly 0 by DFA |

Every displayed reply is one move from that row's child. For example,
M23 merges the two zero coordinates of (3,0,0,d,0,1); M12 instead
merges 2 and 1 in (2,1,0,d,0,1). Both targets are exactly W_d.
No reply is counted as a direct option of F.

For the central D5 row, d-1>=4 is even if d>=5, so the ordinary CF
contract applies. At d=3 the exact target is CF_2, handled by the
separate complete fixed proof in the base-closure source. This is
the actual endpoint, not an inductive extension of F.

Zero occurs through drop and one occurs through both T_d and Wj_d.
The other five children each have a legal move to a position of value
two, so none can have value two. All eight options are covered.
Consequently mex is exactly two, proving G(F_d)=2 on odd d>=3.

## 4. Exact word identities and all-domain distinctness

Write d=3+2n with n>=0. Each child has canonical word u E^(d+b) v.
The table gives q=delta(0,u), the actual least exponent 3+b,
r=delta(q,E^(3+b)), EE(r), and delta(r,v). In every row EE(r)=r,
so the listed final state holds for every n>=0.

### T children

| Operation(s) | u | q | seed | r | EE(r) | v | final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | ENENNN | 10 | 3 | 4 | 4 | NNN | 2 |
| D2 | EENNNN | 2 | 3 | 4 | 4 | NNN | 2 |
| D5 | EENENNN | 5 | 2 | 5 | 5 | NNN | 2 |
| M12 | EEENNN | 2 | 3 | 4 | 4 | NNN | 2 |
| M23,M34,M45 | EENENN | 2 | 3 | 4 | 4 | NNN | 2 |
| M56,M67,drop | EENENNN | 5 | 3 | 8 | 8 | NN | 2 |

### F children

| Operation(s) | u | q | seed | r | EE(r) | v | final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | ENENNN | 10 | 3 | 4 | 4 | NNEN | 5 |
| D2 | EENNNN | 2 | 3 | 4 | 4 | NNEN | 5 |
| D5 | EENENNN | 5 | 2 | 5 | 5 | NNEN | 5 |
| D7 | EENENNN | 5 | 3 | 8 | 8 | NNN | 5 |
| M12 | EEENNN | 2 | 3 | 4 | 4 | NNEN | 5 |
| M23,M34,M45 | EENENN | 2 | 3 | 4 | 4 | NNEN | 5 |
| M56,M67 | EENENNN | 5 | 3 | 8 | 8 | NEN | 5 |
| drop | EENENNN | 5 | 3 | 8 | 8 | NN | 2 |

In each table the duplicate groups are exactly the ones shown.
Different-length rows cannot collide. For every equal-length pair,
equating the complete coordinates gives either a nonzero constant
equation, incompatible affine equations, or a candidate parameter
outside the odd d>=3 domain. All 15 T pairs and 28 F pairs are
excluded; there is no extra collision at d=3.

These are two complete one-layer tables, 21 raw operations, 14
within-table distinct rows, 43 all-domain pair equations, 14 EE
profiles and two complete mex proofs. They are not numerical
parameter samples or globally distinct positions.

## 5. Two exact consequences for E's children

For odd d>=3, the central child of E_d has the actual reply

\[
(2,1,0,0,1,d-1,0,1)
\xrightarrow{M56}(2,1,0,0,d,0,1)=F_d.
\tag{2}
\]

The merged coordinates are 1 and d-1, giving d, so (1) excludes two
from this E child at every odd d>=3, including d=3.

The other E child relevant here has an even central coordinate:

\[
(2,1,0,0,d+1,0,1)
\xrightarrow{D1}(1,1,0,0,d+1,0,1)=CF_{d+1}.
\tag{3}
\]

Here d+1 is even and at least 4, so the ordinary CF contract alone
gives the target value two. This excludes two from that child.

Neither (2) nor (3) assigns an exact value to its source. A separate
complete E table must establish its other exclusions and its zero/one
witnesses before E can supply a value-two reply for O-D8.
This note alone proves no O equality, original D4 closure,
original-parent equality, general Q=3 or staircase formula.

## 6. Source identities and author evidence

All source bytes are read using git show at the fixed input above.

| research source | SHA-256 |
|---|---|
| CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| crim4_family_automaton_check.py | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |
| CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md | ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9 |
| CRIM4_Q_D4_CGAP_OBSTRUCTION.md | b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1 |
| CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md | 1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973 |

The author's bookkeeping is separate from independent acceptance.
It checks only these named one-layer tables, their whole-domain
coordinate equations and word identities, the seven actual replies,
the exact old-source substitutions and the two complete mex arguments.
No SG evaluator, recursive game tree, parameter sweep, old mathematics
checker/certificate or CI is executed.
