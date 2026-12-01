# Current status: the A=2 route is refuted

For every odd d>=3, the actual M89 child
`V_d=(1,1,0,0,1,1,d,2)` has value two by the
[new whole-domain obstruction](CRIM4_Q_ORIGINAL_D3_A_M89_OBSTRUCTION.md).
Consequently `A_d=(1,1,0,0,1,1,d,1,1)` has `G(A_d)>=3`.
The displayed A=2 route and its remaining no-two tasks are retired.
The historical M89 row marked OPEN below is now settled in the opposite
direction: its value is exactly two, so its proposed exclusion is false.

The original lower bound G(A)>=2 and both conditional equivalences below
remain valid mathematical statements. Their conjunctions are false on
the stated domain; they are no longer goals to establish. The independently
proved [A-D2 exclusion and F=2 theorem](CRIM4_Q_ORIGINAL_D3_A_D2_REPLY_TWO.md)
also remain valid, but do not repair this route. Neither A=4 nor an exact
value for the original D3 child is asserted.

Resume at original D3, whose complete tuple is
`Y_d=(1,1,0,1,1,1,d,1,1)`. A different actual value-two reply is required.
The current candidate and limits are recorded in [HANDOFF](../HANDOFF.md).

The following is the complete historical manuscript, preserved byte for
byte from afde3ffa4f9a7a2ece4b8443ca409950665c5148. Its OPEN labels and
next-step paragraphs describe that earlier checkpoint, not current tasks.
The [exact original proof bytes](../audit/q_original_d3_a_retirement/provenance/historical_proofs/CRIM4_Q_ORIGINAL_D3_A_REDUCTION.md)
are retained for hash-bound historical replays; the new prefix is not part
of those original proof objects.

---

<!-- Frozen historical manuscript follows. -->

# Q: exact residual conditions for the original-D3 A candidate

**Author conditional-reduction manuscript. Independent review and fresh verification
are separate.** Fixed accepted source commit:
`ee122279bf7c7bce1fcaefb3719df269100e0562`.
No exact positive value for the candidate below is asserted.

For every odd integer d>=3 define the complete tuples

\[
D^{\mathrm{src}}_d=(1,1,0,1,1,1,d,1,1),\qquad
A_d=(1,1,0,0,1,1,d,1,1).
\]

The first is the original parent's D3 child. The literal local edge
Dsrc_d --D4--> A_d explains the candidate. This manuscript expands only
A's one-step table; no earlier unreviewed full table for Dsrc is an input.

We prove G(A_d)>=2 and an exact nine-condition pointwise criterion for
G(A_d)=2. We also prove that the full-domain equality is equivalent to
eight noncentral exclusions on the whole odd d>=3 domain together with
one actual fixed boundary exclusion at c=2. Neither conjunction is
established. Thus original D3 remains open.

## 1. Exact rules and accepted inputs

All operation indices are local to the displayed source. The legal moves
are positive-coordinate decrement, trimming only newly leading zeros;
adjacent merge; and final-coordinate deletion. Internal and final zeros
remain, as in `CRIM4_COMPOSITION_GAME.md`, Sections 1-2.

Zero assertions use the accepted 17-state P/N automaton from
`crim4_family_automaton_check.py`, initial state 0, columns E,N and
accepting states {0,1,2,4,10,14,16}. Only the literal transition data are
read. The old numerical-sweep program is not executed. Rejecting states
never supply exact positive values.

Only the following exact positive contracts are used in the proof of the
A reduction:

| Complete target and value | Exact domain and source |
|---|---|
| G(1,1,0,0,1,1,d,1,0)=1 | odd d>=3; the precise prefix is checked in `CRIM4_Q_ORIGINAL_D4_REDUCTION.md`, Section 9, and the value follows from `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Section 3.3, Theorem 3 |
| G(1,1,0,0,0,1,d,1)=2 | odd d>=3; `CRIM4_Q_D4_O_D3_REPLY.md`, Section 5, the K^(O3) theorem (1) |
| G(1,1,1,1,d,1,1)=2 | odd d>=3, including the actual d=3 endpoint; `CRIM4_Q_FOUR_LEFT_BASE_D3.md`, equation (1) |

Section 5 additionally uses the old lower bound
G(1,1,1,1,1,3,1)>=2 from `CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md`,
equation (1), solely to identify the true limitation of a proposed base.
It is not an exact value-two input. The newly accepted O theorem from
`CRIM4_Q_O_M89_REPLY_TWO.md`, equation (9), is acknowledged in Section 6;
no A-row exclusion is inferred from it.

The one-valued target uses exactly mu=(1,1,0,0,1,1), whose top-to-bottom
rows are (4,3,2,2,2,1) and left-to-right column heights are (6,5,2,1).
All odd-indexed entries are even, so mu is OAE. The exact suffix is
Y_d(1)=(d,1,0). Old Theorem 3 covers odd d>=3 and odd n=1, giving the
claimed value one. No general positive-value preservation for OAE prefixes
is assumed.

## 2. The complete A_d=(1,1,0,0,1,1,d,1,1) table, odd d>=3

A has seven positive coordinates (1,2,5,6,7,8,9), eight adjacent pairs
and a final coordinate. These give sixteen raw legal operations.
Exactly M23=M34=M45 coincide, leaving fourteen distinct children.

For the central row define, separately and on its precise domain,

\[
C_c=(1,1,0,0,1,1,c,1,1),\qquad c\ge2\text{ even}.
\]

This C is not the O-D2 reply family or the older O central child.

| A operation(s) | Complete child | DFA state | Exact information relevant to exclusion of two |
|---|---|---:|---|
| D1 with leading trim | (1,0,0,1,1,d,1,1) | 14 | P, value zero |
| D2 | U2_d=(1,0,0,0,1,1,d,1,1) | 5 | OPEN: G(U2_d)!=2 |
| D5 | (1,1,0,0,0,1,d,1,1) | 12 | drop reaches old (1,1,0,0,0,1,d,1)=2 |
| D6 | U6_d=(1,1,0,0,1,0,d,1,1) | 5 | OPEN: G(U6_d)!=2 |
| D7 | C_(d-1)=(1,1,0,0,1,1,d-1,1,1) | 5 | OPEN pointwise; conditional smaller-A reply in Section 4 |
| D8 | U8_d=(1,1,0,0,1,1,d,0,1) | 5 | OPEN: G(U8_d)!=2 |
| D9 | (1,1,0,0,1,1,d,1,0) | 5 | Exactly one by the precise old OAE-prefix theorem |
| M12 | V12_d=(2,0,0,1,1,d,1,1) | 5 | OPEN: G(V12_d)!=2 |
| M23,M34,M45 | (1,1,0,1,1,d,1,1) | 12 | M23 reaches old (1,1,1,1,d,1,1)=2 |
| M56 | V56_d=(1,1,0,0,2,d,1,1) | 5 | OPEN: G(V56_d)!=2 |
| M67 | V67_d=(1,1,0,0,1,d+1,1,1) | 12 | OPEN: G(V67_d)!=2 |
| M78 | V78_d=(1,1,0,0,1,1,d+1,1) | 5 | OPEN: G(V78_d)!=2 |
| M89 | V89_d=(1,1,0,0,1,1,d,2) | 5 | OPEN: G(V89_d)!=2 |
| drop | (1,1,0,0,1,1,d,1) | 2 | P, value zero |

All U/V names in the table mean only those complete tuples on odd d>=3.
The two actual value-two replies start in their displayed A children.
In the common zero-merge child, M23 merges its second 1 with its third
coordinate zero, leaving exactly four initial ones. Both old positive
targets cover the unchanged odd d>=3, including d=3. Their existence
excludes two from the respective A children; it does not create a direct
value-two option of A.

The D1 move trims only the newly leading zero and leaves the two later
internal zeros behind the new leading 1. D9 retains its final zero.
The central child has an actual positive coordinate d-1>=2. The M67 and
M78 parameters are even d+1>=4, but no positive even theorem is applied
to either unresolved row.

Thus five distinct rows are settled for A's no-two purpose: two zeros,
one exact one, and two actual value-two-reply exclusions. Nine rows remain.

## 3. Exact pointwise criterion: nine genuine conditions

Let the eight-element set of noncentral residual positions be

\[
\mathcal N_d=\{U2_d,U6_d,U8_d,V12_d,V56_d,V67_d,V78_d,V89_d\},
\qquad d\ge3\text{ odd}.
\]

Every complete tuple appears in Section 2. Since the table supplies both
zero and one, independently of all residual conditions,

\[
\boxed{G(A_d)\ge2\quad(d\ge3\text{ odd}).}
\tag{1}
\]

The table is complete, and every row outside N_d and the central C_(d-1)
is already excluded from two. Hence for each fixed odd d>=3,

\[
\boxed{
G(A_d)=2\iff
\left[G(C_{d-1})\ne2\ \land\
 \forall Y\in\mathcal N_d,\ G(Y)\ne2\right].}
\tag{2}
\]

There are exactly nine pointwise conditions in (2). Equivalently,

\[
G(A_d)\ne2\iff
2\in\{G(C_{d-1})\}\cup\{G(Y):Y\in\mathcal N_d\}.
\tag{3}
\]

If one residual value is two, the options contain 0,1,2, so G(A_d)>=3.
Neither alternative is decided here, including at d=3. No unresolved
child is assigned a positive value from its DFA state.

## 4. Full-domain equivalence: eight universal exclusions and the real C2

The fixed boundary is the actual tuple

\[
C_2=(1,1,0,0,1,1,2,1,1).
\tag{4}
\]

For odd d>=5, the central child has the legal decrement

\[
C_{d-1}=(1,1,0,0,1,1,d-1,1,1)
\xrightarrow{D7}
(1,1,0,0,1,1,d-2,1,1)=A_{d-2}.
\tag{5}
\]

The source coordinate is d-1>=4, so the move is legal. The target has
odd parameter d-2>=3. Consequently G(A_(d-2))=2, once established,
excludes two from C_(d-1). This remains a conditional statement; it
does not unconditionally delete the central row from (2).

The precise global reduction is

\[
\boxed{
\begin{aligned}
&[\forall\ d\ge3\text{ odd},\ G(A_d)=2]\\
&\quad\Longleftrightarrow
[G(C_2)\ne2]\ \land\
[\forall\ d\ge3\text{ odd},\ \forall Y\in\mathcal N_d,\ G(Y)\ne2].
\end{aligned}}
\tag{6}
\]

For the forward implication, each N_d member is an A_d option. Also
C2 is the D7 option of A3. No option can equal its parent's value two,
so both right-hand clauses follow.

For the reverse implication, assume both right-hand clauses over exactly
their stated domains. Use induction on n=(d-3)/2, starting at d=3.
At that base, the central row is precisely C2, whose exclusion is assumed;
the eight noncentral exclusions at d=3 are also assumed. Equation (2)
therefore gives A3=2. At a later odd d>=5, the induction hypothesis gives
A_(d-2)=2, and (5) excludes C_(d-1) from two. The eight exclusions at the
current d then complete (2). The rank decreases by one in every call.

This proves the equivalence (6), not either side. The base uses the
actual C2 condition and starts at A3; it does not use or presuppose A1.
The right side has eight whole-domain family conditions and one distinct
fixed boundary condition. The central family for c>=4 is handled only
inside this conditional induction, after the appropriate smaller A has
been proved.

## 5. Why the alternative A1 base cannot be borrowed from O1

Only to identify the proposed base route, write the literal position

\[
A_1=(1,1,0,0,1,1,1,1,1).
\]

There is an actual fixed conjugacy

\[
A_1\cong(1,1,1,1,1,3,1)=I_3.
\tag{7}
\]

The two canonical words are

`ENENNNENENENENEN` and `ENENENENENEEENEN`.

Reversal followed by E/N exchange takes the first to the second.
The old `CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md` proves only the
unconditional bound G(I3)>=2; its I3=2 assertion retains residual
conditions. Thus the source contracts here give only G(A1)>=2.
Neither the source's unresolved branches nor their descendants are
expanded in this note.

The fixed central position does have the literal move

\[
C_2\xrightarrow{D7}A_1.
\tag{8}
\]

An eventual exact A1=2 theorem would be sufficient to establish C2!=2
by (8), but G(A1)>=2 is insufficient. This is only one possible route
to the fixed boundary; (6) requires C2!=2 itself, without requiring any
particular reason for it.

The already accepted O1=(1,1,1,0,0,1,1,1,1) has a different actual
conjugate, X_3(4,2)=(1,1,1,1,3,1,1). It is not the right-hand tuple
of (7). The exact O1 value cannot therefore be substituted for A1.

## 6. The new O theorem and the precise next gap

The source pin includes the accepted theorem
G(O_t)=2 for O_t=(1,1,1,0,0,1,t,1,1), odd t>=3, as well as its
older actual O1 base. This result is fully accepted and no longer a
conditional premise. However it supplies no literal direct reply in
this A table.

Every A child has either eight coordinates or nine coordinates. Each
nine-coordinate child still has third coordinate zero. O_t has nine
coordinates and third coordinate one. Therefore no A child equals O_t.
Likewise no single legal reply from an A child can equal O_t: an
eight-coordinate source cannot gain a coordinate, and a reply preserving
nine coordinates is a decrement and cannot increase the third zero to one.
This rules out only that literal use; it is not a claim that O can never
support a later proof through a different target or conjugacy.

The next selected source is the first noncentral missing row

\[
U2_d=(1,0,0,0,1,1,d,1,1),\qquad d\ge3\text{ odd}.
\tag{9}
\]

The exact next obligation is G(U2_d)!=2 on this domain. No value-two
reply from U2 is currently certified by the contracts used here. Its
complete table has not been expanded in this manuscript, and no proposed
shorter support has been assigned a value. This keeps the next task to
one explicitly named gap rather than opening the old I branches or a
chain of unproved auxiliaries.

The actual original-D3 application remains

\[
(1,1,0,1,1,1,d,1,1)\xrightarrow{D4}A_d.
\tag{10}
\]

If either equivalent side of (6) is eventually established, this is a
single value-two reply and closes original D3. The present conditional
reduction does not do so. The accepted original-parent ledger stays
15/18 for odd d>=5 and 14/18 at d=3, with D3,M23,M45 open and the
additional original D7 boundary open at d=3. No original-parent exact
value, general Q value or staircase formula is concluded.

## 7. Whole-domain DFA profiles and distinctness

Every child word has form u E^(d+b) v. In the following table d=3+2n,
n>=0; q=delta(0,u), the seed exponent is 3+b, r is the seed state,
EE(r)=r, and the final state is delta(r,v). Hence all displayed states
hold on the whole odd domain. The actual d-1=2 seed is retained in the
central row. It is not a positive-value theorem at even parameter two.

| Operations | u | q | Seed exponent | r | EE(r) | v | Final |
|---|---|---:|---:|---:|---:|---|---:|
| D1 | `ENNNENEN` | 3 | 3 | 11 | 11 | `NENEN` | 14 |
| D2 | `ENNNNENEN` | 5 | 3 | 8 | 8 | `NENEN` | 5 |
| D5 | `ENENNNNEN` | 12 | 3 | 15 | 15 | `NENEN` | 12 |
| D6 | `ENENNNENN` | 7 | 3 | 8 | 8 | `NENEN` | 5 |
| D7 | `ENENNNENEN` | 10 | 2 | 2 | 2 | `NENEN` | 5 |
| D8 | `ENENNNENEN` | 10 | 3 | 4 | 4 | `NNEN` | 5 |
| D9 | `ENENNNENEN` | 10 | 3 | 4 | 4 | `NENN` | 5 |
| M12 | `EENNNENEN` | 5 | 3 | 8 | 8 | `NENEN` | 5 |
| M23,M34,M45 | `ENENNENEN` | 12 | 3 | 15 | 15 | `NENEN` | 12 |
| M56 | `ENENNNEEN` | 5 | 3 | 8 | 8 | `NENEN` | 5 |
| M67 | `ENENNNEN` | 3 | 4 | 9 | 9 | `NENEN` | 12 |
| M78 | `ENENNNENEN` | 10 | 4 | 2 | 2 | `NEN` | 5 |
| M89 | `ENENNNENEN` | 10 | 3 | 4 | 4 | `NEEN` | 5 |
| drop | `ENENNNENEN` | 10 | 3 | 4 | 4 | `NEN` | 2 |

The accepted set contains 14 and 2, giving the two claimed zeros.
All other states reject; the one positive value and the two no-two
replies are justified only by Section 1's exact contracts.

The table lists every positive decrement, adjacent merge and drop.
The grouped zero merges are literally equal tuples. For any other two
rows, first compare their lengths, then solve every coordinate equation
(a_i-a'_i)d+(b_i-b'_i)=0 simultaneously. Every solution set has empty
intersection with odd d>=3. The author record retains all 91 exact pair
comparisons, so no additional collision is hidden at d=3.

## 8. Author record, replay and acceptance boundary

The companion `author_inventory.py` is self-contained Python using only
the standard library. It accepts `--repo`, `--proof-dir`, and `--output`.
It reads the named sources via git show at the fixed accepted commit,
parses only the literal DFA table, and reconstructs exactly this one
named affine A table. The proof file and script may be copied flat into
another directory and replayed with a fresh output path, for example:

```sh
python3 author_inventory.py --repo /path/to/repository --proof-dir /path/to/proof-directory --output /path/to/new-author-record.json
```

The record includes the actual UTC start/end times, argv, program hash
and full program source, pinned source hashes, frozen proof hash, counts,
complete observations, exception tracebacks if any, and the actual exit
code. It refuses to overwrite an earlier record. A replay is author
structural evidence; it is not an independent review decision.

The only complete table has 16 raw operations, 14 within-table rows,
91 affine pair comparisons and 14 EE profiles. Five specified edges are
checked separately: the original-D3 source relation, two old value-two
replies, the d>=5 central reply, and the actual C2-to-A1 edge. There is
one literal OAE-prefix check and one actual fixed conjugacy. No new exact
positive-value family or complete mex equality is asserted.

The pointwise and full-domain equivalences require mathematical review
of the text and exact source contracts; no script-derived grade stands
in for that review. No SG evaluator, recursive game tree, numeric
parameter sweep, old mathematical checker, Reviewer/fresh-Verifier code,
CI or proof-assistant formalization is used.

## Appendix. Fixed accepted-source byte bindings

The following are the exact bytes read at the source pin above. Source
programs were not executed.

| Source under research/ | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| `CRIM4_Q_ORIGINAL_D4_REDUCTION.md` | `4d6772fd03b26fefc29dfd0e04d8a343071adc7e9c65780b1f1e4c74e1a6c7f8` |
| `CRIM4_Q_D4_O_D3_REPLY.md` | `cf205ab8428ce7408a48771235175858750c9a32f306db5f232b0445df622806` |
| `CRIM4_Q_FOUR_LEFT_BASE_D3.md` | `d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd` |
| `CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md` | `e6877709bc1a9375f060bace5948c084d076a6ff908dcd7494ab291996b0e86b` |
| `CRIM4_Q_O_M89_REPLY_TWO.md` | `e1226d68188656651ff6f6c11dfb147c45410340b1533a86d041a72cecfe210c` |
| `CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md` | `75a0fd27aed04f1a5e29475d3c447eb7737306546963f5161821dfd39c3730e2` |
