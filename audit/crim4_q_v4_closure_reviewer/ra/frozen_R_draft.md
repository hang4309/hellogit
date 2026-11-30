# Q-only R-prefix target: complete symbolic proof from the new H/K inputs

Author draft; no independent review is claimed.

Fixed repository: `/workspace/scratch/261f044369bd/open-math-research`.
Fixed HEAD: `064d7b7d2f1e389a07e329b8e4357ba1e5895bed`.
The repository was read only. All work products are in this distinct scratch directory.
Planned repository filename, for later authorized publication: `research/CRIM4_Q_R_FOUR_RIGHT_ONES.md`.

## 1. Scope and notation

Let `R=(3,1)`, `S=(1,1)`, and `D=(2,0)`. Meld means boundary-word concatenation, hence literal concatenation of the displayed increment sequences. Set

\[
Q^R_d=R\diamond(d,1,1,1,1),\qquad d\ge5\text{ odd}.
\]

The selected instance is `Q^R_5=(3,1,5,1,1,1,1)`. Its exact value is derived below, not assumed. This is an author draft whose two new H/K input proofs are supplied separately by the root author and await independent review.

The statements derived below are:

1. `G(R meld(d,1,2))=G(R meld(d,1,1,2))=1` for every odd `d>=5`.
2. `G(R meld(c,2,1))=2` for every even `c>=4`, using the separately supplied H/K proofs.
3. `G(R meld(d,2,0,1))=2` for every odd `d>=5`, using the H proof.
4. All fourteen immediate children of `Q^R_d` avoid SG 2, while zero and one occur. Therefore
   \[
   G(3,1,d,1,1,1,1)=2\qquad(d\ge5\text{ odd}).
   \]

No theorem for the general even-n R strip is claimed. The proof uses only the two short auxiliaries needed at n=4.

All parameter families in this draft are symbolic and unbounded on their displayed domains. There is no SG evaluator, recursive game-tree expansion, parameter sweep, old-test rerun, or CI execution.

## 2. Fixed inputs and exact domains

Abbreviations refer to the source manifest at the end.

| Input | Domain and source |
|---|---|
| `G(d,1^n)=2` | Odd `d>=5`, even `n>=4`; Old Theorem 8 |
| `G(S meld(d,1^n))=2` | Odd `d>=5`, even `n>=4`; S2 Section 7 |
| `G(D meld(d,1^n))=2` | Odd `d>=5`, even `n>=4`; DC Section 7 |
| `G(R meld F_{c,1}(q))=2` | Even `c>=4`, `q>=0`; Four I.5 |
| `G(R meld F_{d,2}(q))=2` | Odd `d>=5`, `q>=0`; Four I.5 |
| `G(R meld Z_d(p,q))=2` | Odd `d>=5`, `p,q>=0`; TwoGap Theorem (1) |
| `G(R meld(d,1^n,0))=1` | Odd `d>=3`, positive odd `n`; Old Theorem 3, since R is OAE |
| OAE prefix preserves P suffixes beginning EE | Old Lemma 3.1 |
| `G(d,1^n)=0` | Odd `d>=3`, odd `n>=1`; adopted odd-spike/odd-total theorem used in Old |
| `G(U_c)=2`, `U_c=(3,0,c,1)` | Even `c>=2`; Four I.4.1 |
| `G(R meld(d,2))=1` | Odd `d>=3`; TerminalTwo Section 6.2 |
| Bare, S- and D-prefixed `E_c(0)` and `J_d(0,0)` have SG 2 | Even `c>=4`, odd `d>=5`; Old 6.2/6.4, S2 4.2/5.2, DC 4/5 |

Here `F_{c,k}(q)=(c,1^q,0^k,1)`, `Z_d(p,q)=(d,1^p,0,1^q,0,1)`, `E_c(0)=(c,2,1)`, and `J_d(0,0)=(d,2,0,1)`.

Four I.1 proves the geometric legality of the R-prefix paired replies. Its contractions are S, D, or the empty prefix with the suffix's initial increment raised by 4. All parameter shifts preserve the quoted domains.

For completeness, if the suffix is `W=(a,rest)`, the four distinct prefix-child types and their one-step replies are exactly:

| First prefix operation | Child | Reply target |
|---|---|---|
| Decrement first 3 | `(2,1,a,rest)` | Decrement first 2 to `S meld W` |
| Decrement prefix 1 | `(3,0,a,rest)` | Decrement first 3 to `D meld W` |
| Merge 3 and prefix 1 | `(4,a,rest)` | Merge 4 with a to `(a+4,rest)` |
| Merge prefix 1 with a | `(3,a+1,rest)` | Merge 3 with a+1 to `(a+4,rest)` |

Thus the E and J applications below call precisely S, D, and bare targets in their already-proved domains. The interface operation is in this table and is not counted again among suffix merges.

### 2.1 Two separately proved new inputs

The root author's H/K note supplies

\[
G(H_d)=2,\quad H_d=(3,0,d,2,1),\quad d\ge3\text{ odd},
\tag{HK.1}
\]
\[
G(K_c)=2,\quad K_c=(3,0,c,3),\quad c\ge2\text{ even}.
\tag{HK.2}
\]

These are new symbolic theorems, not fixed-repository inputs or empirical SG values. The frozen external author input is `/workspace/scratch/261f044369bd/q_r_replacement_draft.md`, SHA-256 `95c478316907b8741ecbb61469797549ae59ab86b692cec53825460513e2e668`; its planned repository filename is `research/CRIM4_Q_R_SHORT_REPLACEMENTS.md`. The derivation in this file treats (HK.1) and (HK.2) as precisely delimited proof dependencies and does not reprove or independently grade them. Neither may depend on the R E, R J, or R X conclusions in this file. Independent review of both drafts remains separate.

## 3. Two terminal-two values after R

Write `T_d(t)=R meld(d,1^t,2)`. We prove

\[
G(T_d(1))=G(T_d(2))=1\qquad(d\ge5\text{ odd}).
\tag{3.1}
\]

### 3.1 Independent lower bound

For `L_d=R meld(d,1,1)`, final deletion reaches `R meld(d,1)`, which is P by the odd-spike theorem and OAE P preservation. Final decrement reaches `R meld(d,1,0)`, of SG 1 by Old Theorem 3. Consequently

\[
G(L_d)\ge2.
\tag{3.2}
\]

This does not assign its exact value and does not depend on the target `Q^R_d`.

### 3.2 Every R-prefix child of a T position is P

This is an optional direct fixed-DFA proof, avoiding any new positive-value prefix theorem. The four distinct prefix children, including the interface, are

\[
(2,1,d,1^t,2),\quad(3,0,d,1^t,2),\quad
(4,d,1^t,2),\quad(3,d+1,1^t,2).
\]

For the first three, the prefix before `E^d N` ends in state 5. Since d is odd, `E^d N` takes state 5 to state 5. For the fourth, the initial `E^3 N` ends in state 8; even `E^(d+1) N` takes state 8 to state 5. In every case `(EN)^t` fixes state 5, and `EEN` takes state 5 to accepting state 2.

All identities use only the four-state transition table already printed in Old Lemma 1:

| State | E | N |
|---|---:|---:|
| 2 | 4 | 5 |
| 4 | 2 | 8 |
| 5 | 8 | 2 |
| 8 | 5 | 5 |

Thus all four prefix children are P for every `t>=0` and odd `d>=5`. Equivalently, for the weaker exclusion of value 1 one could use the already-proved bare/S/D T(1),T(2) values and Four I.1; the direct argument above is sufficient on its own.

### 3.3 Complete suffix lists and mexes

For `t=1`, the six suffix children, retaining R, are

\[
(d-1,1,2),\ (d,0,2),\ (d,1,1),\
(d+1,2),\ (d,3),\ (d,1).
\]

Old Lemma 7 proves that every bare item except `(d,1,1)` is P and starts EE. They remain P after R. The exceptional item is `L_d>=2` from (3.2), hence is not 1. All prefix children are P by Section 3.2. There is a zero option and no one option, so `G(T_d(1))=1`.

Therefore `G(R meld(d,1,3))!=1`: decrementing its final 3 reaches `T_d(1)=1`.

For `t=2`, the eight suffix children are

\[
(d-1,1,1,2),\ (d,0,1,2),\ (d,1,0,2),\ (d,1,1,1),
\]
\[
(d+1,1,2),\ (d,2,2),\ (d,1,3),\ (d,1,1).
\]

Old Lemma 7 proves that the first six bare children are P and start EE, hence remain P after R. The seventh avoids 1 by the preceding paragraph; the eighth avoids 1 by (3.2). Prefix children are P. Again the complete mex is 1. This proves (3.1) for the full stated domain, including d=5.

## 4. All fourteen immediate children of the selected R family

There are seven positive-coordinate decrements, six adjacent merges, and one final deletion. For odd `d>=5` these give fourteen distinct children. In the table, a move written as a reply is one legal move from the displayed child, not from the original parent.

| Move from `(3,1,d,1,1,1,1)` | Child | Exclusion of SG 2 |
|---|---|---|
| D1 | `(2,1,d,1^4)` | Decrement first 2 to `S meld(d,1^4)=2` by S2 |
| D2 | `(3,0,d,1^4)` | Decrement first 3 to `D meld(d,1^4)=2` by DC |
| D3 | `R meld(d-1,1^4)` | Decrement penultimate tail 1 to `R meld F_{d-1,1}(2)=2` |
| D4 | `R meld(d,0,1,1,1)` | Decrement penultimate tail 1 to `R meld Z_d(0,1)=2` |
| D5 | `R meld(d,1,0,1,1)` | Decrement penultimate tail 1 to `R meld F_{d,2}(1)=2` |
| D6 | `R meld(d,1,1,0,1)` | Decrement d to `R meld F_{d-1,1}(2)=2` |
| D7 | `R meld(d,1,1,1,0)` | Exact SG 1 by Old Theorem 3 |
| M12 | `(4,d,1^4)` | Merge 4 with d to bare `(d+4,1^4)=2` |
| M23 | `(3,d+1,1^4)` | Merge 3 with d+1 to bare `(d+4,1^4)=2` |
| M34 | `R meld(d+1,1^3)` | Decrement penultimate tail 1 to `R meld F_{d+1,1}(1)=2` |
| M45 | `R meld(d,2,1,1)` | Decrement its penultimate 1 to `R meld J_d(0,0)=2` by Section 5 |
| M56 | `R meld(d,1,2,1)` | Merge d with its following 1 to `R meld E_{d+1}(0)=2` by Section 6 |
| M67 | `R meld(d,1,1,2)` | Exact SG 1 by Section 3 |
| Final deletion | `R meld(d,1,1,1)` | P by odd-spike theorem and OAE P preservation |

Every call to `F_{d-1,1}` has even `d-1>=4`; every call to `F_{d+1,1}` has even `d+1>=6`; the odd F/Z calls have `d>=5`. The bare shift `d+4` is odd and at least 9. The S/D strips are used only at n=4, which is inside their proved range.

The two newly supplied replies are legal for all odd `d>=5`: the J target has the same d, and the E target has even `c=d+1>=6`. Consequently every one of the fourteen children avoids 2. Final deletion and D7 (also M67) supply zero and one. The complete mex is

\[
G(Q^R_d)=2\qquad(d\ge5\text{ odd}).
\tag{4.1}
\]

At the selected value `d=5`, this gives `G(3,1,5,1,1,1,1)=2`. Twelve exclusions use only the fixed inputs and Section 3; the remaining two use the new H/K chain. This distinction records dependencies and does not count either new exclusion as an old theorem.

## 5. The short J theorem

Set

\[
\mathcal J_d=R\diamond(d,2,0,1),\qquad d\ge5\text{ odd}.
\]

Its four prefix-child types avoid 2 by Four I.1 and the already-proved bare/S/D J values. The remaining six distinct suffix-child types are:

| Child, with R retained | Value or single reply |
|---|---|
| `(d-1,2,0,1)` | Merge d-1 with 2 to `F_{d+1,1}(0)=2` after R |
| `(d,1,0,1)` | Decrement the internal 1 to `F_{d,2}(0)=2` after R |
| `(d,2,0,0)` | SG 1 by protected EEE/NNN ends, odd total length |
| `(d+2,0,1)` | Decrement d+2 to `F_{d+1,1}(0)=2` after R |
| `(d,2,1)` | Decrement R's second increment to `H_d=(3,0,d,2,1)=2` by (HK.1) |
| `(d,2,0)` | P by protected EE/NN ends, even total length |

Merging the 2 with its zero and merging that zero with the final 1 give the same displayed `(d,2,1)` child. There is no legal decrement of the zero coordinate.

The whole word of `mathcal J_d` has length `d+13`; dropping the final 1 has length `d+11`, even, and decrementing it has length `d+12`, odd. Since R starts EEE, the quoted protected-ends statements apply to the entire canonical words directly. No positive-value OAE preservation is being assumed.

Every child avoids 2, and final decrement/deletion give one/zero. The complete ten-child mex gives

\[
G(\mathcal J_d)=2\qquad(d\ge5\text{ odd}).
\tag{5.1}
\]

The H call has odd `d>=5`, inside the independent H domain `d>=3`. The M45 child in Section 4 therefore avoids 2 by its one-step reply to `mathcal J_d`. No general R-prefixed J family is needed.

## 6. The short E theorem

Set

\[
\mathcal E_c=R\diamond(c,2,1),\qquad c\ge4\text{ even}.
\]

Its four prefix-child types avoid 2 by Four I.1 and the already-proved bare/S/D E values. The six suffix-child types are:

| Child, with R retained | Value or single reply |
|---|---|
| `(c-1,2,1)` | Decrement R's second increment to `H_{c-1}=(3,0,c-1,2,1)=2` by (HK.1) |
| `(c,1,1)` | Decrement the penultimate 1 to `F_{c,1}(0)=2` after R |
| `(c,2,0)` | SG 1; proof below |
| `(c+2,1)` | Decrement R's second increment to `U_{c+2}=(3,0,c+2,1)=2` |
| `(c,3)` | Decrement R's second increment to `K_c=(3,0,c,3)=2` by (HK.2) |
| `(c,2)` | P by the bare even-spike terminal-two DFA identity and OAE P preservation |

For the one witness, the whole word `R meld(c,2,0)` has odd length `c+11`, begins EEE, and ends NN. Any deletion other than either of the last two Ns preserves initial EE and terminal NN at even length, and is P by Old Lemma 1. Deleting either exceptional N yields `R meld(c,2)`, P as stated in the final row. Thus all children are P, and the mex is 1. This argument correctly uses NN; it does not misapply the separate NNN corollary.

Every child avoids 2, and final decrement/deletion give one/zero. The complete ten-child mex therefore gives

\[
G(\mathcal E_c)=2\qquad(c\ge4\text{ even}).
\tag{6.1}
\]

The new input calls are valid even at c=4: `c-1=3` lies inside (HK.1), and `c=4` lies inside (HK.2). Section 4 needs only `c=d+1>=6`. The U target has even parameter `c+2>=6`, inside Four I.4.1's domain beginning at 2.

## 7. Acyclic assembly and precise scope

The dependency order is:

1. Fixed repository inputs; independent root H/K proof.
2. R T(1),T(2), using only fixed P/N and terminal-zero facts.
3. Short R J using fixed contracted-prefix J values, fixed R F values, and H.
4. Short R E using fixed contracted-prefix E values, fixed R F/U values, and H/K.
5. The full fourteen-child mex of `Q^R_d` at n=4.

Neither R J nor R E uses the target R X value. The T proof uses only the independent lower bound `G(R meld(d,1,1))>=2`, never an exact value for that family. H/K must remain independent of this chain; the root author's separate proof supplies that dependency check.

The theorem gives the common SG-2 reply required by the M1,2 and M2,3 children of `X_d(4,4)`. It does not alone claim the last M7,8 exclusion, the general even-n R strip, the full four-left-one strip, general Q exclusion, exact Q=3, or the staircase conclusion. The separate A E theorem may use the R E theorem from Section 6; that subsequent use is outside this proof.

The R terminal-two formula at t=0 remains `G(R meld(d,2))=1`, so the D/C p=0 E reply that deletes a final 1 has the wrong target value for R. The H reply replaces it. R's even row and odd rectangle also have SG 1; no D/C M-boundary argument has been copied to R. No R M theorem is needed.

This analysis uses only one-step classifications of named arbitrary-parameter families and fixed four-state transition identities. No descendants were recursively enumerated. No finite numerical SG values were used as unexplained bases. No source edits or publication were performed.

## 8. Source hashes at the fixed HEAD

All paths below are relative to the fixed repository.

| Abbreviation | Source | SHA-256 |
|---|---|---|
| Moves | `research/CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| Old | `research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | `9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415` |
| S2 | `research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` |
| Four | `research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| TerminalTwo | `research/CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md` | `2da770257b61926ac3518d2f1a475204778395ef75dd502443b0885d4c69e33f` |
| DC | `research/CRIM4_Q_DC_PREFIX_X_STRIPS.md` | `e9971dfa4d6a519c3337f92ab5ca858f82d3c5a66ef0d40566271a808ce27ccf` |
| TwoGap | `research/CRIM4_Q_FOUR_LEFT_TWO_GAPS.md` | `123ec6148083ada4af4b1b15d160027b31175b3b7eeca7fcdd7c4456d9e55a96` |
| Current V4 | `research/CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md` | `b3f15d725cbbe35bd3c2f9a1e04a28e5606a59d4f441735b301dfc106646000c` |
| M67 correction | `research/CRIM4_Q_V4_CENTRAL_MERGE_REPLY.md` | `ea15228d5ef25c17dc8f8ffde8f9797dc8173fea3d9c8fb65db2ac6bdcc0fb9d` |

The separate new input, not part of the fixed HEAD, is:

| Abbreviation | Frozen author source | SHA-256 |
|---|---|---|
| H/K | `/workspace/scratch/261f044369bd/q_r_replacement_draft.md` | `95c478316907b8741ecbb61469797549ae59ab86b692cec53825460513e2e668` |
