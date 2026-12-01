# Q: a new one-valued support and two exact residual conditions for terminal-D2

**Author draft, not independently accepted.** Fixed old-input commit:
`afde3ffa4f9a7a2ece4b8443ca409950665c5148`.
This is a later, separate manuscript from the frozen B/T support. It must
not be silently added to that earlier manuscript's accepted scope.

For odd d>=3 define the complete local tuples

\[
\begin{aligned}
R_d&=(1,1,0,1,1,1,d,1,0),\\
U_d&=(1,0,0,1,1,1,d,1,0),\\
H_d&=(1,0,0,1,0,0,d,1,0),\\
J_d&=(1,0,0,2,1,d,1,0),\\
E_d&=(1,0,0,1,1,d+1,1,0).
\end{aligned}
\]

Here U is exactly R's D2 option. The results of this draft are

\[
\boxed{G(H_d)=1\qquad(d\ge3\text{ odd})} \tag{1}
\]

and the pointwise conditional equivalence

\[
\boxed{G(U_d)=1\iff G(J_d)\ne1\text{ and }G(E_d)\ne1
\qquad(d\ge3\text{ odd}).} \tag{2}
\]

Neither residual inequality in (2) is proved here. The draft does not
assert U=1, U!=2, R=2, or closure of original D3. It supplies a short
exact support and leaves two explicit, correctly quantified obligations.
In particular a value-one reply from J or E would prove its inequality,
whereas assigning it value one would invalidate the proposed U=1 route.

## 1. Rules and exact old contracts

Legal moves are the complete composition-game rules: decrement one
positive coordinate and trim only newly leading zeros; merge adjacent
coordinates; or delete the last coordinate. Internal and final zeros
are retained. Operation indices refer to the tuple beside them.

The only exact positive old contracts needed are:

| Contract | Exact tuple, value and domain | Source |
|---|---|---|
| BareY | G(d,1,0)=1 for every odd d>=3 | `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Lemma 2, n=1 |
| S2Y | G(1,1,d,1,0)=1 for every odd d>=3 | Same file, Theorem 3, exact OAE prefix (1,1) and n=1 |
| V | G(1,0,1,0,d,1,0)=1 for every odd d>=3 | `CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md`, Section 3 and equation (1) |

For the S2Y call, the prefix's top-to-bottom row lengths and left-to-right
column heights are both (2,1); its odd-indexed entries are even, so it
is OAE. Its word is ENEN. The suffix is precisely (d,1,0), and no
positive-value preservation theorem for arbitrary prefixes is invoked.
All three calls keep the unchanged odd parameter d>=3, including d=3.

Zero values use only the accepted 17-state P/N DFA, with start state 0,
E,N columns and accepting set {0,1,2,4,10,14,16}. Only the literal
TRANSITIONS and ACCEPTING data are parsed from the old checker; it is
never executed. A rejecting state gives no positive Grundy value.

The positive dependency order is Old BareY/V -> H -> the U D5 exclusion.
The U D1 exclusion independently uses Old S2Y. No step assumes U, R,
the original-D3 child, or any unresolved larger-parent equality. There
is no induction and no assumed parameter-1 base.

## 2. Complete H table and exact mex one

H has four positive coordinates (1,4,7,8), eight adjacent pairs and drop:
thirteen raw operations. Exactly the three duplicate groups displayed
below occur, leaving eight distinct children.

| H operation(s) | Complete child | Exact value or one-move exclusion of one |
|---|---|---|
| D1 with leading trim | (1,0,0,d,1,0) | D1 with leading trim -> BareY=(d,1,0)=1 |
| D4 | (1,0,0,0,0,0,d,1,0) | 0 |
| D7 | (1,0,0,1,0,0,d-1,1,0) | 0 |
| D8 | (1,0,0,1,0,0,d,0,0) | 0 |
| M12,M23,M34 | (1,0,1,0,0,d,1,0) | 0 |
| M45,M56,M67 | (1,0,0,1,0,d,1,0) | M12 -> V=(1,0,1,0,d,1,0)=1 |
| M78 | (1,0,0,1,0,0,d+1,0) | 0 |
| M89,drop | (1,0,0,1,0,0,d,1) | 0 |

The first response decrements the child's first 1. Its newly leading
zero and two following zeros are all trimmed, leaving exactly (d,1,0).
The second response merges the child's initial 1 with its next zero,
removing exactly one zero and yielding the stated old V tuple.
Both are legal single moves. Thus the two indicated children cannot
have value one. Every other child is zero by the full-domain identities
in Section 4. A zero option exists and all options avoid one, proving
G(H_d)=1. The exact value of either nonzero child is unnecessary.

## 3. Complete U table and the two remaining conditions

U has six positive coordinates (1,4,5,6,7,8), eight adjacent pairs and
drop: fifteen raw operations. Exactly M12=M23=M34 and M89=drop
coincide, leaving twelve distinct children.

| U operation(s) | Complete child | Information relevant to exclusion of one |
|---|---|---|
| D1 with leading trim | (1,1,1,d,1,0) | D1 with leading trim -> S2Y=(1,1,d,1,0)=1 |
| D4 | (1,0,0,0,1,1,d,1,0) | 0 |
| D5 | (1,0,0,1,0,1,d,1,0) | D6 -> H_d=1 by Section 2 |
| D6 | (1,0,0,1,1,0,d,1,0) | 0 |
| D7 | (1,0,0,1,1,1,d-1,1,0) | 0 |
| D8 | (1,0,0,1,1,1,d,0,0) | 0 |
| M12,M23,M34 | (1,0,1,1,1,d,1,0) | 0 |
| M45 | J_d=(1,0,0,2,1,d,1,0) | OPEN: G(J_d)!=1 |
| M56 | (1,0,0,1,2,d,1,0) | 0 |
| M67 | E_d=(1,0,0,1,1,d+1,1,0) | OPEN: G(E_d)!=1 |
| M78 | (1,0,0,1,1,1,d+1,0) | 0 |
| M89,drop | (1,0,0,1,1,1,d,1) | 0 |

The U D5 child's sixth coordinate is an actual 1. Decrementing it
retains the zero and gives exactly H, including the two zeros directly
before d. This is an actual one-valued reply from that child, not a
one-valued direct option of U. The U D1 child similarly has a legal
old one-valued reply. Hence these two rows avoid one.

Eight other rows are zero. Consequently the complete option set has
zero, and it omits one exactly when both J and E avoid one. This proves
(2) in both directions. It also gives the precise negation

\[
G(U_d)\ne1\iff G(J_d)=1\text{ or }G(E_d)=1.\tag{3}
\]

The equivalence concerns a fixed arbitrary odd d>=3. A whole-domain
U=1 result would require both residual inequalities over that entire
domain. No smaller-U premise or induction can remove either row here.
The even coordinate in E is d+1>=4, but no even positive-value theorem
is assigned to E merely from that fact.

## 4. Whole-domain DFA profiles

For each row write its word u E^(d+b) v. The profile gives
q=delta(0,u), e=3+b, r=delta(q,E^e) and final s=delta(r,v).
Every displayed r satisfies delta(r,EE)=r. Thus for arbitrary
d=3+2n, n>=0, the same final state follows exactly, without sampling
any numerical parameter. The least central exponent is the actual 2.

### H

| Operation(s) | u | q | e | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | ENNN | 3 | 3 | 11 | NENN | 12 |
| D4 | ENNNNNN | 7 | 3 | 8 | NENN | 2 |
| D7 | ENNNENNN | 10 | 2 | 2 | NENN | 2 |
| D8 | ENNNENNN | 10 | 3 | 4 | NNN | 2 |
| M12,M23,M34 | ENNENNN | 5 | 3 | 8 | NENN | 2 |
| M45,M56,M67 | ENNNENN | 13 | 3 | 15 | NENN | 9 |
| M78 | ENNNENNN | 10 | 4 | 2 | NN | 2 |
| M89,drop | ENNNENNN | 10 | 3 | 4 | NEN | 2 |

### U

| Operation(s) | u | q | e | r=delta(r,EE) | v | s |
|---|---|---:|---:|---:|---|---:|
| D1 | ENENEN | 3 | 3 | 11 | NENN | 12 |
| D4 | ENNNNENEN | 5 | 3 | 8 | NENN | 2 |
| D5 | ENNNENNEN | 12 | 3 | 15 | NENN | 9 |
| D6 | ENNNENENN | 7 | 3 | 8 | NENN | 2 |
| D7 | ENNNENENEN | 10 | 2 | 2 | NENN | 2 |
| D8 | ENNNENENEN | 10 | 3 | 4 | NNN | 2 |
| M12,M23,M34 | ENNENENEN | 5 | 3 | 8 | NENN | 2 |
| M45 | ENNNEENEN | 12 | 3 | 15 | NENN | 9 |
| M56 | ENNNENEEN | 5 | 3 | 8 | NENN | 2 |
| M67 | ENNNENEN | 3 | 4 | 9 | NENN | 9 |
| M78 | ENNNENENEN | 10 | 4 | 2 | NN | 2 |
| M89,drop | ENNNENENEN | 10 | 3 | 4 | NEN | 2 |

Every state-2 row is accepting. The nonaccepting 9/12 states supply
no exact positive value; their treatment comes only from the explicit
replies or from leaving the correct residual condition open.

## 5. Completeness, collision equations and endpoint

The source-positive coordinates, all adjacent pairs and final deletion
have been listed. Initial decrements are normalized by trimming only
the newly leading zero block, as the complete tuples show. Final zeros
are retained until the listed merge or drop actually removes them.

For different displayed rows, first compare tuple lengths, then solve
all affine coordinate equations (a_i-a'_i)d+(b_i-b'_i)=0. No pair has a
simultaneous solution at an odd integer d>=3. This gives 28 comparisons
in H and 66 in U, including the least parameter d=3, so no unlisted
duplicate arises at the boundary. The original operation counts are
13 and 15; distinct children are 8 and 12, respectively.

All old positive contracts keep odd d>=3. The central decrement rows
at d=3 contain d-1=2 and are proved zero by their own seed identities,
not by extending a c>=4 theorem. There is no parameter-1 base or
unresolved endpoint hidden in (1) or in the equivalence (2).

## 6. Exact continuation boundary

The application is the literal one-step move R_d --D2--> U_d.
If both conditions in (2) are later established, U=1 will exclude two
from that particular R child. This draft has not done so. The next
smallest unresolved full tuple selected here is

\[
J_d=(1,0,0,2,1,d,1,0),\qquad d\ge3\text{ odd},
\]

with the second residual E_d=(1,0,0,1,1,d+1,1,0) retained separately.
Alternative proofs that U!=2 are not ruled out. No precise value of
U is needed merely to exclude two, and no exact Y=3 assertion is used.

The earlier two-large-support proposals R2=(1,1,0,1,1,d,1,0) and
Z3=(1,1,0,1,1,1,d,0) are not dependencies of this manuscript and are
not claimed to equal two. Exploratory tables for them or for the six
original reply candidates are excluded from the proof-object counts.

## 7. Actual author execution and fixed sources

`check_h_u_reduction.py` is a new narrow standard-library script. It
checks only the two named one-step tables, their affine pair equations,
20 exact seed/EE profiles, four prescribed literal response edges,
the R-to-U orientation edge, and the retained pair of open rows. It
does not evaluate a Grundy function or solve those residual values.

| Proof object | Count |
|---|---:|
| Complete one-layer tables | 2 |
| Complete new positive mex proofs | 1, H=1 |
| Conditional mex reductions | 1, the U equivalence |
| Raw operations | 28 |
| Rows summed within their tables | 20 |
| Full-domain affine pair equations | 94 |
| EE profiles | 20 |
| Prescribed response edges | 4 |
| Orientation edges | 1 |

The actual run `runs/20261201T014341.569368Z/` exited 0. Its exact
program and runner snapshots, argv, UTC start/finish, exit code,
stdout, stderr and hashes are preserved without rewriting them.
The normalized mathematical payload has SHA-256
`1bb058e76c05298ad61a61049832d92ec9631dc4f02d7209d5d14d1c6a5967c4`;
that digest excludes paths and execution metadata and is distinct from
the execution record. It is not a claim of independent agreement.

No SG evaluator, recursive game tree, numerical parameter sweep,
historical mathematical checker/certificate or CI is executed.
Independent mathematical acceptance remains required for this draft.

| Source at the fixed input | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/crim4_family_automaton_check.py | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |
| research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| research/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md | 0b17e2660d89c2273a60a7b4dcda1410dc9707442ef96568c3658e851c992583 |
