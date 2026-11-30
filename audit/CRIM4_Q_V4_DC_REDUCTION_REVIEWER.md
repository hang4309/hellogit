# Independent review — D/C strips and the eighteen-child v=4 reduction

## Verdict

**APPROVE both submitted mathematical drafts. P0: 0; P1: 0; P2: 0.**

The D/C argument proves

\[
G(P\diamond(d,1^n))=2
\quad(P\in\{(2,0),(1,1,0,0)\},\ d\ge5\text{ odd},\ n\ge4\text{ even}).
\]

The reduction then has exactly **14 established exclusions and 4
remaining exclusions** among the 18 distinct children of X_d(4,4),
uniformly for odd d>=5. The parent value remains open. In particular,
neither R=(3,1) nor A=S4 has acquired an X/E/J positive-value theorem
from the D/C result.

This reviewer did not draft or edit either mathematical manuscript.
The approval is relative to the fixed old mathematical inputs and the
separately reviewed two-gap theorem, with their actual stated domains.

## 1. Frozen handoffs and independently executed work

The following SHA-256 values were recomputed before reading each handoff:

| Artifact | SHA-256 |
|---|---|
| `q_v4_dc_strip_draft.md` | `182a26140078df35ba7648e0c8328ac866fd55532a2ba1ae1cfa61c715c54753` |
| `q_v4_reduction_draft.md` | `474d8003a19084a4c085280eeb2a7c15a882de5525234118b949fdca4be00ace` |
| Approved independent `q_v4_suffix_final.md` | `123ec6148083ada4af4b1b15d160027b31175b3b7eeca7fcdd7c4456d9e55a96` |

All are under `/workspace/scratch/261f044369bd`. The old repository
input is exactly `ab45922aec042178ac06f29c9feb0e1c6838ca04` in
`/workspace/scratch/261f044369bd/open-math-research`.

Two new independent checkers were written and actually executed:

1. `scratchreview/v4_dc_strip_checker.py`: symbolic block operations
   throughout the new B/M/W/E/J/T/X chain, finite prefix partner
   survival, fixed DFA seed/loop identities, and dependency ordering.
2. `scratchreview/v4_reduction_checker.py`: all 18 immediate affine
   children, all claimed or proposed single replies, all eight prefix
   replies at arbitrary even n>=4, and all 153 pairs of potential
   child collisions.

No SG function, mex evaluator, recursive game search, numeric parameter
sweep, or old test was run. Old source statements were read as fixed
inputs; their old mathematical proofs were not rederived. The copied
DFA transition constants were read from the fixed source, but that
source's bounded-loop main was never executed.

## 2. Actual short-input domains, including the c=4 boundary

The three short inputs crucial to the new M and E bases really are
available for both stated prefixes:

| Input | Actual source | Required endpoint |
|---|---|---|
| D meld even row has value 2 | Four Part I Section 2, positive even c | c=4 is included |
| C meld even row has value 2 | Four Part I Section 6, positive even c | c=4 is included |
| D meld(d,0) has value 2 | Four Part I Section 2, odd d>=3 | d=c-1=3 is included |
| C meld(d,0) has value 2 | Four Part I Section 6, odd d>=3 | d=c-1=3 is included |
| D meld(d,2) has value 2 | Terminal-two Support Section 4, equation (10), odd d>=3 | d=c-1=3 is included |
| C meld(d,2) has value 2 | First-left-merge Section 5, item 1, odd d>=3 | d=c-1=3 is included |

These are actual D/C values, not analogies with the R or S4 prefixes.
The reviewer read Support Section 4 and First Section 5 item 1 rather
than relying on the draft's summary of the terminal-two values.

The old D/C F inputs have exactly the needed ranges: even c>=4 with
one zero, or odd d>=5 with two zeros, and arbitrary nonnegative run
length. Bare and S versions of B/M/E/J and T(1),T(2), and of the X
strip are also explicitly available in Old Sections 6–8 and S2
Sections 4–7. Their lower thresholds are respected by every use.

In particular, `d-1>=4` is valid for E and the even-central F replies;
`d+1>=6` is even for the J-to-F replies. The c=4 E base uses the
separate old odd-terminal-two input at 3, not a nonexistent even-F
extension below its stated threshold.

## 3. Prefix legality and the complete D-before-C order

The checker labels all E/N letters in D=EENN and C=ENENNN. For
each of the **10 possible first prefix-letter deletions**, it performs
leading-N normalization, verifies survival of the paired letter, and
executes that second deletion. The suffix is an opaque nonempty
canonical `E...N`; this is a word identity for the whole suffix class.

The actual targets are exactly:

- D: empty prefix, with either no spill or an initial E spill of 2.
- C: empty, S, or D, with no central spill.

The suffix's terminal N prevents loss of a paired E by trailing-E
trimming. A paired N has a retained E on its left. The last prefix N,
which represents the prefix/suffix interface merge, is explicitly
among the checked first deletions.

For every family, these replies are available after the complete D
family is established and before C calls it. The proof's intended
order is valid: perform the whole D sequence B/M/W/E/J/T/X, then
perform the whole C sequence. The checker verifies a concrete
topological order for the nonrecursive dependencies. The remaining
self-dependencies have strictly smaller q, p, p+s, or n, as appropriate.
No full C family is used in completing D, and the independent Z input
does not use this new chain.

## 4. B, M, and the even-spike exclusions

The even-spike exclusion is available before E: b=1 drops to the
even-row input, while b>=2 decrements the penultimate 1 to the old
same-prefix F family. Both maps were checked with symbolic b.

For B, the final-2 decrement is exactly the old F target. Every other
bare suffix child is covered by Old Lemma 6.1's complete P
classification and is EE-initial; the least possible initial increment
is c-1>=3. Only this zero-status information is lifted through OAE.
The finite prefix contractions supply the positive-value exclusions.

For M at q=0, the checker independently generates the whole immediate
move list from `(c,0,3)`, symbolic in even c>=4. Apart from the zero
and B witnesses, the children `(c-1,0,3)` and `(c,3)` drop to the
actual D/C odd-rectangle and even-row value-2 inputs. This includes c=4.

For q>0, arbitrary selected run positions are represented by
`a+1+b` or `a+2+b`. The checker executes decrement/merge repairs,
including the last run 1 beside the old zero and both zero-removal
edges. Every recursive M reply has run length exactly q-1. The
subsequent `(c,1^p,3)!=2` consequence has the correct even-row p=0
boundary and the correct M reply for p>0.

## 5. The NN suffix and the E base

The W suffix `(c,1^p,2,0)` ends in **NN**, so it cannot use the
protected NNN SG-1 theorem. The draft does not make that substitution.
Its boundary length is `c+2p+5`, odd. All nonterminal-N deletions
retain EE/NN and have even length. The two exceptional final-N
deletions both give exactly `(c,1^p,2)`.

For this exceptional P assertion, the new checker verifies a fixed
DFA seed and loops:

`E^4: 0 -> 2`, `EE: 2 -> 2`, `N: 2 -> 5`,
`EN: 5 -> 5`, `EEN: 5 -> 2`.

Thus `E^(4+2h) N (EN)^p EEN` ends in accepting state 2 for arbitrary
nonnegative h,p. This is a finite transformation identity, not sampled
automaton output. Every child starts EE, and the same proof holds
after the possible initial spill of 2. Prefix pairing then supplies
the D/C value-1 assertion for this restricted W class.

The E p=0 immediate move list is complete. Its central-decrement
child drops to the old D/C `(c-1,2)` value 2, including c=4. The
other two nonterminal exclusions are already-covered even X positions
and the M consequence. Deletion/decrement of the final 1 supply the
P and W witnesses.

For p>0, the arbitrary-run repairs and the additional run-1/2 merge
all lower p by one. Decrementing the distinguished 2 and merging it
with the final 1 go to the two previously established exclusions.
The proof therefore has a valid complete E induction.

## 6. J and the terminal-two bases

The checker independently executes the J repair classes at arbitrary
positions in both runs, at both sides of the distinguished 2, and at
both edges of the old zero. It separately checks an absent first run,
an absent second run, a run's last 1, and the case in which the newly
decremented distinguished 2 supplies the last pre-zero 1.

All recursive J replies reduce p+s by one. The other replies are
within the established F or E domains. The complete immediate move
list of `(d,2,0,1)` is also generated symbolically in d: at p=s=0,
every applicable non-witness row has an F or E reply. No nonexistent
smaller J base is invoked. The zero and one witness lengths and
protected-end hypotheses are correct.

For T(1) and T(2), the checker generates the complete six- and
eight-operation affine suffix lists. The imported P children remain
EE-initial. The only X(d,2) information used is the independent lower
bound from its zero and one options. Its old `(d,2)` value-2 option
in fact rules out assigning X(d,2) value 2 for these prefixes; the
draft explicitly recognizes this and does not substitute equality.
The exceptional `(d,1,3)` child of T(2) has the stated T(1) reply.
Thus these SG-1 bases do not depend on the desired X strip.

## 7. The full unbounded X induction

The suffix grammar gives central decrement/merge, arbitrary tail
decrements, arbitrary adjacent tail merges, and final deletion.
The tail cases split exactly by the number r of following 1s:

- A decrement with r=1 uses the old even-central F reply; r>=2
  uses the independent Z input; r=0 is the old terminal-zero SG-1
  witness.
- A merge with r=1 uses E; r>=2 uses J; r=0 is terminal two.
- The terminal-two child at n=4 is the independent T(2) value 1.
  At n>=6, dropping its final 2 reaches the earlier even-n>=4 strip.

The new block checker verifies these identities with arbitrary p,r,
and uses `n=2k+4` or `n=2k+6` for the even-n boundary and recurrence.
Every target count is nonnegative. The old Y_d(n-1) one witness has
positive odd n-1; the zero endpoint has odd outer one-count. All
prefix moves, including the left interface, are supplied by earlier
prefix strips. The n-induction therefore has complete mex conditions.

The two new left-zero exclusions have exactly the C-strip targets
stated in the draft. The n>=4 threshold is material: the fixed First
Section 5 item 1 excludes value 2 at the different n=2 C contraction.

## 8. Eighteen-child reduction and progress accounting

The separate reduction checker begins with the symbolic tuple
`(1,1,1,1,d,1,1,1,1)`, where `d=2h+5` and h is arbitrary
nonnegative integer. It applies all 9 positive decrements, 8 adjacent
merges, and final deletion. All 18 actual tuples match the table.

Every pair of these 18 tuples is compared by exact affine equality.
Different lengths or a nonzero constant coordinate already establish
many separations; remaining equations are solved symbolically and
have no common nonnegative integer h. All **153 pairs** are covered.
No numerical d samples are used to infer distinctness.

All claimed one-step replies and all still-unproved candidate replies
are executed independently. The eight prefix rows are also checked
with an opaque one-run of length `2k+4`, so their validity is uniform
in even n>=4. The S2 targets use d or d+2 within odd-d>=5, and the
C targets are exactly the newly approved strip.

The classification and counts are correct:

| Source of exclusions | Rows | Count |
|---|---|---:|
| Fixed old results plus legal direct replies | D1,D2,D5,D7,D8,D9,M3,4,M4,5,M5,6,M8,9, final deletion | 11 |
| New Z theorem | D6 | 1 |
| New C strip | D3,D4 | 2 |
| Still unresolved | M1,2; M2,3; M6,7; M7,8 | 4 |

D7's target is the old `A meld F_(d,2)(1)`, so it is correctly
counted among the old eleven. D5 and D8 use even d-1>=4; M5,6
uses even d+1>=6; the terminal merge uses the fixed old d>=5 v=2
base. The independent d=3 extension is not required in this reduction.

The four candidate reply targets are exactly R meld X_d(0,4),
R meld X_d(0,4), A meld J_d(0,0), and A meld E_(d-1)(1). Their
word identities are legal; their value-2 assertions remain unproved.
The draft correctly distinguishes these sufficient routes from the
necessary four child exclusions. With the old zero/one witnesses,
the stated equivalence between parent value 2 and all four exclusions
is valid.

## 9. Evidence files and hashes

Commands actually executed:

`python /workspace/scratch/261f044369bd/scratchreview/v4_dc_strip_checker.py`

`python /workspace/scratch/261f044369bd/scratchreview/v4_reduction_checker.py`

Observed outputs: **172 D/C checked observations**, including 10
ordered prefix first deletions; **44 reduction checked observations**
plus the **153 exact affine noncollision certificates**. These are
record counts, not numerical parameter samples or success percentages.

| File under `/workspace/scratch/261f044369bd/scratchreview/` | SHA-256 |
|---|---|
| `v4_dc_strip_checker.py` | `e48456198140adbae90b0c9d5d7eeb6415bf83f77fa1b5ec84635a533d336637` |
| `v4_dc_strip_evidence.json` | `a63a00e9a8b718e177d76b86a51258028432289883eea42ace1cee756d402683` |
| `v4_reduction_checker.py` | `3e5e362e7d2906dc18e2e65e783edbc4387438a357f0fb6c0edbc7539cb3d023` |
| `v4_reduction_evidence.json` | `e7b4df1787155e0fce4e55c93598ea86b2eb50eb971684f5c61df427a078272a` |

The raw reduction evidence was emitted before the C mathematical
review was finalized and consequently records that its C contract
still needed separate approval. This report now supplies that approval;
the frozen raw execution record has not been rewritten to imply an
earlier review outcome.

This is a role-separated executed mathematical audit of the new
arguments, not a formal SG proof or a re-certification of all historical
source lemmas. No R/S4 E/J/X equality, full Q theorem, CI result, or
global novelty claim is certified by it.

## Final artifact bindings

After the mathematical approval, these final artifacts were supplied:

| Final artifact under `/workspace/scratch/261f044369bd/` | Recomputed SHA-256 |
|---|---|
| `q_v4_dc_strip_final.md` | `e9971dfa4d6a519c3337f92ab5ca858f82d3c5a66ef0d40566271a808ce27ccf` |
| `q_v4_reduction_final.md` | `813a86f610cd37b8ef7ecb968beb4ba39832e982ebba06f8c17486bf4453d6fd` |

Both hashes match the handoff. The reviewer inspected the complete
exact diffs against the approved draft hashes. Each diff contains
exactly one Status-line replacement and no other change:

- D/C now says “proved by complete symbolic mex arguments on the stated
  domains.”
- The reduction now says “proved symbolic reduction on the stated
  domain; the full X_d(4,4) value remains open.”

The approval above binds to these exact final artifacts. All
mathematical text, scope, sources and parameter domains are unchanged.
The previously passed mathematical checkers were not rerun for these
status-only changes.
