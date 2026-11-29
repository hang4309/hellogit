# Q first-left-zero terminal reply: independent review and verification

The newly proved statement is G(1,0,1,1,d,1)=2 for every odd d>=3.
Deleting the last 1 from (1,0,1,1,d,1,1) therefore excludes SG 2
from that parent. The alternative (1,0,1,1,d,0,1) also has a move
to the new value-two reply and cannot itself have value 2.

The published proof is
[CRIM4_Q_FIRST_ZERO_LAST_REPLY.md](../research/CRIM4_Q_FIRST_ZERO_LAST_REPLY.md),
SHA-256 `329b955f3fbc90dc2f33ce94eb7247c523e19b9e7773f30ce3d5d3a8715ac68a`.
All old mathematical inputs are fixed at
`a38867595284c3eb0d2bc1a6f8de761e0f88ddef`.

## Independent roles and actual evidence

The drafter, mathematical Reviewer, and fresh-context Verifier were
separate agents. Both reviews approved the frozen mathematical content;
neither identified a P0, P1, or P2 finding. The final status-line change
was checked by exact byte comparison. The reports below are preserved
as received, not rewritten to make their original checkpoint scope broader.

The actual symbolic checks established eleven formal move types and ten
distinct children, six uniform P identities, three legal value-two
responses, correct conjugation of the fixed prefix, and coverage of d=3.
They use fixed E-run seeds and EE cycles, not a finite parameter scan.
Imported positive nimbers and the adopted DFA theorem remain explicit
old inputs. No SG evaluator, game-tree recursion, old finite test, CI run,
or Lean proof certification is involved.

| Preserved evidence | SHA-256 |
|---|---|
| Reviewer record below | 02d2525f88b01c81b311c9f1d7a0f4f07fef30f8ba3416ad5ecd4fe6cbb9353f |
| Fresh Verifier record below | 7ca4d35152ea50702744a4765fd8990bda66211ea53fe32aa393b779fc3b63ec |
| [Fresh symbolic checker](crim4_q_first_zero_symbolic_check.py) | 5d4e405bd09c8c68a9f257656c138d125fa7d63d95249de340982aeac8206daa |
| [Executed observations](crim4_q_first_zero_symbolic_observations.json) | f55c6a86414f99d53ca4b8a26551d26d86154ad69eb7ad9a5de930b22e5484a2 |
| [Archived Reviewer development checker](crim4_q_first_zero_reviewer_check.py) | 6d642049a1fd8707469abe1f3a93cc9f282256d9d38231dd1d9cbd49d2f0e892 |

The two record hashes apply to the exact text between the corresponding
BEGIN/END markers, including its original final newline(s). The checker
and JSON are copied byte-for-byte. The archived Reviewer development
script retains the original scratch paths and draft hash; it documents
the earlier independent run. The fresh checker is the portable entry point.
From a repository checkout, its supported invocation is:

```bash
python audit/crim4_q_first_zero_symbolic_check.py --repo . --output /tmp/crim4-q-first-zero-observations.json
```

This command is provided for reproducibility; integration did not rerun
the already executed symbolic check. The JSON preserves the original
execution paths. A run elsewhere may have different path metadata while
the proof and script hashes and mathematical observations remain fixed.
The old input hashes are checked against historical git objects, so later
status-document edits do not invalidate or silently replace those inputs.

## Relationship to the completed base

These records deliberately concern the first reply only. Their references
to two remaining children describe the fixed checkpoint plus this one
result. The two other replies and the full G(X_d(4,2))=2 theorem are
separately reviewed in
[CRIM4_Q_FOUR_LEFT_BASE_REVIEW.md](CRIM4_Q_FOUR_LEFT_BASE_REVIEW.md).
The final current scope is in
[Q Section 14](../research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#14-the-four-left-one-v2-base-is-closed-30-november-2026).

---

<!-- BEGIN REVIEWER RECORD -->
# Independent review: the first internal-left-zero terminal reply

## Verdict and frozen input

**APPROVE the submitted final note on its stated domain, odd d >= 3.**
No corrections are requested. No P0, P1, or P2 defect was found in the
claims reviewed below. This verdict uses the previously adopted complete
P/N DFA and the already-established positive-value lemmas at the pinned
input checkpoint; it does not reprove those inputs.

- Reviewer role: independent Reviewer, distinct from the drafter. The
  reviewer did not draft or edit the submitted mathematical note.
- Reviewed artifact: `q_first_zero_draft.md`.
- Claimed and independently observed SHA-256:
  `3038e0073bffbddf6ffb8d111ca57bd7ed5a9904afad52b17b098ef539b71d0c`.
- Input commit: `a38867595284c3eb0d2bc1a6f8de761e0f88ddef`.
- The draft hash was checked before the file was read. The independent
  check also verified this same hash before parsing and after checking.
- Existing mathematical inputs were read from that exact Git commit.
  The worktree was not used as an alternative source of newer theorems.

### Finalization addendum: approval locked to the final hash

The subsequent final artifact `q_first_zero_final.md` was hash-checked
before comparison. Its SHA-256 is
`329b955f3fbc90dc2f33ce94eb7247c523e19b9e7773f30ce3d5d3a8715ac68a`.
A unified diff and an exact byte-replacement assertion confirm that
the only change from the reviewed draft is its Status sentence, changed
from "symbolic proof draft for independent review" to "proved by complete
symbolic mex arguments on the stated domains." Every other byte is
identical. No mathematical claim, argument, domain, or reference changed.
**The approval is therefore locked to this final SHA-256.** The
draft-specific execution record below remains evidence for its identical
mathematical content.

The approved conclusions are

\[
G(1,0,1,1,d,1)=2,\qquad
G(1,0,1,1,d,1,1)\ne2,\qquad
G(1,0,1,1,d,0,1)\ne2
\]

for odd d >= 3. The last assertion establishes that the proposed
penultimate-1 decrement is not an SG-2 reply for this particular parent.
The successful reply is deletion of its final 1.

This review does not assign exact values to the latter two positions,
close the second internal-left-zero or last-left-merge condition, or
approve any general X5/Q conclusion.

## 1. Independently executed checks

The companion script `q_first_zero_reviewer_check.py` was written and run
by the reviewer. Its SHA-256 is
`6d642049a1fd8707469abe1f3a93cc9f282256d9d38231dd1d9cbd49d2f0e892`.
It terminated successfully and printed the observed rows and states
summarized below, rather than only an unexplained PASS label.

Its methods were:

1. Represent every coordinate as an affine expression in d. Reconstruct
   cumulative row lengths and generate column-deletion classes and every
   row deletion from those lengths. Convert back to canonical increments.
   This is independent of copying the draft's merge/decrement table.
2. Parse the actual ten-row option table in the hash-checked draft and
   compare its tuples with the independently generated set.
3. Solve potential affine equalities between different displayed tuples.
   No additional collision exists for d >= 3, even before restricting
   to odd integers.
4. Check every claimed one-move reply with the same independent generator.
5. Parse the draft's prefix-state and six-zero tables, and compare their
   entries with a separately transcribed DFA transition table. The
   transcription was compared with the pinned source by AST reading;
   the old certificate was not imported or executed.
6. Prove the required unbounded E-runs by a fixed initial run and an
   `EE` cycle. No list of d values was evaluated.
7. Check Pi's conjugate both by boundary reversal/exchange and by Ferrers
   transposition. Check the immediate move correspondence as well.

There was no SG recursion, positive-nimber evaluator, finite-parameter
sweep, old-certificate rerun, or repository modification. These checks
are finite symbolic transcription checks supporting the mathematical
review; they are not a new automaton theorem or Lean formalization.

## 2. Complete K option list and single-step replies

Write K = (1,0,1,1,d,1). Operation labels below use the original increment
positions. The independent calculation found five positive-coordinate
decrements, five adjacent merges, and one final deletion: eleven formal
move types. Only the first two adjacent merges coincide, so there are
exactly ten different children.

| Operation | Observed child | Reason it avoids SG 2 |
|---|---|---|
| D1, including leading-zero trimming | (1,1,d,1) | P |
| D3 | (1,0,0,1,d,1) | P |
| D4 | (1,0,1,0,d,1) | P |
| D5 | (1,0,1,1,d-1,1) | Merge positions 1–2 or 2–3 to E_(d-1), SG 2 |
| D6 | (1,0,1,1,d,0) | P |
| M1,2 or M2,3 | (1,1,1,d,1) | E_d, SG 1 |
| M3,4 | (1,0,2,d,1) | P |
| M4,5 | (1,0,1,d+1,1) | D1 and leading-zero trimming give (1,d+1,1), SG 2 |
| M5,6 | (1,0,1,1,d+1) | P |
| Delete final increment | (1,0,1,1,d) | Delete final d to Pi, SG 2 |

All three replies in this table are single legal moves. Their targets
match the cited positive-value formulas as complete tuples, not merely
as reused family labels. Multiple physical columns inducing the same
coordinate decrement do not create additional distinct children.

Consequently, six children have value zero, one has value one, and the
remaining three have a child of value two and therefore avoid two.
This is a complete mex argument: zero and one occur, and two does not.

## 3. Positive-value references, boundaries, and dependencies

The following domains were checked in the original input files.

| Use in the draft | Existing input at the pinned commit | Domain check |
|---|---|---|
| G(E_d) = 1 | Three-left-one interface, statement and Section 6 | Every positive odd parameter; odd d >= 3 is included |
| G(E_(d-1)) = 2 | Same theorem | Every positive even parameter, including 2; d = 3 gives exactly E_2 |
| G(1,d+1,1) = 2 | S2 Section 2.1, equation (2.1) | Positive even c; c = d+1 >= 4 |
| G(1,1,2) = 2 | S2 Section 2.2, equation (2.2) | Positive even c; c = 2 is explicitly included |

In particular, the central-decrement reply does not require extending a
c >= 4 theorem down to c = 2. The interface proof already includes the
even base parameter c = 2. No new auxiliary positive-value lemma is
hidden at d = 3.

The reference to Pi uses ordinary conjugation invariance for this
row/column-deletion game. Independently observed data were:

\[
\operatorname{word}(1,0,1,1)=\mathrm{ENNENEN},\qquad
\operatorname{rev\!swap}(\mathrm{ENNENEN})=\mathrm{ENENEEN}
=\operatorname{word}(1,1,2).
\]

The original partition is (3,2,1,1); Ferrers transposition gives
(4,2,1), whose bottom-to-top increment sequence is (1,1,2).
The claimed conjugate and the c = 2 citation are both correct.

These dependencies are older than the submitted K proof. None requires
G(K), the target exclusion for A, the target exclusion for A*, or either
of the two still-unresolved children. The older C/T/H results are not
needed by this shortest proof. No arbitrary OAE preservation of positive
SG values is assumed.

## 4. Six uniform P claims

The independently observed prefix states were exactly

| Prefix | Boundary word | State |
|---|---|---:|
| (1,1) | ENEN | 10 |
| (1,0,0,1) | ENNNEN | 10 |
| (1,0,1,0) | ENNENN | 2 |
| (1,0,1,1) | ENNENEN | 5 |
| (1,0,2) | ENNEEN | 2 |

The checked E-run seeds and cycles were

\[
10\xrightarrow{EEE}4,\quad
2\xrightarrow{E}4,\quad
5\xrightarrow{E}8,\quad
5\xrightarrow{EE}5,
\]

with `EE` fixing states 4, 8, and 5. The checked suffixes were
\(4\xrightarrow{NEN}2\), \(8\xrightarrow{NN}2\), and
\(5\xrightarrow{N}2\).

| Child | Prefix state | State after parameter run | Suffix | Final state |
|---|---:|---:|---|---:|
| (1,1,d,1) | 10 | 4 | NEN | 2 |
| (1,0,0,1,d,1) | 10 | 4 | NEN | 2 |
| (1,0,1,0,d,1) | 2 | 4 | NEN | 2 |
| (1,0,1,1,d,0) | 5 | 8 | NN | 2 |
| (1,0,2,d,1) | 2 | 4 | NEN | 2 |
| (1,0,1,1,d+1) | 5 | 5 | N | 2 |

Every final state is the accepting state 2. For d = 3+2k, the fixed
initial run reaches the displayed cycle state and every additional EE
leaves it fixed. This covers every k >= 0. The initial EEE from state 10
is the reason that the stated lower bound d >= 3 matters; the draft
acknowledges that bound correctly.

## 5. Consequences and exact remaining scope

The independent generator observed

- A = (1,0,1,1,d,1,1) reaches K by deleting its last increment.
- A* = (1,0,1,1,d,0,1) reaches K by either merge M5,6 or M6,7.

Thus the proved value G(K) = 2 excludes value two at both parents.
The internal-zero candidate is ruled out for the entire stated domain;
there is no unsupported assertion of its exact positive value.

The pinned Q reduction, Section 13, already records fourteen distinct
children at X5(4,2), eleven exclusions, and zero/one witnesses. A separate
structural move check confirms the fourteen-child count and the presence
of the three named outstanding children. Closing A_5 leaves exactly

\[
G(1,1,0,1,5,1,1)\ne2,\qquad
G(1,1,2,5,1,1)\ne2.
\]

The manuscript states the resulting conditional equivalence correctly
and claims neither remaining exclusion. The second-left-zero drafter's
ongoing work was not used as an input to this review.

## 6. Severity and handoff

| Severity | Findings |
|---|---|
| P0 | None found: no false stated mathematical conclusion or incomplete mex step identified |
| P1 | None found: no missing legal move, boundary case, single-step reply, or required input identified |
| P2 | None found within the submitted mathematical and scope claims |

Approval applies only to the frozen final-note hash above. Any mathematical
change after this handoff requires a new hash and corresponding review.
A separate fresh verifier may check the eventual repository integration;
this Reviewer report is not a substitute for that role.

## Appendix: pinned source SHA-256 values

| Input file at a388675 | SHA-256 |
|---|---|
| research/CRIM4_COMPOSITION_GAME.md | 4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67 |
| research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md | 39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126 |
| research/CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md | 8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1 |
| research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md | f372313ae5f9dacf1de56876a5b4fc9cb4a540261b386740a023ed13ad64dede |
| research/crim4_family_automaton_check.py | 74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66 |
<!-- END REVIEWER RECORD -->

---

<!-- BEGIN FRESH VERIFIER RECORD -->
# Fresh independent verification: first internal-left-zero terminal reply

## Verdict

**APPROVE on the stated domain, conditional only on the explicitly adopted old mathematical inputs.** No P0, P1, or P2 defect was found in this proof or its stated consequences. This is an independent mathematical review accompanied by a newly written, actually executed symbolic transcription check; it is not a Lean proof or a reproof of the older DFA theorem and positive-value lemmas.

The accepted new statement is

\[
G(1,0,1,1,d,1)=2\qquad(d\ge3\text{ odd}).
\]

The two consequent exclusions for `(1,0,1,1,d,1,1)` and `(1,0,1,1,d,0,1)` follow by legal moves to that value-2 position. No exact value for either parent is established. Relative to the fixed input checkpoint, this closes only the first of the three remaining child exclusions at `X5(4,2)`.

## Role, handoff, and reproducibility

- Role: fresh-context Verifier under `adversarial-spec-verification`. I did not draft or modify the mathematical proof, read another current review's conclusions, rerun an old test, or modify the repository.
- Fixed base commit: `a38867595284c3eb0d2bc1a6f8de761e0f88ddef`.
- Original draft SHA256, verified before reading: `3038e0073bffbddf6ffb8d111ca57bd7ed5a9904afad52b17b098ef539b71d0c`.
- Final proof: `/workspace/scratch/261f044369bd/q_first_zero_final.md`.
- Final SHA256, verified before reading: `329b955f3fbc90dc2f33ce94eb7247c523e19b9e7773f30ce3d5d3a8715ac68a`.
- Replacing only the entire `**Status:**` line with a fixed marker gives SHA256 `80db0ea362a3b231ca93e3052a3760e6390c7bf3356acce3c24b7b76ae437659` for both versions. Byte comparison after that replacement confirmed that nothing else changed.

All old inputs in the checker are read with `git show BASE_COMMIT:path`, then checked against individually pinned SHA256 values. Their full manifest is in `q_first_zero_observations.json`. They are not read from mutable working-tree copies. The old DFA checker contributes only its `DELTA` and `ACCEPTING` literal assignments, extracted with `ast.literal_eval`; its module is neither imported nor executed.

The final proof's raw hash is pinned in the new checker. The default proof path is `research/CRIM4_Q_FIRST_ZERO_LAST_REPLY.md` under the detected repository; `--proof`, `--repo`, and `--output` are supported. Thus subsequent edits to old status or proof files do not silently change this run's mathematical inputs.

## Concrete verification observations

### 1. Complete move list and mex coverage

The checker represents `d=3+2*t` for integer `t>=0`. It generates only single-step legal moves on affine increment tuples. It parses the ten children from the reviewed proof's Section 2 table and compares them with the independently generated option set.

Actual result: **11 formal move types, exactly 10 distinct children**. The only duplicated target is `(1,1,1,d,1)`, arising from the two edges incident to the first zero. Pairwise equality of every two displayed child tuples was solved as an exact affine system; no distinct pair coincides at any permitted integer `t>=0`. This checks the whole domain rather than a collection of parameter samples.

The six asserted P children all end in accepting DFA state 2. The zero-merge child is exactly the old interface family `E_d`, whose odd-domain value is 1. The remaining three children have these mechanically checked legal replies:

| Child | Reply observed | Why its value is available |
|---|---|---|
| `(1,0,1,1,d-1,1)` | Merge either edge of its zero to `(1,1,1,d-1,1)` | Interface theorem at even `d-1>=2` |
| `(1,0,1,d+1,1)` | Decrement the first 1, trim both leading zeros, reach `(1,d+1,1)` | S2 Section 2.1 at even `d+1>=4` |
| `(1,0,1,1,d)` | Delete the final increment, reach `(1,0,1,1)` | Conjugation to `(1,1,2)`, S2 Section 2.2 |

These give six children of value 0, one of value 1, and three that cannot have value 2 because each has a value-2 option. The complete classification therefore supplies 0 and 1 and excludes 2 from every option. The claimed mex 2 follows; no induction on this new K family and no exact values for the three replying children are needed.

### 2. Citation domains and the smallest parameter

I read the cited statements in the fixed git objects for the three-left-one interface note and S2 Sections 2.1–2.2. Their domains match every use:

| Input | Parameter reached | Old domain | Boundary at `d=3` |
|---|---|---|---|
| `G(E_d)=1` | odd `d>=3` | positive odd | `E_3` |
| `G(E_(d-1))=2` | even `d-1>=2` | positive even | `E_2=(1,1,1,2,1)` |
| `G(1,d+1,1)=2` | even `d+1>=4` | positive even | `(1,4,1)` |
| `G(1,1,2)=2` | fixed `c=2` | positive even | unchanged |

The new checker verifies these parity and lower-bound conditions algebraically. It also records the actual ten child tuples at `d=3`, which remain distinct. The boundary does not require extending a `c>=4` result to `c=2`.

### 3. Conjugation

Both independent descriptions agree:

- Boundary word: `ENNENEN` becomes `ENENEEN` under reversal and E/N exchange, and the latter is the word of `(1,1,2)`.
- The bottom-to-top row lengths of `(1,0,1,1)` are `[1,1,2,3]`; conjugating the partition gives bottom-to-top lengths `[1,2,4]`, hence increments `[1,1,2]`.

Thus the use of S2's even `c=2` value is attached to the correct conjugate position. Conjugation preserves this row/column deletion game by exchanging the two kinds of deletion.

### 4. Uniform DFA argument

The five prefix calculations have the claimed states: 10, 10, 2, 5, 2, in the proof's order. Actual transition traces include:

| Required identity | Observed state trace |
|---|---|
| `10 --EEE--> 4` | `10,1,2,4` |
| `4 --EE--> 4` | `4,2,4` |
| `2 --E--> 4` | `2,4` |
| `5 --E--> 8` | `5,8` |
| `8 --EE--> 8` | `8,5,8` |
| `5 --EE--> 5` | `5,8,5` |
| `4 --NEN--> 2` | `4,8,5,2` |
| `8 --NN--> 2` | `8,5,2` |
| `5 --N--> 2` | `5,2` |

Each symbolic E-run is decomposed into the required initial word followed by a nonnegative integer number of `EE` blocks. The exact fixed points at 4, 8, and 5 justify arbitrarily many repetitions. In particular the state-10 calculation correctly requires the initial `EEE`; the proof does not silently replace the domain by all positive odd lengths. All six complete child words end at accepting state 2.

These are fixed automaton identities, not a bounded experiment over `d`. Acceptance as P still uses the explicitly adopted complete P/N DFA theorem as an old input.

### 5. Consequences and exact scope

The new checker verifies the terminal deletion from `(1,0,1,1,d,1,1)` to the new K position. It also verifies the penultimate decrement to `(1,0,1,1,d,0,1)` and both merges of that last zero back to K. Consequently the attempted penultimate-decrement target is itself not of value 2. This agrees with the proof's choice of terminal deletion.

The full tuples differ from the earlier boundary note's `K_d=(1,1,1,0,d,1)` and from its successful internal-zero reply `(1,1,1,0,d,0,1)`. No theorem is transferred by moving a zero or by reusing a letter name.

The fixed-base Q Section 13 supplies the previous three-member remaining set and the already-established witnesses of values 0 and 1. A new single-step check confirms that `X5(4,2)` has fourteen distinct children. Removing the newly closed first member leaves exactly

```
(1,1,0,1,5,1,1)
(1,1,2,5,1,1)
```

Thus this proof changes the fixed-checkpoint count from eleven to twelve excluded children. It does not prove either remaining exclusion, the whole `u=4` strip, general even-even X5, general Q exclusion, or exact Q=3. The earlier positive lemmas and eleven already-closed children were read as frozen inputs; their complete prior proofs were not rerun in this verification.

## Execution record

After pinning the final proof hash, I ran exactly:

```bash
python /workspace/scratch/261f044369bd/q_first_zero_symbolic_check.py --proof /workspace/scratch/261f044369bd/q_first_zero_final.md --output /workspace/scratch/261f044369bd/q_first_zero_observations.json
```

Observed exit code: **0**. The output recorded `formal_moves: 11`, `distinct_children: 10`, `zero_final_states: [2,2,2,2,2,2]`, the three reply targets shown above, and exactly the two remaining tuples shown above. The JSON additionally retains all transition traces, input hashes, affine decompositions, boundary tuples, proof hash, and checker hash.

An earlier execution used the hash-verified draft. The final execution followed only the status-line update and raw-hash repinning; no extra parameter sweep, old certificate rerun, SG recursion, or expanded testing was performed.

## Severity assessment

- **P0: none found.** The mathematical claims examined are supported by complete move coverage and correctly scoped old inputs.
- **P1: none found.** No omitted boundary, illegal reply, collision at a permitted parameter, or mutable-input dependency was found.
- **P2: none found.** The proof already distinguishes this K tuple from the older namesake and limits its conclusion appropriately.

The recorded `PASS` refers to the explicit finite symbolic and transition checks above. The independent approval of the mathematical argument additionally uses ordinary mex reasoning, conjugation symmetry, and the frozen old theorems stated in the proof. It is not an assertion that a finite script independently proves those old theorems or resolves the remaining research problem.
<!-- END FRESH VERIFIER RECORD -->
