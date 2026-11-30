# Q module: the separate d=3 endpoint for the D8 reply

**Status:** independently reviewed for the stated scope. See the
[D8 review record](../audit/CRIM4_Q_D8_REVIEW.md) for the separate
Reviewer and fresh-context Verifier evidence. The combined all-odd
D8 result is stated in [Q Section 25](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#25-terminal-zero-replies-close-original-d8-30-november-2026).
**Accepted input checkpoint:** `b0d32b10887aee19d98c3dde1443591f208e63d5`.
**Scope:** the single fixed endpoint needed by the central-decrement child
of `K_3=(1^6,3,0,1)`.

This note proves the fixed support and its immediate exclusion:

\[
\boxed{G(J)=1,\qquad J=(1^6,2,0,0),}
\tag{1}
\]
\[
\boxed{G(C)\ne1,\qquad C=(1^6,2,0,1).}
\tag{2}
\]

The move `C -> J` decrements the final 1. Thus (2) is precisely the
central-decrement exclusion required in the complete D8 child list at
`d=3`. Together with the other eight non-P-child exclusions supplied
by the separate D8 proof, it closes `G(K_3)=1`. The eight other
exclusions are neither assumed nor re-proved in the proof of (1).

No formula with the hypothesis `c>=4` is used at `c=2`.
In particular (1) is not an OAE lift of the bare width-two rectangle
`(2,0,0)`. The proof uses the conjugate fixed position

\[
T_6=(3,0,1^6),\qquad
\bigl((EN)^6EE NNN\bigr)^{\mathsf t}=EEE NN(EN)^6.
\tag{3}
\]

## 1. Exact accepted inputs

Every source in this section is fixed at the checkpoint above. Its
filename, section and actual parameter domain are part of the input.

| Input used here | Exact source |
|---|---|
| Increment moves, leading-zero trimming, and boundary-word encoding | `research/CRIM4_COMPOSITION_GAME.md`, Sections 1--2 only |
| EE/NN even-length words are P | `research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Lemma 1 |
| An odd-length word beginning EEE and ending NNN has SG 1; all its children remain EE-initial P words | `research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Corollary 1.1 |
| `G(3,1^5,0)=1` | `research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md`, Lemma 2 with odd spike 3 and odd tail length 5 |
| The exact S2 all-P suffix lift | `research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`, Section 1; its legal paired prefix replies explicitly include the interface merge |
| `G(T_2)=1`, where `T_2=(3,0,1,1)` | `research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md`, Section 2.1, equation (2.1) and its conjugation statement |
| `G(T_R)=1`, where `T_R=(3,0,3,1)` | `research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md`, Section 2.2, equation (2.2) |
| `G(T_4)=1`, where `T_4=(3,0,1^4)` | `research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md`, Section 4, equation (4.1) |
| `G(1^4,4,0,0)=1` | `research/CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md`, Section 2.1, equation (3), applied at actual even `c=4` and OAE prefix `S4` |
| The complete 17-operation/16-child P/N table of `K_d`, including `d=3` | `research/CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md`, Section 5 |

The fixed 17-state P/N DFA has accepting states
`{0,1,2,4,10,14,16}`. Literal transition data are recorded in
`research/crim4_family_automaton_check.py`. Only those literal data
are used; that old script is not run. A rejecting state never supplies
a positive nimber.

Conjugation reverses the boundary word and swaps E and N, and preserves
SG. Every move label below is local to its displayed parent:
`Di` is decrement coordinate i, `Mij` merges adjacent coordinates i,j,
and `drop` deletes the last coordinate. Internal and trailing zeros are
retained. Actual reply labels are local to the child, not to its parent.

## 2. Six fixed all-P terminal-zero supports

We first record a direct one-step observation. Let a canonical word
have odd length, begin EEE and end with exactly NN. Suppose deletion
of either final N gives a known P word. Then every option is P.
Indeed a deletion outside the final NN keeps initial EE and final NN,
has even length, and involves no canonical trimming. Lemma 1 gives P.
Either final-N deletion gives the stipulated same P word. These are
all legal boundary-letter deletions, so the option-value set is exactly
`{0}` and the SG value is 1.

Apply this observation to the following six explicitly named positions.
Each has word length 13, begins EEE, and ends with exactly NN.
The last column gives the successive DFA states after each complete
increment block of the final-zero deletion target; its terminal state
is always accepting state 2.

| Name | Position, of SG 1 | Final-zero deletion target | DFA block-state trace |
|---|---|---|---|
| H1 | `(3,3,1,1,0)` | `(3,3,1,1)` | `8,2,8,2` |
| H2 | `(3,0,3,2,0)` | `(3,0,3,2)` | `8,5,5,2` |
| H3 | `(3,0,0,1,3,0)` | `(3,0,0,1,3)` | `8,5,2,8,2` |
| H4 | `(3,0,1,1,2,0)` | `(3,0,1,1,2)` | `8,5,5,5,2` |
| H5 | `(3,1,1,3,0)` | `(3,1,1,3)` | `8,2,8,2` |
| H6 | `(3,0,1,4,0)` | `(3,0,1,4)` | `8,5,5,2` |

This is a complete one-step proof of all six values, not a positive
value inferred from their own rejecting states. As a transcription
check, their respective raw-operation/distinct-child counts are
`9/8, 8/6, 9/6, 10/8, 9/8, 8/6`. All of those children are P by
the argument just given; no further child expansion is used.

## 3. Two short value-one supports

### 3.1 A=(3,0,3,1,1,1)

There are five positive-coordinate decrements, five adjacent merges,
and final deletion: 11 raw operations. The only duplicate is
`M12=M23`, so the following list contains all ten distinct children.

| Operation | Child | DFA state | P fact or actual SG-1 reply |
|---|---|---:|---|
| D1 | `(2,0,3,1,1,1)` | 2 | P |
| D3 | `(3,0,2,1,1,1)` | 8 | D3 -> `T_4=(3,0,1,1,1,1)` |
| D4 | `(3,0,3,0,1,1)` | 2 | P |
| D5 | `(3,0,3,1,0,1)` | 8 | D6 -> `(3,0,3,1,0,0)` |
| D6 | `(3,0,3,1,1,0)` | 2 | P |
| M12 or M23 | `(3,3,1,1,1)` | 8 | D5 -> H1 |
| M34 | `(3,0,4,1,1)` | 2 | P |
| M45 | `(3,0,3,2,1)` | 8 | D5 -> H2 |
| M56 | `(3,0,3,1,2)` | 2 | P |
| drop | `(3,0,3,1,1)` | 5 | drop -> `T_R=(3,0,3,1)` |

The additional target `(3,0,3,1,0,0)` has odd word length 13,
starts EEE, and ends NNN. Its value is 1 by the accepted
Corollary 1.1. H1 and H2 were proved in Section 2; T4 and TR are
the exact accepted values listed in Section 1.

Every non-P child has an SG-1 option and therefore avoids 1. A P
child exists, so the complete mex is 1:

\[
G(A)=G(3,0,3,1,1,1)=1.
\tag{4}
\]

### 3.2 B=(3,0,1,1,3,1)

Again there are 11 raw operations and ten distinct children, with
the sole duplicate `M12=M23`.

| Operation | Child | DFA state | P fact or actual SG-1 reply |
|---|---|---:|---|
| D1 | `(2,0,1,1,3,1)` | 2 | P |
| D3 | `(3,0,0,1,3,1)` | 8 | D6 -> H3 |
| D4 | `(3,0,1,0,3,1)` | 2 | P |
| D5 | `(3,0,1,1,2,1)` | 8 | D6 -> H4 |
| D6 | `(3,0,1,1,3,0)` | 2 | P |
| M12 or M23 | `(3,1,1,3,1)` | 8 | D5 -> H5 |
| M34 | `(3,0,2,3,1)` | 2 | P |
| M45 | `(3,0,1,4,1)` | 8 | D5 -> H6 |
| M56 | `(3,0,1,1,4)` | 2 | P |
| drop | `(3,0,1,1,3)` | 5 | drop -> `T_2=(3,0,1,1)` |

All displayed replies have value 1 by Section 2 or the exact accepted
T2 theorem. Thus zero occurs and no child has value one:

\[
G(B)=G(3,0,1,1,3,1)=1.
\tag{5}
\]

## 4. Three paired-zero targets for T6

The first three non-P tail-decrement children of T6 will use:

\[
\begin{aligned}
P_L&=(3,0,0,0,1,1,1,1),\\
P_M&=(3,0,1,1,0,0,1,1),\\
P_R&=(3,0,1,1,1,1,0,0).
\end{aligned}
\tag{6}
\]

All three have SG 1, for distinct explicit reasons:

1. `P_L` is conjugate to `(1^4,4,0,0)`. The accepted protected
   suffix theorem is applied at **c=4**, its valid lower endpoint,
   with OAE prefix S4. This is not the unproved substitution c=2.
2. `P_M` is conjugate to `(1,1,3,1,2,0,0)`, namely S2 meld
   `W=(3,1,2,0,0)`. The word W has odd length 11, begins EEE and
   ends NNN. The same is true of `W^{+2}=(5,1,2,0,0)`, of length
   13. Corollary 1.1 makes every option of each an EE-initial P
   word. Thus the **exact accepted S2 all-P suffix lift** in
   `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`, Section 1, applies. Its four
   prefix replies are the already proved legal replies to W or
   W^{+2}; suffix children are P by EE-initial OAE P preservation.
   No new general OAE positive-value lift is being asserted.
3. `P_R` itself has odd word length 15, begins EEE, and ends NNN,
   so the accepted Corollary 1.1 applies directly.

## 5. Complete endpoint mex at T6

For `T_6=(3,0,1,1,1,1,1,1)`, there are seven positive-coordinate
decrements, seven adjacent merges, and final deletion: 15 raw
operations. The only duplicate is `M12=M23`; the following 14 rows
are all the distinct children.

| Operation | Child | DFA state | P fact or actual SG-1 reply |
|---|---|---:|---|
| D1 | `(2,0,1,1,1,1,1,1)` | 2 | P |
| D3 | `(3,0,0,1,1,1,1,1)` | 8 | D4 -> PL |
| D4 | `(3,0,1,0,1,1,1,1)` | 2 | P |
| D5 | `(3,0,1,1,0,1,1,1)` | 8 | D6 -> PM |
| D6 | `(3,0,1,1,1,0,1,1)` | 2 | P |
| D7 | `(3,0,1,1,1,1,0,1)` | 8 | D8 -> PR |
| D8 | `(3,0,1,1,1,1,1,0)` | 2 | P |
| M12 or M23 | `(3,1,1,1,1,1,1)` | 8 | D7 -> `(3,1^5,0)` |
| M34 | `(3,0,2,1,1,1,1)` | 2 | P |
| M45 | `(3,0,1,2,1,1,1)` | 8 | M34 -> A |
| M56 | `(3,0,1,1,2,1,1)` | 2 | P |
| M67 | `(3,0,1,1,1,2,1)` | 8 | M56 -> B |
| M78 | `(3,0,1,1,1,1,2)` | 2 | P |
| drop | `(3,0,1,1,1,1,1)` | 5 | drop -> `T_4=(3,0,1^4)` |

The seven P children have value zero. The other seven children have
actual SG-1 replies, justified in Sections 1, 3 and 4. They therefore
avoid 1. This complete mex proves `G(T_6)=1`. Conjugation (3) proves
`G(J)=1`, and the actual final-1 decrement `C -> J` proves (2).

For clarity, direct enumeration in the original coordinates of J has
16 raw increment operations and 14 distinct children, with the only
duplicate group `M78=M89=drop`. Raw-operation counts need not be
preserved by conjugation because different increment operations can
give the same board; the 14 distinct option boards are preserved.

## 6. Dependency order, limits and narrow transcription check

The acyclic dependency order is:

1. the exact accepted results in Section 1;
2. the six all-P supports H1--H6, and the three directly justified
   targets PL, PM, PR;
3. A and B, using only stage 1 and stage 2;
4. T6, then its conjugate J, then the exclusion C != 1.

No whole Q formula, unknown staircase value, odd five-left I value,
or current value of K3 enters a premise. The c>=4 protected suffix
theorem is used once, at actual c=4. This separate endpoint does not
close the **original parent** X3(6,2)'s D7 obligation; that is a
different child from the central-decrement child C of K3.

The companion static checker inspects exactly the six named H supports
and the three named parents A,B,T6, plus literal conjugations and actual
reply operations. Their tables contain 90 raw operations and 76
distinct children counted separately by parent, with 17 explicitly
listed non-P-child replies. It has no SG routine, no recursion, no
parameter scan, and no old program execution. The proof of the positive
values is the complete mex argument above, not the checker's output.

## 7. Fixed accepted source manifest

All hashes are SHA-256 at the accepted input checkpoint.

| Source under `research/` | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| `CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md` | `ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9` |
| `CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md` | `38c0d987aff092898520b51396e249a9350781ab3c3d5d10ca88ee59d6a7babc` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
