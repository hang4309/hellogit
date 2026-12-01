# Q: a value-two M89 child rules out the original-D3 A witness

**Author mathematical manuscript; independent review and fresh verification
are separate.** Fixed accepted repository input:
`afde3ffa4f9a7a2ece4b8443ca409950665c5148`.

For odd d>=3 define the complete positions

\[
A_d=(1,1,0,0,1,1,d,1,1),\qquad
V_d=(1,1,0,0,1,1,d,2).
\]

This note proves

\[
\boxed{G(V_d)=2,\qquad G(A_d)\ge3\quad(d\ge3\text{ odd}).}
\tag{1}
\]

In particular A_d cannot be the proposed value-two reply from original
D3, for any parameter in this whole odd domain. The actual obstruction is
the single move A_d --M89--> V_d, together with the already proved zero
and one options of A. We do not assert an exact A value.

Issue [#18](https://github.com/hang4309/open-math-research/issues/18)
prompted this investigation. Its stated finite SG observations are not
premises. The proof below uses exact old contracts, three complete named
one-step tables, two separate induction bases, and symbolic DFA identities.
It does not import the issue's proposed exact values for A, U, original
D3, A1, or the fixed central A boundary.

The only new supporting families are

\[
\begin{aligned}
R_d&=(2,0,0,1,0,d),&G(R_d)&=1 &&(d\ge3\text{ odd}),\\
S_d&=(1,1,0,0,1,1,d),&G(S_d)&=1 &&(d\ge1\text{ odd}).
\end{aligned}
\tag{2}
\]

R starts from its actual d=3 base and uses its table only for odd d>=5.
S starts from its actual d=1 base and uses its table for odd d>=3.
These distinct domains and bases are essential.

## 1. Rules and exact accepted positive inputs

The rules in `CRIM4_COMPOSITION_GAME.md`, Sections 1-2, are positive
coordinate decrement, trimming only resulting leading zeros; adjacent
merge; and final-coordinate deletion. Internal and terminal zeros remain.
Every reply index belongs to the complete tuple on the left of that reply.

Zero values use the accepted 17-state P/N automaton, initial state 0,
columns E,N and accepting set {0,1,2,4,10,14,16}. Only its literal table
in `crim4_family_automaton_check.py` is read as data. Rejection supplies
no exact positive value.

The following are the exact old positive contracts used. Different short
names in their original sources must not be identified by name alone.

| Complete accepted position and value | Exact source, domain and use |
|---|---|
| G(1,0,0,2,t,0)=1 | `CRIM4_Q_D4_ODD_GAP_REPLIES.md`, equation (1), Section 4; odd t>=3. Only the actual t=3 is used for R3. |
| G(1,0,0,1,t)=1 | `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, Part II Section 2, (2.2); positive odd t. The R table uses t=d>=5. |
| G(2,0,0,0,t)=1 | `CRIM4_Q_D4_CGAP_OBSTRUCTION.md`, Section 2, (5); positive odd t, with its actual t=1 base proved there. The R table uses t=d>=5. |
| G(1,1,0,0,1,1,1)=1 | The same source, Section 6's explicitly proved fixed C1 base, before its odd-d>=3 table. This complete tuple is precisely S1. |
| G(1,1,t)=1 | `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`, Section 2.2, (2.2); positive odd t. Used at t=d>=3. |
| G(1,1,0,0,0,c)=1 | `CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md`, Section 2, (2); even c>=2. Used only at c=d+1>=4. |
| G(1,1,0,0,t)=1 | Four-left reduction, Part I Section 6, the C-prefix row formula; positive odd t. Used only at t=d+2>=5. |
| G(1,1,0,1,1,t)=2 | `CRIM4_Q_SIX_LEFT_D4_ODD_B.md`, equation (1), Section 3; odd t>=3. Used at unchanged t=d in S and V. |
| G(1,1,t,2)=2 | Two-left-ones lemmas, Section 2.4, (2.4); odd t>=3. Used at unchanged t=d in V. |
| G(1,1,0,0,0,1,t,1)=2 | `CRIM4_Q_D4_O_D3_REPLY.md`, equation (1), complete proof in Section 5; odd t>=3. Used at unchanged t=d in V. |
| G(1,1,0,0,t,2)=2 | `CRIM4_Q_LEFT_ZERO_BOUNDARY.md`, Section 5, (6); odd t>=3. Used at t=d+2>=5 in V. That section's proof is independent of its unresolved longer boundary family. |

The already accepted `CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md`, Sections 2-3,
supplies A's complete table and G(A_d)>=2 for odd d>=3. Its two witnesses
are a zero child and the exact one-valued terminal child; no exact A
value is assumed.

All these contracts are read at the stated fixed accepted pin. Retained
author-stage labels in historical source bodies do not provide a new
acceptance claim by this author. The current proof uses their stated
mathematical contracts on exactly the displayed domains. It neither
executes historical checkers nor reads independent-review programs or
reports as author evidence.

## 2. R_d=(2,0,0,1,0,d) is one on odd d>=3

### 2.1 The actual R3 base

R3 has bottom-to-top row lengths

\[
(2,2,2,3,3,6).
\]

Its conjugate's bottom-to-top row lengths are

\[
(1,1,1,3,6,6),
\]

whose increment tuple is exactly (1,0,0,2,3,0). In words,

`EENNNENNEEEN` -> `ENNNEENEEENN`

under reversal followed by E/N exchange. Conjugation exchanges row and
column deletion and preserves G. The first old contract applies at its
actual allowed t=3, proving

\[
G(R_3)=G(1,0,0,2,3,0)=1.
\tag{3}
\]

This proof starts at R3, not R1. No R1 value is assumed or needed.

### 2.2 Complete R table only for odd d>=5

R has positive coordinates 1,4,6, five adjacent pairs, and drop: nine
raw legal operations. The two duplicate groups are M12=M23=M34 and
M45=M56, leaving six distinct children.

| R operation(s) | Complete child | DFA state | Complete reason the child is not one |
|---|---|---:|---|
| D1 | (1,0,0,1,0,d) | 12 | M45 -> old (1,0,0,1,d)=1 |
| D4 | (2,0,0,0,0,d) | 5 | M12 -> old (2,0,0,0,d)=1 |
| D6 | (2,0,0,1,0,d-1) | 5 | D6 -> R_(d-2)=1 by induction |
| M12,M23,M34 | (2,0,1,0,d) | 5 | D3 -> old (2,0,0,0,d)=1 |
| M45,M56 | (2,0,0,1,d) | 5 | D4 -> old (2,0,0,0,d)=1 |
| drop | (2,0,0,1,0) | 2 | P, value zero |

Each displayed reply is a legal operation from that child. The first
reply merges its fourth-coordinate 1 with the following zero. The next
reply removes one of four zeros by merging the initial 2 and a zero.
The two grouped-merge replies decrement the indicated isolated 1, so
every target has exactly the three-zero tuple in the old contract.

Induct on (d-3)/2. At d>=5, the central child has positive coordinate
d-1>=4. Its D6 reply gives parameter d-2>=3, lowering the rank by one.
The first such reply, at d=5, reaches exactly R3 from (3). The old odd
calls have parameter d>=5. The table supplies zero and excludes one
from every child, so its mex is one. Together with the separate base,

\[
\boxed{G(R_d)=1\qquad(d\ge3\text{ odd}).}
\tag{4}
\]

No table at d=3 is justified by a reply to R1: d=3 is supplied directly
by (3), outside the table's d>=5 induction domain.

## 3. S_d=(1,1,0,0,1,1,d) is one on positive odd d

### 3.1 The actual old S1 base

The tuple S1=(1,1,0,0,1,1,1) is literally the fixed C1 base proved in
`CRIM4_Q_D4_CGAP_OBSTRUCTION.md`, Section 6. Its old conjugacy is

\[
S_1\cong(1,1,1,3,1),\qquad G(S_1)=1.
\tag{5}
\]

The words `ENENNNENENEN` and `ENENENEEENEN` verify the identification.
This is the source's explicit fixed base, not an extension of its
odd-d>=3 Cgap theorem to an uncovered parameter. It is also not the
nine-coordinate A1 from the earlier A reduction.

### 3.2 Complete S table for odd d>=3

There are five positive decrements, six adjacent merges, and drop:
twelve raw legal operations. Only M23=M34=M45 coincide, leaving ten
distinct children.

| S operation(s) | Complete child | DFA state | Complete reason the child is not one |
|---|---|---:|---|
| D1, with leading trim | (1,0,0,1,1,d) | 14 | P, value zero |
| D2 | (1,0,0,0,1,1,d) | 5 | D1 with leading trim -> old (1,1,d)=1 |
| D5 | (1,1,0,0,0,1,d) | 12 | M67 -> old (1,1,0,0,0,d+1)=1 |
| D6 | (1,1,0,0,1,0,d) | 5 | M12 -> R_d=1 by (4) |
| D7 | (1,1,0,0,1,1,d-1) | 5 | D7 -> S_(d-2)=1 by induction |
| M12 | (2,0,0,1,1,d) | 5 | D5 -> R_d=1 by (4) |
| M23,M34,M45 | (1,1,0,1,1,d) | 12 | Exactly two by the old B theorem |
| M56 | (1,1,0,0,2,d) | 5 | M56 -> old (1,1,0,0,d+2)=1 |
| M67 | (1,1,0,0,1,d+1) | 12 | M56 -> old (1,1,0,0,d+2)=1 |
| drop | (1,1,0,0,1,1) | 10 | P, value zero |

The D2 child's first decrement trims its initial 1 and the three zeros
that thereby become leading, leaving exactly (1,1,d). The D5 child's
merge uses its sixth-coordinate 1 and last d, giving the old even
parameter c=d+1>=4. Both replies to R start at their displayed children
and use the already established odd-d>=3 theorem (4). The last two
replies merge 2+d or 1+(d+1), respectively, giving the same old C-prefix
row with positive odd parameter d+2>=5.

Induct on (d-1)/2, using (5) as the actual d=1 base. At every step d>=3
the central child has coordinate d-1>=2 and legally decrements to S_(d-2),
with positive odd parameter at least one. The first such reply reaches
exactly S1. All other positive inputs are already established independently
of S. The table contains zero and no one, so its mex is one. Hence

\[
\boxed{G(S_d)=1\qquad(d\ge1\text{ odd}).}
\tag{6}
\]

At d=3 the two R calls use the actual R3 from (3), the even old call is
c=4, and the two C-prefix calls use t=5. No old c>=4 theorem is evaluated
at c=2, and no R1 theorem is required. The only parameter-one call is the
separate, already established S1 base in the central reply.

## 4. Complete V table and its mex two

Now fix odd d>=3 and V_d=(1,1,0,0,1,1,d,2). Its six positive coordinates
are 1,2,5,6,7,8. Together with seven adjacent merges and drop, these give
fourteen raw legal operations. Only M23=M34=M45 coincide, leaving twelve
distinct children.

| V operation(s) | Complete child | DFA state | Exact value or actual reply excluding two |
|---|---|---:|---|
| D1, with leading trim | (1,0,0,1,1,d,2) | 12 | D1 with leading trim -> old (1,1,d,2)=2 |
| D2 | (1,0,0,0,1,1,d,2) | 2 | P, value zero |
| D5 | (1,1,0,0,0,1,d,2) | 9 | D8 -> old (1,1,0,0,0,1,d,1)=2 |
| D6 | (1,1,0,0,1,0,d,2) | 2 | P, value zero |
| D7 | (1,1,0,0,1,1,d-1,2) | 2 | P, value zero |
| D8 | (1,1,0,0,1,1,d,1) | 2 | P, value zero |
| M12 | (2,0,0,1,1,d,2) | 2 | P, value zero |
| M23,M34,M45 | (1,1,0,1,1,d,2) | 9 | drop -> old (1,1,0,1,1,d)=2 |
| M56 | (1,1,0,0,2,d,2) | 2 | P, value zero |
| M67 | (1,1,0,0,1,d+1,2) | 9 | M56 -> old (1,1,0,0,d+2,2)=2 |
| M78 | (1,1,0,0,1,1,d+2) | 8 | Exactly one by (6) at d+2 |
| drop | (1,1,0,0,1,1,d) | 8 | Exactly one by (6) at d |

The D1 child's reply removes its initial 1 and two now-leading zeros,
leaving exactly two ones before d. The D5 child's reply decrements its
last 2 to 1, producing the accepted eight-coordinate K target with all
three internal zeros retained. The common zero-merge child's drop removes
the whole last increment 2. In the M67 child, merging its fifth-coordinate
1 with d+1 produces d+2 and the literal old prefix (1,1,0,0).

All four are single legal moves from the displayed V children. Their
targets have value two by the exact old contracts, so those children
avoid two. They are not assigned the issue's observed exact values three
or four. The other children are six zeros and two ones. Therefore the
complete option set contains zero and one and omits two, proving

\[
\boxed{G(V_d)=2\qquad(d\ge3\text{ odd}).}
\tag{7}
\]

This final proof uses no induction on V. At d=3 the D7 child retains its
actual entry d-1=2 and is zero by its own symbolic profile. The three
unshifted old value-two calls use d=3; the shifted call uses d+2=5.
The one options are S3 and S5, both proved in Section 3. Thus the actual
V3=(1,1,0,0,1,1,3,2) is a mathematical counterexample to the proposed
M89 exclusion, independently of any finite SG observations.

## 5. A is not two, and the precise scope of retirement

In A_d=(1,1,0,0,1,1,d,1,1), the final two coordinates are adjacent ones.
Their merge is the actual single legal move

\[
A_d\xrightarrow{M89}(1,1,0,0,1,1,d,2)=V_d.
\tag{8}
\]

The accepted A table already supplies options of values zero and one.
Equation (7) adds an option of value two. Therefore its mex is at least
three, proving (1), including the actual d=3 case. No exact A=4 claim
follows from this argument.

The original D3 child (1,1,0,1,1,1,d,1,1) really can reach A_d by D4.
What fails is using that A_d as a value-two reply: (1) rules this out
for every odd d>=3. It does not assign the original D3 child a value or
rule out a different value-two reply from that child.

The old A lower bound and its pointwise/global conditional equivalences
remain mathematically valid. Their conjunctions now fail because the
actual M89 child has value two on the entire domain. The proposed goal
A=2, and the program of proving its remaining rows all avoid two, must
therefore be retired. This result does not invalidate previously proved
short-support theorems or individual A-row exclusions, and it does not
increase the original parent's closure count. No general Q equality,
staircase formula, exact U value, exact original-D3 value, A1 value or
fixed central A-boundary value is asserted here.

## 6. Complete symbolic profiles and domain-wide distinctness

For a variable child, write its word as u E^(d+b) v. The table's domain
starts at m=5 for R and m=3 for S,V, with arbitrary d=m+2n, n>=0.
Set q=delta(0,u), r=delta(q,E^(m+b)). The listed equation EE(r)=r
extends the exact seed to every parameter in its stated domain.

### R profiles: odd d>=5

| R row | u | q | Seed exponent | r | EE(r) | v | Final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `ENNNENN` | 13 | 5 | 15 | 15 | `N` | 12 |
| D4 | `EENNNNN` | 5 | 5 | 8 | 8 | `N` | 5 |
| D6 | `EENNNENN` | 2 | 4 | 2 | 2 | `N` | 5 |
| M12,M23,M34 | `EENNENN` | 5 | 5 | 8 | 8 | `N` | 5 |
| M45,M56 | `EENNNEN` | 5 | 5 | 8 | 8 | `N` | 5 |

The fixed R drop word is `EENNNENN`, whose final state is 2.

### S profiles: odd d>=3

| S row | u | q | Seed exponent | r | EE(r) | v | Final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `ENNNENEN` | 3 | 3 | 11 | 11 | `N` | 14 |
| D2 | `ENNNNENEN` | 5 | 3 | 8 | 8 | `N` | 5 |
| D5 | `ENENNNNEN` | 12 | 3 | 15 | 15 | `N` | 12 |
| D6 | `ENENNNENN` | 7 | 3 | 8 | 8 | `N` | 5 |
| D7 | `ENENNNENEN` | 10 | 2 | 2 | 2 | `N` | 5 |
| M12 | `EENNNENEN` | 5 | 3 | 8 | 8 | `N` | 5 |
| M23,M34,M45 | `ENENNENEN` | 12 | 3 | 15 | 15 | `N` | 12 |
| M56 | `ENENNNEEN` | 5 | 3 | 8 | 8 | `N` | 5 |
| M67 | `ENENNNEN` | 3 | 4 | 9 | 9 | `N` | 12 |

The fixed S drop word is `ENENNNENEN`, whose final state is 10.

### V profiles: odd d>=3

| V row | u | q | Seed exponent | r | EE(r) | v | Final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `ENNNENEN` | 3 | 3 | 11 | 11 | `NEEN` | 12 |
| D2 | `ENNNNENEN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| D5 | `ENENNNNEN` | 12 | 3 | 15 | 15 | `NEEN` | 9 |
| D6 | `ENENNNENN` | 7 | 3 | 8 | 8 | `NEEN` | 2 |
| D7 | `ENENNNENEN` | 10 | 2 | 2 | 2 | `NEEN` | 2 |
| D8 | `ENENNNENEN` | 10 | 3 | 4 | 4 | `NEN` | 2 |
| M12 | `EENNNENEN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| M23,M34,M45 | `ENENNENEN` | 12 | 3 | 15 | 15 | `NEEN` | 9 |
| M56 | `ENENNNEEN` | 5 | 3 | 8 | 8 | `NEEN` | 2 |
| M67 | `ENENNNEN` | 3 | 4 | 9 | 9 | `NEEN` | 9 |
| M78 | `ENENNNENEN` | 10 | 5 | 4 | 4 | `N` | 8 |
| drop | `ENENNNENEN` | 10 | 3 | 4 | 4 | `N` | 8 |

These establish precisely the zero assertions in the three tables and
do not assign positive nimbers. The R domain uses d>=5, so its central
seed exponent is four; S and V retain their actual exponent-two central
seeds at d=3.

All tables list every positive decrement, every adjacent merge, and drop.
For distinctness, compare tuple lengths first, then all coordinate
equations (a_i-a'_i)d+(b_i-b'_i)=0 simultaneously. For R, the three
length-six decrements differ in first, fourth or final coordinate; the
three length-five rows differ in their third, fourth or final coordinate,
with the fixed final zero separated from positive d>=5. For S, the
length-seven decrements have different changed coordinates. Its
length-six rows are separated by their leading 2, their fourth/fifth
coordinate, or final values d+1>=4 and 1. D1 has length six but differs
in its second coordinate from those merge/drop rows. For V, D1 has
length seven and second coordinate zero; the other length-seven rows
either begin with 2 or have second coordinate one. The other decrement
rows have length eight and distinct changed coordinates. Within the
remaining shorter rows, the zero position or the fifth coordinate
separates the common merge, M56 and M67 types; M78 and drop differ by
two in their final coordinate. The potentially competing sixth entries
1 and d+1 cannot agree in the domain.

Equivalently, all 15 R pairs, 45 S pairs and 66 V pairs have no equality
on their respective domains. Thus the only duplicates are the groups
explicitly displayed, with no hidden least-parameter collision.

## 7. Dependency order, replay and author evidence

The order is old exact contracts and actual R3 -> R; independently old
actual S1, then R and the old replies -> S; then S and four old value-two
targets -> V; finally the actual A move and old zero/one witnesses ->
A>=3. Each induction is internal to one support and strictly decreases
its stated rank. Neither support depends on V or a desired A value.

The new complete-table counts are:

| Table | Domain | Raw operations | Distinct rows | Affine pairs | Variable EE profiles | Fixed child words |
|---|---|---:|---:|---:|---:|---:|
| R | odd d>=5 | 9 | 6 | 15 | 5 | 1 |
| S | odd d>=3 | 12 | 10 | 45 | 9 | 1 |
| V | odd d>=3 | 14 | 12 | 66 | 12 | 0 |
| Total | separate domains above | 35 | 28 | 126 | 26 | 2 |

There are 17 specified legal edges: five R-table replies, seven S-table
replies, four V-table replies, and A--M89-->V. Two fixed conjugacies are
checked: the new R3 identification and the already recorded old S1
identification. They do not add fixed mex tables. There are three new
complete mex proofs, for the three precisely stated families in (1)-(2).

The companion `author_v_inventory.py` is self-contained standard-library
Python. It accepts `--repo`, `--proof-dir`, and `--output`; the proof and
script may be copied flat into a new directory. It reconstructs only
these three named tables and the 17 specified edges, solves the affine
equalities, checks the literal DFA identities and fixed conjugacies, and
records exact source hashes and parameter substitutions. It does not
compute positive SG values or execute the source programs.

The optional `run_author.py` wrapper creates a fresh run directory,
snapshots both programs before execution, and records the actual argv,
UTC start/end, exit code, stdout, stderr and hashes, including the frozen
proof and evidence. Existing run directories are never overwritten.
For a complete recorded replay:

```sh
python3 run_author.py --repo /path/to/repo --proof-dir /path/to/proof-directory --run-dir /path/to/new-run-directory
```

The author execution is structural evidence, not an independent review
or acceptance decision. No historical run is presented as a new run.
No SG evaluator, recursive game tree, parameter sweep, old checker, CI,
or proof-assistant formalization is used. The original-D3 alternatives
suggested by the issue are outside this manuscript's scope.

## Appendix. Fixed accepted-source byte bindings

The following exact source bytes are read using git show at the fixed
pin stated above. The issue is not an accepted mathematical source.

| Source under research/ | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| `CRIM4_Q_D4_ODD_GAP_REPLIES.md` | `b81aeccb9f767acdef5331b9fafb0f8c40769166770dade2556af50975469e44` |
| `CRIM4_Q_D4_CGAP_OBSTRUCTION.md` | `b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1` |
| `CRIM4_Q_D4_SHORT_K_OBSTRUCTION.md` | `75333c4d70e74372b119adac680fef6c2a1173ad9a48351a5b22f847e082275a` |
| `CRIM4_Q_SIX_LEFT_D4_ODD_B.md` | `98a3c8575939f8069d7ac4598a66d7e975a36c25e658864164ff520173f0e57f` |
| `CRIM4_Q_D4_O_D3_REPLY.md` | `cf205ab8428ce7408a48771235175858750c9a32f306db5f232b0445df622806` |
| `CRIM4_Q_LEFT_ZERO_BOUNDARY.md` | `417344d8f75247e482a913956c3d56c17e33676c11dea08e7f4e96267041130c` |
| `CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md` | `033187404c5da243c7f966877d5ed0c2080d2bc12e65c69a8a60c2a47f3d3876` |
