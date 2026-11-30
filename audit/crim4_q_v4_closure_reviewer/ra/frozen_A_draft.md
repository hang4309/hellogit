# Q module: closing the four-left-one v=4 case

**Status:** complete author proof draft from the fixed inputs and the separately
authored new R theorems specified below. Independent review remains pending;
this document does not claim approval of its own proof or either external draft.

**Fixed repository checkpoint:** `064d7b7d2f1e389a07e329b8e4357ba1e5895bed`.

**Planned repository filename:** `research/CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md`.
This working file is outside the repository; no repository edit or publication
is performed by this draft.

## 1. Statements, notation and new inputs

Write

\[
X_d(a,b)=(1^a,d,1^b),\qquad
S=(1,1),\ D=(2,0),\ R=(3,1),\ C=(1,1,0,0),\ A=(1,1,1,1).
\]

Meld means concatenation of canonical boundary words. All five prefixes are
OAE, as established in Four I.1. Define the two specified suffixes

\[
E_c(0)=(c,2,1),\qquad W_c=(c,2,0).
\]

This draft proves

\[
\boxed{G(A\diamond E_c(0))=2\qquad(c\ge4\text{ even}),}
\tag{1.1}
\]

and uses it to close the last right-merge child and the v=4 parent:

\[
\boxed{G(1^4,d,1,2,1)\ne2\qquad(d\ge5\text{ odd}),}
\tag{1.2}
\]

\[
\boxed{G(X_d(4,4))=2\qquad(d\ge5\text{ odd}).}
\tag{1.3}
\]

The resulting immediate corollary is

\[
\boxed{G(X_c(5,4))\ne2\qquad(c\ge4\text{ even}).}
\tag{1.4}
\]

### 1.1 Explicit external NEW inputs

The separate **R proof**, planned as `CRIM4_Q_R_FOUR_RIGHT_ONES.md`, supplies
exactly these two new theorems used in this document:

\[
G(R\diamond E_c(0))=2\qquad(c\ge4\text{ even}),
\tag{R.E}
\]

\[
G(R\diamond(d,1^4))=2\qquad(d\ge5\text{ odd}).
\tag{R.X4}
\]

They are Sections 6 and 4, respectively, of the frozen external author draft

`/workspace/scratch/261f044369bd/r_strip_drafter_064d7b7/R_TARGET_PROOF_DRAFT.md`,

SHA-256
`1556ace9bedab473081f2ef410f73a6212d313eeb8baae8567f1a65eb34dbb67`.

These statements are new proof dependencies, not results already present at
the fixed repository HEAD. The R proof in turn binds the separate H/K input

`/workspace/scratch/261f044369bd/q_r_replacement_draft.md`,

SHA-256
`95c478316907b8741ecbb61469797549ae59ab86b692cec53825460513e2e668`,

planned as `CRIM4_Q_R_SHORT_REPLACEMENTS.md`. That note supplies
G(3,0,d,2,1)=2 for odd d>=3 and G(3,0,c,3)=2 for even c>=2.
The present proof uses those H/K statements only through (R.E) and (R.X4).
It does not reprove, independently grade, or silently broaden either external
author draft. Independent review of the full chain remains a separate step.

### 1.2 Fixed inputs, with exact domains

Source abbreviations refer to the manifest in Section 7.

| Fixed input | Exact domain and source |
|---|---|
| Positive decrement with leading-zero trimming; adjacent merge; final deletion | Moves, Section 2 |
| OAE prefix preserves a P canonical suffix beginning EE | Old Lemma 3.1 |
| EE-initial, NN-final word is P iff its length is even | Old Lemma 1 |
| Paired-prefix contractions, including interface legality and survival of the reply letter | Four I.1 |
| G(P meld E_c(0))=2 for P=bare or S | Even c>=4; Old 6.2 and S2 4.2 |
| G(C meld E_c(0))=2 | Even c>=4; DC Section 4 |
| G(P meld W_c)=1 for P=bare,S,D,C | Even c>=4; DC Section 3 and its cited bare/S inputs |
| G(1^4,c)=2 | Every positive even c; Four II |
| G(A meld F_(c,1)(q))=2 | Even c>=4, q>=0; Closure 7.1 |
| G(X_d(4,2))=2 | Odd d>=5; Base Section 4 |
| G(X_3(4,2))=2 | Endpoint, Section 2 |
| Fifteen established exclusions and exact three-exclusion criterion for X_d(4,4) | Odd d>=5; Current V4, Section 3, including the corrected M6,7 row |

Here F_(c,1)(q)=(c,1^q,0,1). The endpoint input is used only to include c=4
in (1.1). Every application of (1.1) to (1.2) has c=d+1>=6, so that application
uses only the older odd-d>=5 v=2 base. No d=3 v=4 theorem is being assumed.

## 2. The restricted R/A NN-terminal SG-1 support

We first prove precisely

\[
G(R\diamond W_c)=G(A\diamond W_c)=1
\qquad(c\ge4\text{ even}).
\tag{2.1}
\]

This is a restricted statement about W_c=(c,2,0), not a general positive-value
preservation theorem for OAE prefixes. Its suffix ends in exactly NN, so an
NNN-only assertion would not justify the result.

### 2.1 Complete suffix-child classification

The distinct suffix children of W_c are exactly

\[
(c-1,2,0),\quad(c,1,0),\quad(c+2,0),\quad(c,2).
\]

The fourth child comes both from merging the final 2 and 0 and from deleting
the final 0. The fixed zero has no legal decrement. The first three canonical
words begin with EE, end with NN, and have even boundary length c+4, hence are
P by Old Lemma 1. The first retains c-1>=3 initial E's even at c=4.

For (c,2), the fixed DFA sends E^c N to state 5 for every even c, and EEN sends
state 5 to accepting state 2. Thus it too is P and begins EE. Consequently all
four suffix-child types remain P after R or A by Old Lemma 3.1. A zero option
exists, for example deletion of the final zero.

### 2.2 Complete finite-prefix argument

The exact paired-prefix contractions from Four I.1 give:

| Prefix being proved | Paired E-deletion targets | Paired N-deletion targets |
|---|---|---|
| R | S meld W_c; D meld W_c | Bare W_(c+4) |
| A | S meld W_c; C meld W_c | S meld W_(c+2); R meld W_c |

Prove the R assertion first. Every target in its row has value 1 by the fixed
bare/S/D W inputs. Then prove the A assertion: its S/C targets are fixed inputs,
and its R target is the assertion just proved. The shifts c+2 and c+4 remain
even and at least 4. Each first prefix-letter deletion has its surviving paired
letter as a legal second move, including when the first deletion is the
prefix/suffix interface merge. The cited structural theorem supplies this
legality; it is not inferred solely from the equality of raw words.

Hence every prefix child has an SG-1 reply and cannot have SG 1. Every suffix
child is P by Section 2.1. A zero option exists and no child has value 1, so the
complete mex is 1. This proves (2.1) without any use of (R.E), (R.X4), or the
desired A-prefixed E/X conclusions.

## 3. Complete fourteen-operation mex for A meld E_c(0)

Fix an even c>=4 and put

\[
B_c=A\diamond E_c(0)=(1,1,1,1,c,2,1).
\]

There are seven positive-increment decrements, six adjacent merges, and one
final deletion. In the following table the eight prefix operations include the
fourth-left-1/c interface; the remaining six are suffix operations. Every reply
is one legal move from the displayed child.

| Operation | Child of B_c | Established value or value-two reply |
|---|---|---|
| Decrement first left 1 and trim | (1,1,1,c,2,1) | Decrement first 1 and trim to S meld E_c(0)=2 by S2 |
| Decrement second left 1 | (1,0,1,1,c,2,1) | Decrement first 1 and trim both leading zeros to S meld E_c(0)=2 |
| Decrement third left 1 | (1,1,0,1,c,2,1) | Decrement the isolated fourth left 1 to C meld E_c(0)=2 by DC |
| Decrement fourth left 1 | (1,1,1,0,c,2,1) | Decrement third left 1 to C meld E_c(0)=2 |
| Merge first two left 1s | (2,1,1,c,2,1) | Merge first 2 with next 1 to R meld E_c(0)=2 by the NEW input (R.E) |
| Merge second and third left 1s | (1,2,1,c,2,1) | Merge first 1 with 2 to R meld E_c(0)=2 by (R.E) |
| Merge third and fourth left 1s | (1,1,2,c,2,1) | Merge 2 with c to S meld E_(c+2)(0)=2 |
| Merge fourth left 1 with c | (1,1,1,c+1,2,1) | Merge last left 1 with c+1 to S meld E_(c+2)(0)=2 |
| Decrement c | (1^4,c-1,2,1) | Decrement 2 to 1, reaching X_(c-1)(4,2)=2 by Base/Endpoint |
| Decrement distinguished 2 | (1^4,c,1,1) | Decrement its penultimate 1 to A meld F_(c,1)(0)=2 by Closure |
| Decrement final 1 | (1^4,c,2,0) | SG 1 by (2.1) |
| Merge c and 2 | (1^4,c+2,1) | Delete final 1 to the Four II even-row value G(1^4,c+2)=2 |
| Merge 2 and final 1 | (1^4,c,3) | Delete final 3 to the Four II even-row value G(1^4,c)=2 |
| Delete final 1 | (1^4,c,2) | SG 0: (c,2) is P and EE-initial, preserved by OAE A |

All parameter applications are in their exact domains:

- The S/C/R E calls use even c>=4. The shifted S target uses even c+2>=6.
- For the central-decrement row c-1 is odd and at least 3. At c=4 use the
  fixed Endpoint theorem X_3(4,2)=2; at c>=6 use the fixed Base theorem with
  odd c-1>=5.
- Closure is used at even c>=4 and q=0. Both even-row targets have positive
  even parameters. The NN witness (2.1) has the same even c>=4 domain.

The central-decrement reply is specifically the decrement of 2. Deleting the
final 1 instead would reach (1^4,c-1,2), which is an option of the SG-2 v=2 base
and therefore cannot supply an SG-2 reply. No such invalid shortcut is used.

The table contains actual zero and one options and excludes value 2 from every
child. Therefore

\[
G(B_c)=2\qquad(c\ge4\text{ even}),
\]

proving (1.1). This proof invokes only the p=0 R/S/C E inputs; it requires no
A-prefixed p=1 E value, no A-prefixed M or J family, and no new induction in p.

## 4. Closing the remaining right-merge child

Let d>=5 be odd. The target M7,8 child from the fixed V4 ledger is

\[
H^{\mathrm{right}}_d=(1^4,d,1,2,1).
\]

The central d is adjacent to the following 1, so one adjacent merge gives

\[
H^{\mathrm{right}}_d\longrightarrow(1^4,d+1,2,1)=B_{d+1}.
\]

Since d+1 is even and at least 6, (1.1) makes this reply SG 2. Thus

\[
G(H^{\mathrm{right}}_d)\ne2\qquad(d\ge5\text{ odd}),
\]

which proves (1.2). At the selected d=5 the exact reply is

\[
(1,1,1,1,5,1,2,1)\longrightarrow(1,1,1,1,6,2,1),
\]

and the target is SG 2 by (1.1). The earlier candidate that decremented d to
A meld E_(d-1)(1) is unnecessary; its exact value is not assigned here.

## 5. Assembly of the v=4 theorem and the new corollary

The accepted fixed eighteen-child ledger in Current V4, Section 3, supplies
fifteen exclusions and the actual zero/one witnesses for every odd d>=5. It
also proves that G(X_d(4,4))=2 is equivalent to the three remaining exclusions.
This section uses that fixed classification without re-enumerating or testing
the old eighteen-child list.

The three remaining rows now have these value-two replies:

| Remaining child in the fixed ledger | One legal reply | Exact theorem used |
|---|---|---|
| M1,2: (2,1,1,d,1^4) | Merge first 2 and next 1 to (3,1,d,1^4) | NEW (R.X4), odd d>=5 |
| M2,3: (1,2,1,d,1^4) | Merge first 1 and 2 to (3,1,d,1^4) | NEW (R.X4), odd d>=5 |
| M7,8: (1^4,d,1,2,1) | Merge d and its following 1 to (1^4,d+1,2,1) | (1.1), even d+1>=6 |

Thus all three remaining children avoid SG 2. Together with the fifteen
already-established exclusions, every option of X_d(4,4) avoids 2. The fixed
zero witness is the final deletion X_d(4,3); the fixed one witness is the final
decrement (1^4,d,1,1,1,0). Their values are part of the accepted reduction and
need no new proof here. The full mex consequently gives

\[
\boxed{G(X_d(4,4))=2\quad\text{for every odd }d\ge5.}
\]

In particular G(X_5(4,4))=2. This is the conclusion of the author proof chain,
not a statement that the independent review has already been completed.

For even c>=4, the legal left-interface merge in X_c(5,4) combines the fifth
left 1 with c:

\[
X_c(5,4)=(1^5,c,1^4)
\longrightarrow(1^4,c+1,1^4)=X_{c+1}(4,4).
\]

The new central parameter c+1 is odd and at least 5, so the target has value 2
by (1.3). Therefore G(X_c(5,4))!=2, proving (1.4). No exact value of that
even-central parent is inferred.

## 6. Dependency order and scope

The proof chain is acyclic:

1. Fixed repository inputs, including the completed v=2 base, DC E/W values,
   prefix contractions, Closure F values, and the corrected V4 reduction.
2. Separately authored H/K replacements, followed by the external R E(0),
   short R J and R X-at-v=4 proof; this draft imports only (R.E) and (R.X4).
3. The restricted R/A NN value-one proof in Section 2, which itself needs
   only fixed W inputs and prefix contractions.
4. The complete A E(0) mex in Section 3, using (R.E) but neither (R.X4) nor
   the desired A X-at-v=4 theorem.
5. The right-merge exclusion, then the three-row assembly with (R.X4), then
   the one-move X_c(5,4) corollary.

The fixed v=2 theorem is used only for its stated reply value. The desired
v=4 theorem never occurs as an input to its own proof. The new R theorem is
for exactly four right ones, and is not replaced by an assumed full R strip.

The conclusions are precisely (1.1)--(1.4). They do not extend the v=4 theorem
to d=3, do not prove the n=6 or arbitrary even-n four-left-one cases, and do
not prove the general Q exclusion, exact Q=3, or the staircase conjecture.
No positive nimber is inferred from P/N status alone.

All reasoning consists of complete symbolic classifications of named families,
one-step replies, and fixed boundary-word or DFA identities. No SG evaluator,
recursive SG computation, game-tree expansion, finite-parameter sweep, old
test rerun, or CI execution is used. The already accepted eighteen-child list
is not regenerated. The authorship/review separation remains explicit.

## 7. Frozen source manifest

Fixed sources below are relative to
`/workspace/scratch/261f044369bd/open-math-research`
at HEAD `064d7b7d2f1e389a07e329b8e4357ba1e5895bed`.

| Abbreviation | Fixed source | SHA-256 |
|---|---|---|
| Moves | research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| Old | research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md | 9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415 |
| S2 | research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md | 8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1 |
| Four | research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md | 2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e |
| Closure | research/CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md | ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9 |
| Base | research/CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md | 4d5c87a883f4c8adb4708cb36489ce093af4ed2e83cbce2b89857a63be6db3d1 |
| Endpoint | research/CRIM4_Q_FOUR_LEFT_BASE_D3.md | d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd |
| DC | research/CRIM4_Q_DC_PREFIX_X_STRIPS.md | e9971dfa4d6a519c3337f92ab5ca858f82d3c5a66ef0d40566271a808ce27ccf |
| Current V4 | research/CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md | b3f15d725cbbe35bd3c2f9a1e04a28e5606a59d4f441735b301dfc106646000c |

The separately frozen NEW author sources are:

| Input | Frozen scratch source | SHA-256 |
|---|---|---|
| R.E and R.X4 | /workspace/scratch/261f044369bd/r_strip_drafter_064d7b7/R_TARGET_PROOF_DRAFT.md | 1556ace9bedab473081f2ef410f73a6212d313eeb8baae8567f1a65eb34dbb67 |
| Transitive H/K input to the R proof | /workspace/scratch/261f044369bd/q_r_replacement_draft.md | 95c478316907b8741ecbb61469797549ae59ab86b692cec53825460513e2e668 |

No statement of review acceptance is attached to these hashes. They identify
the exact author artifacts that the downstream derivation uses.
