# Independent review of the X5(6,0) boundary ledger

## Verdict

**APPROVE the frozen boundary ledger as a source-dependent partial reduction.**
There is no P0 or P1 finding. The seven recorded no-two exclusions, three
lower bounds, nine remaining possible one-witness candidates, and failed
middle terminal-deletion route are correct consequences of the exact frozen
theorem inputs. **This approval does not prove G(X5(6,0))=2 or establish an
SG-1 option.** No missing proof is supplied by this review.

The role is Reviewer, separate from the author of the note. This is a
same-model, role-separated review, not a claim that a different-model,
formalization, human peer-review, or global release gate has been passed.
The existing proofs are used on their stated domains; they are not proved
again here.

### Severity record

| Severity | Finding | Disposition |
|---|---|---|
| P0 | None. No false mathematical or completion claim was found in the frozen note. | No redraft required. |
| P1 | None. No uncovered child, invalid cited domain, or hidden SG assumption was found. | No repair requested. |
| P2 | The Q **whole blob** changed between the author's checkpoint and the assigned HEAD. Its cited mathematical content is unchanged, with one added historical-status sentence in Section 17. | Preserve the exact provenance distinction below; do not call all source blobs byte-identical. |
| P2 | The SG-1 witness and seven no-two obligations remain unproved by this ledger. | This is an expressly acknowledged limitation, not a defect in a completion claim. The parent must remain unresolved. |

## 1. Frozen inputs and actual execution

- Repository: `/workspace/scratch/261f044369bd/open-math-research`.
- Assigned fixed HEAD: `223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899`.
- Author's fixed source checkpoint: `51e8d15167099ac50de40762d6ab717c0592960a`.
- Reviewed original file:
  `/workspace/scratch/261f044369bd/v6_a_merge_author/X5_6_0_boundary_author_only.md`.
- Claimed and independently recomputed SHA-256, verified **before content was
  read**:
  `a538876ffad4c198883c27aee0e43377f08de8aed859817d99ec65e9f2c89f9c`.
- Exact-byte review copy: `frozen_boundary_note.md`.
- Independently written executable: `check_boundary.py`.
- Actual execution result: exit code **0**, **125 explicit structural/domain
  assertions** passed. Raw stdout and exit code are in `execution.txt`;
  observed inputs, edges, DFA states, and assertions are in `observations.json`.

The assertion count is an execution inventory, not a measure of proof
strength. A passing checker does not establish the imported positive-Grundy
theorems or a missing parent mex condition. The mathematical justification
for every newly assembled deduction is stated below.

The checker generates the selected parent's one-step set in two independent
encodings: increment operations and literal deletion of one boundary-word
letter with canonical trimming. Every later checked response is an explicitly
specified single edge. Conjugation is checked both by reversing/swapping the
boundary word and by transposing the row-length diagram. The adopted DFA
is used only for P/N information.

No SG recursion, SG evaluator, game-tree search, parameter grid, old
certificate/test execution, or CI rerun occurred. No author checker or
sibling output was used. The old `crim4_family_automaton_check.py` was not
imported or executed: its fixed `TRANSITIONS` literal was read solely as
the already-adopted transition data, whose E/N column order is documented
beside that literal. The acceptance set was taken from Old's theorem note.
The repository was clean before and after execution. No repository file or
external account was modified.

## 2. Provenance and exact imported domains

All source content below was read from fixed Git objects, not a moving
working-tree version. `source_manifest.json` gives complete old/new Git blob
IDs, SHA-256 digests, and individual Q section digests.

| Source | Relationship between the two fixed checkpoints |
|---|---|
| Q, `CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md` | Whole blob changed; details immediately below. |
| Old, `CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md` | Whole blob byte-identical. |
| Four, `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | Whole blob byte-identical. |
| Interface, `CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md` | Whole blob byte-identical. |
| Closure, `CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md` | Whole blob byte-identical. |
| `CRIM4_COMPOSITION_GAME.md` | Whole blob byte-identical. |
| DFA transition-data source | Whole blob byte-identical. |

The Q blob was `5970c2ba570dc77de88a521e7f5e8ff1a0cb2363` and is now
`23866296e00c6114160941522359f3a3baf301ef`. Its Sections 2, 4, 7.2, and 7.3
are byte-identical. Section 17 differs only by this added status sentence:

> **Historical checkpoint:** this section records the completed v=4 stage; the current full-strip result and next boundary are in Section 18.

Removing that exact added sentence and its accompanying blank line makes
the section byte-identical. The top status prose and new Section 18 describe
the later u=4 positive-even-right strip. No numerical premise of the boundary
ledger was changed.

The actual imports used by this review are:

| Input | Exact domain/conclusion used | Application here |
|---|---|---|
| Increment encoding, Section 2 | Decrement a positive increment, trim leading zero increments; merge adjacent increments; delete the last increment. | All parent operations and specified replies. |
| Q Section 4 | Odd d>=3 and odd a+b imply G(X_d(a,b))=0. | d=5, a=5, b=0. |
| Q Section 7.2 | For nonnegative even u,v with u+v>=6, the endpoint children listed P are exactly the zero children. | u=6, v=0; D1 and final deletion. |
| Four Part II | G(1,1,1,1,c)=1 for every positive odd c and =2 for every positive even c. | c=5,7 give 1; c=2,6 give 2. |
| Interface statement/Section 6 | G(1,1,1,c,1)=1 for positive odd c and =2 for positive even c. | c=2 gives G(1,1,1,2,1)=2. |
| Closure Section 3.1 | The fixed S base (1,1,2,0,1) has value 2. | A reply from the middle terminal target. |
| Closure Section 4A.3 | The displayed legal response (1,1,2,1,1) -> (1,1,2,0,1). | Excludes 2 from the middle terminal target. |
| Old Corollary 3.1 | G(1^u,5,1^(v-1),0)=1 only for even u>=0 and even v>=2. | **Not applicable** at v=0. |
| New general strip, statement/Section 7 | G(X_d(4,n))=2 for odd d>=5 and positive even n, after combining its new n>=6 range with fixed n=2,4. | **Not applicable** to X5(6,0). Only its domain/status was inspected here. |

The positive inputs are symbolic theorem statements in the fixed notes,
not values taken from an old finite certificate. In particular Closure's
Section 3.1 includes c=2 explicitly; it is not an illegal use of an earlier
c>=4 theorem.

## 3. Exhaustive fourteen-child taxonomy

Put P=(1,1,1,1,1,1,5). Its canonical word has 11 E letters and 7 N
letters, so there are 18 literal row/column deletions. The five E deletions
within the last 5-increment all give D7. The remaining operations give
different children. Thus there are exactly **14 distinct children**, not
18 distinct positions. This independently matches the seven positive
increment decrements, six adjacent merges, and one final deletion.

The following table gives every child and the independently observed DFA
state. The adopted accepting states are {0,1,2,4,10,14,16}.

| Label | Exact child | DFA state | Certified information from this ledger |
|---|---|---:|---|
| D1 | (1,1,1,1,1,5) | 14 | SG 0. |
| D2 | (1,0,1,1,1,1,5) | 5 | SG at least 3. |
| D3 | (1,1,0,1,1,1,5) | 12 | SG nonzero and not 2. |
| D4 | (1,1,1,0,1,1,5) | 5 | SG nonzero; no-two obligation open. |
| D5 | (1,1,1,1,0,1,5) | 12 | SG nonzero; no-two obligation open. |
| D6 | (1,1,1,1,1,0,5) | 5 | SG nonzero; no-two obligation open. |
| D7 | (1,1,1,1,1,1,4) | 5 | SG nonzero; neither value 1 nor exclusion of 2 established. |
| M12 | (2,1,1,1,1,5) | 5 | SG nonzero; no-two obligation open. |
| M23 | (1,2,1,1,1,5) | 12 | SG nonzero; no-two obligation open. |
| M34 | (1,1,2,1,1,5) | 5 | SG nonzero; no-two obligation open. |
| M45 | (1,1,1,2,1,5) | 12 | SG nonzero and not 2. |
| M56 | (1,1,1,1,2,5) | 5 | SG at least 3. |
| M67 | (1,1,1,1,1,6) | 12 | SG at least 3. |
| Final deletion | (1,1,1,1,1,1) | 10 | SG 0. |

The zero set is exactly {D1, final deletion}. Independently of the finite
DFA observation, Q Section 7.2 proves that classification at this input:
D1 is an odd-spike odd-total P position; final deletion is the even
staircase S6; each other move leaves a canonical odd-length boundary word
and is N. The checker does not infer any positive SG value from rejecting
states 5, 8, or 12.

## 4. All seven no-two exclusions and the three stronger bounds

For any impartial normal-play position, a legal option of value k excludes
k from the parent value, because the parent's SG value is the mex of its
complete option-value set. This inference does not give an exact value.
Having options of values 0,1,2 gives a lower bound of 3 without needing the
remaining option values.

The two zero children already avoid 2. D3 and M45 have the following
single-move SG-2 replies:

| Child | Legal reply | Why the reply has value 2 |
|---|---|---|
| D3 | Delete final 5, giving (1,1,0,1,1,1). | Its conjugate is (1,1,1,2,1), the Interface c=2 theorem. |
| M45 | Delete final 5, giving (1,1,1,2,1). | Directly the Interface c=2 theorem. |

The claimed stronger bounds are valid. Every row below has three specified
legal moves to the required fixed exact values:

| Child | Value-0 target | Value-1 target | Value-2 target |
|---|---|---|---|
| D2 | Merge its first 1 and following 0 -> (1^5,5), Q Section 4. | Decrement its first 1 and trim **both** leading zeros -> (1^4,5), Four II. | Delete final 5 -> (1,0,1^4), conjugate to (1^4,2), Four II. |
| M56 | Decrement its 2 -> (1^5,5), Q Section 4. | Merge the final 2 and 5 -> (1^4,7), Four II. | Delete final 5 -> (1^4,2), Four II. |
| M67 | Decrement final 6 -> (1^5,5), Q Section 4. | Merge last left 1 with 6 -> (1^4,7), Four II. | Decrement first 1 and trim -> (1^4,6), Four II. |

Consequently D2, M56, and M67 have value at least 3; each avoids both 1
and 2. All domain inequalities are satisfied, including the positive-even
row inputs c=2 and c=6.

The independently checked conjugation identities used here are

\[
(1,0,1^4)'=(1^4,2),\qquad
(1,1,0,1^3)'=(1^3,2,1).
\]

Combining these deductions gives exactly the seven exclusions assembled
in the author's note:

\[
\{D1,D2,D3,M45,M56,M67,\mathrm{Delete}\}.
\]

The ledger's nine possible SG-1 candidates are also exact **relative to
these established exclusions**:

\[
\{D3,D4,D5,D6,D7,M12,M23,M34,M45\}.
\]

This means that any SG-1 option must be in that set. It does not assert
that each listed value can occur, or that at least one actually equals 1.
D3 and M45 remain in this set: their SG-2 reply excludes 2, not 1.

## 5. The middle final-deletion route really fails

The exact targets are

\[
D4\longrightarrow U=(1,1,1,0,1,1),\qquad
M34\longrightarrow V=(1,1,2,1,1).
\]

Both independent conjugation encodings give U'=V. The fixed Closure
Section 3.1 theorem gives

\[
G(1,1,2,0,1)=2.
\]

Decrementing V's fourth increment, its penultimate 1, is a legal single
move to that position. Therefore G(V)!=2. Conjugation invariance then
gives G(U)!=2. No exact value of U or V is needed or assigned.

These particular final-deletion moves thus cannot serve as SG-2 replies
for D4 or M34. This is not a proof that D4 or M34 avoids 2: an option whose
value differs from 2 does not supply that exclusion. The author's note
retains those two obligations, correctly.

## 6. Exact remaining mex scope

Because value 0 is already available and the five children excluded from
the possible-one set cannot have value 1, the boundary reduction has the
following precise form. Define

\[
\mathcal C_1=\{D3,D4,D5,D6,D7,M12,M23,M34,M45\},
\]

\[
\mathcal U_2=\{D4,D5,D6,D7,M12,M23,M34\}.
\]

Then the imported facts and verified ledger justify

\[
G(P)=2\iff
\bigl(\exists Y\in\mathcal C_1:G(Y)=1\bigr)
\land
\bigl(\forall Y\in\mathcal U_2:G(Y)\ne2\bigr).
\]

Neither conjunct is supplied by the frozen boundary note. In particular,
proving the natural central candidate G(D7)=G(X4(6,0))=1 would supply the
one witness and remove D7 from the no-two obligations, while leaving
**six** exclusions: D4,D5,D6,M12,M23,M34. That central equality is sufficient
for the chosen witness, not necessary for the parent's value to be 2.

The central route's separate necessary no-one condition includes the
legal decrement X4(6,0)->X3(6,0). The latter ends in DFA state 8, exactly
as Q Section 7.3 states. This proves only nonzeroness. It does not prove
that X3(6,0) avoids 1, and this review starts no X3/T classification.

Neither Old Corollary 3.1 nor the new u=4 strip covers v=0 at u=6. There
is no justified axis interchange: the actual conjugate of the selected
parent is

\[
(1^6,5)'=(1,0,0,0,0,1,1,1,1,1,1),
\]

which is not X5(0,6). General even-even X5, general Q exclusion, exact
Q=3, and the staircase conclusion therefore remain outside this review's
conclusions.

## 7. Artifact freeze and handoff

`SHA256SUMS.txt` freezes this report, the exact author input copy, the
independent checker, actual execution output, source manifest, and full
observations. It is intentionally not a proof certificate for the missing
parent value.

The reviewed author note can be used as a checked partial boundary ledger
with the scope above. Additional new proof targets require a new frozen
handoff and independent review. The Reviewer has not drafted any missing
proof repair and has made no publication, merge, or external-state change.
