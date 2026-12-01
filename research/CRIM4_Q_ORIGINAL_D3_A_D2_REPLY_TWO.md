# Current status: F=2 retained; the A=2 application is retired

The theorem in the historical proof below remains valid:
`F_d=(1,0,0,0,1,1,d,1)` has value two for every positive odd d.
Its actual drop-reply consequence
`G(1,0,0,0,1,1,d,1,1)!=2` for odd d>=3 also remains valid.

The [new whole-domain M89 obstruction](CRIM4_Q_ORIGINAL_D3_A_M89_OBSTRUCTION.md)
instead proves that `A_d=(1,1,0,0,1,1,d,1,1)` has value at least three
for every odd d>=3. Thus the eight-condition A=2 route described below is
retired. Its historical next obligation A-D6 is withdrawn as a route to
original-D3 closure. The valid F theorem does not depend on exact A=2.
Research continues at a different actual reply from original D3; see
[HANDOFF](../HANDOFF.md).

The following original proof is preserved byte for byte from
afde3ffa4f9a7a2ece4b8443ca409950665c5148. Its theorem and conditional
consequences remain evidence; its goal-selection paragraphs are historical.
The [exact original proof bytes](../audit/q_original_d3_a_retirement/provenance/historical_proofs/CRIM4_Q_ORIGINAL_D3_A_D2_REPLY_TWO.md)
are retained for the original hash-bound verification programs. This status
prefix is not a modification of their frozen mathematical input.

---

<!-- Frozen historical manuscript follows. -->

# Q: a value-two reply closes the original-D3 A candidate's D2 row

**Author proof manuscript; independent review and fresh verification are
separate.** Fixed accepted source commit:
`6154612f14970fc488489487e0212fc006cff3ec`.

For odd integers d>=3, the accepted A candidate and its actual D2 child are

\[
A_d=(1,1,0,0,1,1,d,1,1),\qquad
U_d=(1,0,0,0,1,1,d,1,1).
\]

We prove the short support

\[
\boxed{G(F_d)=2,\qquad
F_d=(1,0,0,0,1,1,d,1),\qquad d\ge1\text{ odd}.}
\tag{1}
\]

The literal application is

\[
A_d\xrightarrow{D2}U_d\xrightarrow{\mathrm{drop}}F_d.
\tag{2}
\]

The second edge starts in U. It is an actual value-two option of U, so

\[
\boxed{G(U_d)\ne2\quad(d\ge3\text{ odd}).}
\tag{3}
\]

No exact value of U is asserted. In particular, this proof does not need
U=1 or a complete mex for U. The only new complete one-step table in this
manuscript is F's table for odd d>=3; its actual d=1 base is handled by
one fixed conjugacy. A's D2 row is closed, but A=2 and original D3 remain
open.

## 1. Exact accepted inputs and their domains

The rules from `CRIM4_COMPOSITION_GAME.md`, Sections 1-2, are positive
coordinate decrement, trimming only newly leading zeros; adjacent merge;
and final-coordinate deletion. All operation indices are local to the
displayed source. Internal and terminal zeros remain.

Zero values use the accepted 17-state P/N automaton with initial state 0,
transition columns E,N and accepting set {0,1,2,4,10,14,16}. Only the
literal transition table in `crim4_family_automaton_check.py` is read as
data. Rejecting states are not used to assign exact positive values.

The positive inputs are exactly these four contracts at the fixed pin:

| Complete accepted position and value | Exact source and domain | Substitution here |
|---|---|---|
| G(1,1,1,1,c)=2 | `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, Part II, unnumbered **Statement**, proved in Part II Section 5; all positive even c | c=4 for the actual F1 conjugate |
| G(1,0,0,1,1,d,1)=1 | `CRIM4_Q_D4_U2_OBSTRUCTION.md`, equation (1) and Section 4; odd d>=3 | The unchanged d of F's common zero-merge child |
| G(1,0,0,0,1,c,1)=1 | The same source, equation (2) and Section 3; even c>=2 | c=d+1>=4 in F's M67 row |
| G(1,0,0,0,1,1)=2 | The same source, Section 2, equation (3), E(c)=(1,0,0,0,1,c); odd c>=1, with the actual c=1 mex explicitly proved | The fixed E(1) target after the drop child's drop |

The last contract is a real c=1 input. It is not obtained by extending an
odd-c>=3 theorem below its domain. The Four Part II row statement has no
equation number; that part's equation (1.1) instead concerns S5 and is
not the cited row formula.

The fixed source `CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md` is used only to
identify A's accepted table and residual conditions after (3). None of
the four positive contracts depends on U, the new F theorem, an exact A
value, or the original parent's unproved equality. No OAE/EAO positive
meld principle is needed.

## 2. The actual F1 base

The actual least member is

\[
F_1=(1,0,0,0,1,1,1,1).
\]

Its bottom-to-top row lengths are

\[
(1,1,1,1,2,3,4,5).
\]

The conjugate's bottom-to-top row lengths are

\[
(1,2,3,4,8),
\]

so its exact increment tuple is (1,1,1,1,4). Equivalently, the canonical
word identity is

`ENNNNENENENEN` -> `ENENENENEEEEN`,

where the transformation is reversal followed by exchanging E and N.
Conjugation preserves the game and its Grundy value. The old positive
even-c row formula applies at the literal c=4 and proves

\[
G(F_1)=G(1,1,1,1,4)=2.
\tag{4}
\]

This does not apply an odd-d>=3 support to d=1. It is a separate fixed
base, and no F1 table or new fixed mex computation is required.

## 3. The complete F_d table for odd d>=3

F has positive coordinates 1,5,6,7,8, seven adjacent pairs, and a final
coordinate. Thus there are thirteen raw legal operations. Precisely
M12=M23=M34=M45 coincide, leaving ten distinct children.

| Operation(s) in F | Complete child | DFA state | Exact value or actual reply excluding two |
|---|---|---:|---|
| D1, with leading trim | (1,1,d,1) | 2 | P, value zero |
| D5 | (1,0,0,0,0,1,d,1) | 2 | P, value zero |
| D6 | (1,0,0,0,1,0,d,1) | 2 | P, value zero |
| D7 | (1,0,0,0,1,1,d-1,1) | 8 | Its D7 reaches F_(d-2), value two by the strictly smaller induction parameter |
| D8 | (1,0,0,0,1,1,d,0) | 2 | P, value zero |
| M12,M23,M34,M45 | (1,0,0,1,1,d,1) | 9 | Exactly one by the old Bgap contract at unchanged odd d>=3 |
| M56 | (1,0,0,0,2,d,1) | 2 | P, value zero |
| M67 | (1,0,0,0,1,d+1,1) | 8 | Exactly one by the old even support at c=d+1>=4 |
| M78 | (1,0,0,0,1,1,d+1) | 2 | P, value zero |
| drop | H_d=(1,0,0,0,1,1,d) | 5 | Its drop reaches the fixed old E(1)=(1,0,0,0,1,1), value two |

The D1 decrement removes the initial 1 and the three zeros that thereby
become leading. The result is exactly (1,1,d,1). D8 retains its terminal
zero. Each of the four common merges removes exactly one zero from the
three-zero block, yielding the exact two-zero Bgap target; no positive
value is transferred merely by changing a zero-block length.

For the two reply rows, the actual edges are

\[
(1,0,0,0,1,1,d-1,1)
\xrightarrow{D7}(1,0,0,0,1,1,d-2,1)=F_{d-2},
\tag{5}
\]

and

\[
H_d=(1,0,0,0,1,1,d)
\xrightarrow{\mathrm{drop}}(1,0,0,0,1,1)=E(1).
\tag{6}
\]

In (5) the decremented coordinate is d-1>=2, so the move is legal and
its target has positive odd parameter d-2>=1. In (6) the entire final
increment d is deleted: the target has no remaining d parameter. Both
edges start in their displayed F children. Neither is presented as a
single move from F to the value-two target.

## 4. Strict induction, including d=3

Use induction on n=(d-1)/2 over positive odd d. Equation (4) proves the
actual n=0 base. Let odd d>=3 and suppose the theorem holds at smaller
positive odd parameters. In particular, G(F_(d-2))=2.

The complete table has six zero children and two exact one children. Its
central D7 child has the value-two option (5) by induction, and its drop
child has the fixed value-two option (6) by the old E(1) contract. Hence
both of these children avoid two. Every child is now excluded from two,
and the option set contains zero and one. Its mex is exactly two,
proving (1).

At the first induction step d=3, the central row is the actual tuple

\[
(1,0,0,0,1,1,2,1)\xrightarrow{D7}F_1.
\]

The other positive calls are the old Bgap theorem at d=3, the old even
support at c=4, and the fixed E(1). All are inside their stated domains.
No even-c>=4 result is evaluated at c=2. The central source with entry
two is handled by its literal decrement to the independently established
F1 base. The induction rank falls by one in (5); there is no simultaneous
assumption about U, A, or another unproved support.

## 5. Application to A-D2 and the exact remaining scope

For every odd d>=3, A's second coordinate is one, so its D2 move in (2)
is legal and gives exactly U. U's final coordinate is one, so its drop
move gives exactly the F position in (1), with the same odd d>=3.
An option cannot have its parent's Grundy value. Therefore (1) and this
actual U move prove (3), closing precisely A-local D2.

The already accepted A reduction supplies G(A_d)>=2 and a complete
nine-condition test for A_d=2. Removing the now-proved D2 exclusion leaves
the eight genuine pointwise conditions

`D6, D7, D8, M12, M56, M67, M78, M89`,

all referring to the exact children in that accepted A table and still
on odd d>=3. Its full-domain equivalence now has seven noncentral family
exclusions (the same list without D7), together with the unchanged actual
boundary

\[
G(1,1,0,0,1,1,2,1,1)\ne2.
\]

Those conditions remain open. This boundary belongs to A's central row;
it is different from the eight-coordinate central F child in Section 4.
The new exact F1 base supplies no value for A1 and does not remove A's
fixed boundary. Thus there is no exact A value or original-parent row
closure in this manuscript. No general Q or staircase value is inferred.

## 6. Whole-domain symbolic profiles and complete distinctness

For each child write its canonical boundary word as u E^(d+b) v. Let
d=3+2n with arbitrary n>=0. The following records q=delta(0,u), the actual
seed exponent 3+b, r=delta(q,E^(3+b)), EE(r), and delta(r,v). Each seed is
EE-fixed, so the listed final state holds on the full odd domain.

| F operation(s) | u | q | Seed exponent | r | EE(r) | v | Final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `ENEN` | 10 | 3 | 4 | 4 | `NEN` | 2 |
| D5 | `ENNNNNEN` | 10 | 3 | 4 | 4 | `NEN` | 2 |
| D6 | `ENNNNENN` | 2 | 3 | 4 | 4 | `NEN` | 2 |
| D7 | `ENNNNENEN` | 5 | 2 | 5 | 5 | `NEN` | 8 |
| D8 | `ENNNNENEN` | 5 | 3 | 8 | 8 | `NN` | 2 |
| M12,M23,M34,M45 | `ENNNENEN` | 3 | 3 | 11 | 11 | `NEN` | 9 |
| M56 | `ENNNNEEN` | 2 | 3 | 4 | 4 | `NEN` | 2 |
| M67 | `ENNNNEN` | 5 | 4 | 5 | 5 | `NEN` | 8 |
| M78 | `ENNNNENEN` | 5 | 4 | 5 | 5 | `N` | 2 |
| drop | `ENNNNENEN` | 5 | 3 | 8 | 8 | `N` | 5 |

The six state-2 rows are the six zeros used in the proof. States 5,8,9
are rejecting; their precise role is justified by the old positive
contracts or the displayed replies, never by rejection alone.

Completeness follows by listing all five positive-coordinate decrements,
all seven adjacent merges, and the final deletion. For distinctness,
D1 has length four, the other decrement rows have length eight, and the
merge/drop rows have length seven. The four length-eight children are
separated by the changed fifth, sixth, seventh or eighth coordinate.
Among length-seven children, the common zero-merge child has fourth
coordinate one, whereas the other four have zero there; M56 has fifth
coordinate two, whereas the last three have one. M67 has sixth coordinate
d+1>=4, whereas M78 and drop have one. Those final two rows differ in
their last coordinate by one. Thus there are no other collisions on odd
d>=3, including the actual d=3 endpoint. The author record also solves
all 45 distinct-row affine equation systems exactly.

## 7. Author record and acceptance boundary

The self-contained companion `author_f_inventory.py` accepts `--repo`,
`--proof-dir`, and `--output`. It reads only the specified source files
with git show at the fixed accepted pin, parses the literal DFA data,
and reconstructs only the named F table. It checks the 45 full-domain
affine comparisons, ten seed/EE profiles, the four displayed edges
(2),(5),(6), and the actual F1 conjugacy. It records the exact old
positive-contract substitutions without executing their old checkers.

The proof and script can be copied flat to another directory and replayed:

```sh
python3 author_f_inventory.py --repo /path/to/repo --proof-dir /path/to/proof-directory --output /path/to/new-author-record.json
```

The output is a fresh JSON file; an existing record is not overwritten.
It records actual UTC start/end times, argv, program bytes/hash, frozen
proof hash, pinned source hashes, observations, failures if any, and the
actual exit code. Author structural checks do not constitute independent
mathematical acceptance.

The accepted-scope candidate contains one new complete table, 13 raw
operations, 10 distinct rows, 45 affine comparisons, 10 EE profiles,
four specified edges and one fixed conjugacy. There is one new exact
positive family, F=2 on positive odd d, followed by the U!=2 consequence
on odd d>=3. The earlier exploratory U inventory is not an input or a
counted proof object. No additional auxiliary family is expanded.

No SG evaluator, recursive game tree, parameter sweep, old checker,
Reviewer/fresh-Verifier program or report, CI, or proof-assistant
formalization is used as author evidence.

## Appendix. Exact accepted-source byte bindings

All bytes below are read at the fixed accepted source pin above. Source
programs are not executed.

| Source under research/ | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `CRIM4_Q_D4_U2_OBSTRUCTION.md` | `20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975` |
| `CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md` | `033187404c5da243c7f966877d5ed0c2080d2bc12e65c69a8a60c2a47f3d3876` |
