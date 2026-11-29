# Q internal-zero reply: review and publication record

Date: 30 November 2026 (Beijing time, UTC+8).

## Accepted result and fixed input

The user proposed decrementing the penultimate 1 of
Z_d=(1,1,1,0,d,1,1). The new
[proof](../research/CRIM4_Q_LEFT_ZERO_C_REPLY.md) establishes
G(1,1,1,0,d,0,1)=2 for every odd d>=3 and hence G(Z_d)!=2.

Its two necessary new auxiliaries have values
G(1,0,1,0,d,0)=2 and G(1,1,1,0,d,0,0)=1.
The complete distinct option counts are six, eight and ten.
At X5(4,2), eleven of fourteen children now avoid 2; exactly the
three conditions in Q Section 13 remain. No full X5/Q result is claimed.

All imported mathematical inputs are fixed at
[515f55d](https://github.com/hang4309/open-math-research/commit/515f55df522f636b5b9543ab1c022d0f5902e399).
The original old proofs were used as inputs, not rerun.
The d=3 endpoint is covered by Closure Section 3.6, separately from
Four's even c>=4 family.

## Roles and exact publication artifacts

The drafting work was separated from an independent Reviewer and a
fresh-context Verifier. The Reviewer also checked the updated scope
documents; the Verifier independently wrote and ran a symbolic checker.
Both approved the final mathematical proof. Their complete records are
embedded below without changing their text.

| Artifact | SHA-256 |
|---|---|
| Published mathematical proof | 0afa86c6772847d0ad2301007e89831c67b931c30282121686f103f1b3e41055 |
| Independent Reviewer record | 940aa101484c078ca2c27dd152a144ad9139fb76823a2c4536207f715afae7ac |
| Fresh Verifier record, including publication adaptation | cee64b371f0a8725af56d7c4e1cd07ff09cccf960117c983b66bb2e3d36e9f58 |
| Published symbolic checker | ce23a78caa35213f79437d547b2c948eddc5d0fa431db79b9b465801faa1c359 |
| Published structured observations | 0dc1e13e29b8cb4df305ab07b0aee27c1526f08ace2102ef3abc094eb6b94e79 |

The proof differs from the original reviewed draft only in its status
line. A P2 publication-reproduction issue in the checker was corrected:
the old input hashes were initially checked against mutable worktree files,
but this change also updates the old left-zero note's status. The final
checker reads the original BASE_COMMIT git objects and still enforces all
eight original hashes. No mathematical check was removed or changed.
The Verifier checked that exact adaptation and ran it successfully using
the default published proof path.

## Reproduction and observations

From a local checkout containing the fixed input commit:

~~~bash
python3 audit/crim4_q_left_zero_c_symbolic_check.py \
  --repo . \
  --output /tmp/crim4_q_left_zero_c_observations.json
~~~

The [published observations](crim4_q_left_zero_c_symbolic_observations.json)
contain actual move multiplicities, all 88 affine noncollision comparisons,
11 reply edges, DFA paths and the three complete mex obligation summaries.
The script does not compute SG values; imported positive-value theorems
remain explicit mathematical inputs. Its DFA cycles prove the stated
unbounded parity identities, rather than sample a list of d values.

The original execution commands and transient artifact names in the
embedded reports record their review sessions. The command above and
the published checker provide the portable final reproduction entry point.
Embedded record hashes cover the exact text between their BEGIN/END marker
lines, without those marker lines.

## External state checked in this continuation

- Research branch at the start and final pre-publication check:
  crim4-staircase-sg-20261129 at 515f55d.
- PR #5 was open, Draft and unmerged; no base synchronization or main edit.
- Public issues ordered by update time showed no new audit after #15.
  Its three historical-handoff formatting fixes had already been committed
  to this research branch at 58c5a5c; no new issue action was needed.
- The connected personal mailbox was identified before searching.
  The latest matching GitHub notification remained the old failure for
  run 46286014849, not a failure of this new proof. No work mailbox,
  reconnection, mail sending or issue comment was used.
- New commits use [skip ci]. Old finite certificates and workflows were
  not rerun; no new Lean formalization, CI proof certification or global
  novelty determination is claimed.

## Independent Reviewer record

<!-- BEGIN REVIEWER RECORD -->
# Q internal-zero candidate: independent review

## 1. Verdict and exact scope

**Verdict: approve the mathematical argument on its stated domain, relative to the established inputs at checkpoint `515f55df522f636b5b9543ab1c022d0f5902e399`.**

- **P0: none found.** No false mathematical claim, omitted legal child, illegal reply, missing mex witness, domain escape, or circular dependency was found.
- **P1: none found.** No unresolved substantive gap in the stated argument was found.
- **P2: none found in the requested mathematical and documentation-scope review.** No cosmetic changes are requested.

The accepted conclusions are, for every odd integer `d>=3`,

\[
G(1,0,1,0,d,0)=2,
\qquad G(1,1,1,0,d,0,0)=1,
\qquad G(1,1,1,0,d,0,1)=2,
\]

and consequently

\[
G(1,1,1,0,d,1,1)\ne2.
\]

This review does not assign an exact value to the last position. At `X5(4,2)` it accepts only the reduction to the three explicitly remaining child exclusions. It does not certify a full `u=4` strip, the full even-even X5 theorem, general Q exclusion, exact Q=3, or the staircase conclusion.

The pre-existing positive-value lemmas and adopted complete P/N automaton are the fixed mathematical inputs. Their actual statements, applicable domains, and local dependency use were inspected; their older proofs were not rerun or redrafted. No claim of a new proof of the automaton, CI certification, formalization, or novelty is made.

## 2. Artifact identity and role separation

The original repository HEAD was checked before source review and matched
`515f55df522f636b5b9543ab1c022d0f5902e399`; its working tree was clean at that check.

The submitted proof was hashed before reading. Observed and expected SHA256 agreed:

| Artifact | SHA256 |
|---|---|
| `q_c_candidate_draft.md` | `0ba69ccd1952ed958d328f470f10e089278ca2a5ab73fd6d6d0d8f36c0313921` |
| `q_c_candidate_final.md` | `0afa86c6772847d0ad2301007e89831c67b931c30282121686f103f1b3e41055` |

The final artifact was independently hashed before comparison. Its entire text is exactly the reviewed draft with the single replacement

```diff
-**Status:** symbolic proof draft for independent review.
+**Status:** proved by complete symbolic mex arguments for odd d>=3.
```

No mathematical content changed. The approval therefore applies to that exact final hash as well.

The reviewer stayed in the Reviewer role under adversarial-spec-verification. The reviewer did not draft or repair the proof, alter the repository, or accept a drafting party's self-reported PASS as evidence. The computations below were independently written and executed for this review.

## 3. Actual symbolic checks and their limits

Reproduction command:

```bash
python /workspace/scratch/261f044369bd/q_c_candidate_review_check.py
```

The executed script parses the submitted markdown option tables and compares them with a generic implementation of the three composition move rules. Affine parameters remain symbolic. Positivity and pairwise separation are checked on `d=2k+3`, `k>=0`; no integer-parameter loop is used. Explicit reply targets are independently checked for membership in the corresponding one-step option set.

For the DFA it reads only the static transition-table literals from the two existing repository files, using AST literal extraction. It neither imports nor executes those old checking scripts. The two 17-state tables and accepting-state sets agree. Prefix states, seed E-runs, EE cycles, and suffix transitions are then evaluated directly. Boundary words are independently reconstructed from each displayed increment tuple before the composed P claims are checked.

There is no SG evaluator, recursive game traversal, parameter sweep, or rerun of an old finite certificate. Numerical check counts below describe transcription coverage, not statistical confidence or independent proofs of the quoted positive-value inputs.

Supporting artifact hashes:

| Artifact | SHA256 |
|---|---|
| `q_c_candidate_review_check.py` | `598322857e4d9855f19b912ac1c18160d0a3c9b68beab14611a668a2ffe0724e` |
| `q_c_candidate_review_evidence.json` | `339f0a3ffdb77b4c448e5d4eef7a561697c71365bc7da42e44116ea5d2c25f1c` |

The JSON records actual children, all move multiplicities, reply moves, observed states, and the fixed-parent source map, rather than a bare PASS flag.

## 4. Complete option lists and mex obligations

The relevant rules are those of `research/CRIM4_COMPOSITION_GAME.md`: decrement any positive increment and trim only leading zeros, merge any adjacent pair, or delete the final increment. Internal and trailing zeros are retained.

| Family | Positive-coordinate decrements | Adjacent merges | Final deletion | Formal moves | Distinct children observed |
|---|---:|---:|---:|---:|---:|
| `T_d=(1,0,1,0,d,0)` | 3 | 5 | 1 | 9 | 6 |
| `H_d=(1,1,1,0,d,0,0)` | 4 | 6 | 1 | 11 | 8 |
| `C_d=(1,1,1,0,d,0,1)` | 5 | 6 | 1 | 12 | 10 |

Here a decrement of the symbolic positive coordinate represents all column deletions inducing that same coordinate change. These are formal move types, not counts of individual columns.

For T, the first two merge edges coincide, the next two coincide, and the last merge coincides with deleting its terminal zero. For H, merge edges `(c3,c4)` and `(c4,c5)` coincide; merges `(c5,c6)`, `(c6,c7)` and final deletion all coincide. For C, only the two pairs of edges surrounding its respective zeros coincide. The script proves that the displayed distinct rows remain pairwise different throughout `d>=3`, including the smallest case, by coordinate separation on the whole symbolic domain.

The mex audit uses the row order in the frozen draft:

| Family | Actual zero options | Actual one options | Remaining exclusions of target value |
|---|---|---|---|
| T, target 2 | Rows 1, 2, 3, 5 | Row 4 | Row 6 has a legal reply to `(1,1,0,d)`, already SG 2 |
| H, target 1 | Rows 2, 3, 4, 5, 8 | None required | Rows 1, 6, 7 each have a legal SG-1 reply |
| C, target 2 | Rows 1, 10 | Row 5 is H | Rows 2, 3, 4, 6, 7, 8 have legal SG-2 replies; row 9 is at least 3 |

Thus T has 0 and 1 and avoids 2; H has 0 and avoids 1; C has 0 and 1 and avoids 2. Each is a complete mex argument. The code checked ten displayed reply certificates inside these three arguments and the additional `Z_d -> C_d` move, for eleven legal single-step certificates in all.

In particular, H's row 7 is not called P. It merges to `(2,1,d,0,0)`, whose value 1 is the repaired auxiliary actually proved in First Section 3.1. The rejected P label is not reused.

## 5. DFA evidence for unbounded odd d

The observed prefix states, in the order of the draft table, are

```text
(1,0) -> 7
(1,0,0,0) -> 7
(1,0,1) -> 5
(1,0,1,0) -> 2
(1,1,0) -> 13
(1,1,0,0) -> 10
(1,1,1,0) -> 7
(2,1,0) -> 2
```

These are outputs of finite fixed words, not sampled parameter results. The unbounded-run checks observed:

| Start | Seed | Seed endpoint | Endpoint after a further EE |
|---:|---|---:|---:|
| 7 | E | 8 | 8 |
| 5 | E | 8 | 8 |
| 2 | E | 4 | 4 |
| 10 | EEE | 4 | 4 |
| 13 | E | 15 | 15 |
| 2 | EE | 2 | 2 |
| 7 | EE | 5 | 5 |

The fourth row is an actual domain-sensitive point: the odd E-run from state 10 reaches 4 from length 3 onward, not from length 1. The proof states `d>=3` and uses the correct EEE seed. The other odd cases use E followed by EE cycles. The positive even cases use EE followed by EE cycles. This supplies the required identities for every allowed parameter.

The five suffix observations are

\[
8\xrightarrow{NN}2,\quad 2\xrightarrow{NN}2,\quad
4\xrightarrow{NNN}2,\quad5\xrightarrow{NNN}2,\quad
15\xrightarrow{NNEN}14.
\]

The ten distinct composed P identities finish in the following states:

| Position | Final state |
|---|---:|
| `(1,0,d,0)` | 2 |
| `(1,0,0,0,d,0)` | 2 |
| `(1,0,1,0,d-1,0)` | 2 |
| `(1,0,1,d,0)` | 2 |
| `(1,0,1,0,d,0,0)` | 2 |
| `(1,1,0,0,d,0,0)` | 2 |
| `(1,1,1,0,d-1,0,0)` | 2 |
| `(2,1,0,d,0,0)` | 2 |
| `(1,1,1,0,d,0)` | 2 |
| `(1,1,0,d,0,1)` | 14 |

Both 2 and 14 belong to the adopted accepting set `{0,1,2,4,10,14,16}`. The shared H/C row is one identity used twice. Therefore the four T zero claims, five H zero claims and two C zero claims are all supplied.

## 6. Positive-value inputs, domain boundaries, and non-circularity

All source names in this section refer to `research/` at the fixed input checkpoint.

| Input actually used | Source inspected | Domain check |
|---|---|---|
| `G(1,1,0,d)=2` | `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, I.6 and III.2 | Source covers positive odd d; new use has d>=3 |
| `G(1,1,0,d,0)=1` | Same, III.2, equation (2.4) | Source covers positive odd d; new use has d>=3 |
| `G(1,1,0,0,d,0)=2` | Same, I.6 | Source requires odd d>=3; matches exactly |
| `G(3,0,d,0,1)=2` | Same, I.4.3 | Explicitly covers odd d>=3, including d=3 |
| `G(1,1,c,0,1)=2` | `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md`, Section 3, q=0 | Applied with c=d+1>=4 even |
| `G(1,1,0,0,c,0,1)=2` | Four I.7, q=0 | Applied here only when c=d-1>=4 even |
| `G(1,1,0,0,2,0,1)=2` | `CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md`, Section 3.6 | Exactly the d=3 central-reply position; separately proved at c=2 |
| `G(2,1,d,0,0)=1` | `CRIM4_Q_FIRST_LEFT_MERGE.md`, Section 3.1, auxiliary L_d | Odd d>=3; proof of L_d precedes and does not depend on its surrounding main theorem |
| `G(1,1,1,0,d,1)>=3` | `CRIM4_Q_LEFT_ZERO_BOUNDARY.md`, Section 4 | Odd d>=3; based on explicit old 0,1,2 options, with no dependence on the new candidate |

For H's other SG-1 reply, `(3,0,d,0,0)` has boundary length `d+8`, odd for odd d, starts EEE and ends NNN. It meets the hypotheses of Old Corollary 1.1 exactly. This is not an invocation of arbitrary positive-value preservation by an OAE prefix.

The new dependency order is: fixed old inputs and the adopted DFA establish T and H independently; those two values plus the fixed inputs establish C; the legal decrement from Z to C establishes the Z exclusion. The only new-proof input from the old Z boundary note is the already-established K lower bound in Section 4. The later update recording `C_d^*=2` is not used as an input. No dependency returns from the new Z conclusion to T, H, C, or K.

The local C name is explicitly distinguished from the terminal-two-support C name by its full tuple. No formula is imported merely because the names coincide.

## 7. The fixed X5(4,2) consequence

The independent one-step check of `(1,1,1,1,5,1,1)` yields fourteen distinct options. Its three residual tuples are exactly

\[
(1,0,1,1,5,1,1),\quad
(1,1,0,1,5,1,1),\quad
(1,1,2,5,1,1).
\]

The other eleven consist of the ten already excluded at the checkpoint plus `Z_5`, now excluded by C. The JSON contains a source map for each of those eleven: Old supplies endpoint zero options and the terminal-decrement one option; Closure supplies the central/right-interface and right-zero exclusions; First, Interface and the terminal-two result supply their previously established exclusions; the present proof supplies only Z_5.

Thus the claimed `14 total / 11 excluded / 3 residual` bookkeeping is exact. With the old zero and one witnesses, the parent has value 2 if and only if all three residual options avoid 2. This does not assert any of the three residual exclusions.

## 8. Documentation-preview scope check

All four additional handoffs were hashed and matched the supplied expected values before their contents were reviewed:

| Artifact | SHA256 |
|---|---|
| `q_c_doc_preview/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md` | `e151cccf13264268851f6843ed83bce9923785a43226c5b95b745405dcb08cc1` |
| `q_c_doc_preview/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md` | `f372313ae5f9dacf1de56876a5b4fc9cb4a540261b386740a023ed13ad64dede` |
| `q_c_doc_preview/CRIM4_Q_LEFT_ZERO_BOUNDARY.md` | `47e5bd4e5096f4c563df7714b1e19d59af1118631ac19615b00f1a115fe1f78a` |
| `q_c_handoff_prefix.md` | `adc9de2023e0bf1a75f0845045798617325897262d4b3a1d9adb0c313a763aa9` |

The three preview diffs and the current handoff sections agree with the approved mathematical scope. They state the same odd-d domain, the six/eight/ten complete option counts, the separate c=2 endpoint, the legal Z reply, the eleven excluded parent options, and the exact three remaining conditions. They do not promote the Z exclusion to an exact Z value or claim that X5/Q is fully proved.

The prior four-child checkpoint is labelled historical, and the left-zero note explicitly distinguishes its old failed-reply proof from the later successful C reply. The old K lower bound remains intact. References to the new proof, Q Section 13, the left-zero update, Closure Section 3.6, and the repaired First auxiliary are consistent.

**No substantive scope or mathematical-reference error was found in those additions.** This ancillary check does not authenticate the handoff's external PR/mail activity history, future publication commit placeholders, or another agent's eventual verification result. Those operational statements are outside this mathematical review and remain the publishing agent's responsibility.

The reviewer modified only the requested scratch review artifacts. The repository and the submitted proof files were not changed by this reviewer.
<!-- END REVIEWER RECORD -->

## Fresh Verifier record

<!-- BEGIN VERIFIER RECORD -->
# C_d internal-zero reply: fresh independent verification

## Verdict

**APPROVE. No P0, P1, or P2 finding was identified in the frozen final proof.**

The complete argument establishes

\[
G(1,1,1,0,d,0,1)=2\qquad(d\ge3\text{ odd})
\]

from the already-adopted complete P/N DFA and the explicitly cited positive-value repository lemmas. Its legal incoming move therefore establishes

\[
G(1,1,1,0,d,1,1)\ne2\qquad(d\ge3\text{ odd}).
\]

No exact value of the latter family is claimed or needed. The conclusion about the three remaining conditions at X5(4,2) follows from the fixed checkpoint's four-condition equivalence; this note does not establish those three exclusions or the general X5/Q statements.

This was a verification role: the verifier did not draft or edit the proof, did not inspect another reviewer's report or internal draft discussion, and did not modify the repository or commit changes. It used the delivered artifact, the game definition, the named established inputs, and a newly written independent symbolic checker. No old test was run, and no SG recursion, finite SG certificate, or parameter scan was used.

## Artifact identity and handoff

The repository HEAD was read and matched the requested starting commit:

`515f55df522f636b5b9543ab1c022d0f5902e399`.

Both artifacts were hashed before their contents were inspected:

| Artifact | SHA-256 |
|---|---|
| Frozen draft, q_c_candidate_draft.md | `0ba69ccd1952ed958d328f470f10e089278ca2a5ab73fd6d6d0d8f36c0313921` |
| Frozen final proof, q_c_candidate_final.md | `0afa86c6772847d0ad2301007e89831c67b931c30282121686f103f1b3e41055` |
| Initial checker, preserved as q_c_candidate_symbolic_check_before_pinned_inputs.py | `21c5586b8fe9930e941595acee579e7f34f3e2ec810e365e48f60ce525121108` |
| Pre-publication final-proof observations, q_c_candidate_symbolic_observations.json | `997821b783bdde0608fad8553809a7b454cb35c36c551dda495f69807e1923d7` |
| Preserved draft observations, q_c_candidate_draft_symbolic_observations.json | `4f00bb766e29a6ae2fec80fe110e5d2a97b4b3d6a026833758c3101ff6d5c7b6` |

An exact `diff -u` showed one changed line only: the status was changed from “symbolic proof draft for independent review” to “proved by complete symbolic mex arguments for odd d>=3.” Every mathematical line was unchanged. The checker is locked to the final proof SHA and defaults to `research/CRIM4_Q_LEFT_ZERO_C_REPLY.md` inside its supplied repository. It accepts `--proof` to verify the same locked bytes before repository publication.

The checker also locks hashes of the game definition, six mathematical input notes, and the existing DFA-data source. Those eight hashes appear in its source and its observations. The old checker is parsed as data only to compare its literal DFA constants; it is neither imported nor executed.

## Complete one-step coverage

The checker independently implements the three rules from `research/CRIM4_COMPOSITION_GAME.md`: decrement a positive increment with leading-zero trimming, merge any adjacent pair, and delete the last increment. Increment values are exact affine expressions in a formal d, not selected integer substitutions.

| Family in the submitted proof | Raw legal moves | Distinct children | Independent finding |
|---|---:|---:|---|
| T_d=(1,0,1,0,d,0) | 9 | 6 | The six submitted rows exhaust the moves. |
| H_d=(1,1,1,0,d,0,0) | 11 | 8 | The eight submitted rows exhaust the moves. |
| C_d=(1,1,1,0,d,0,1) | 12 | 10 | The ten submitted rows exhaust the moves. |

Every move is printed under its resulting child in the JSON. For T_d, the two first zero-adjacent edges give its fourth row, the next two give its fifth row, and the last merge agrees with final deletion. For H_d, the last two merges and final deletion agree. For C_d, precisely the two edges around each internal zero agree. No further collision occurs for any odd d>=3.

The noncollision check does not assume that distinct formal expressions stay distinct after substitution. It solves the coordinate-wise affine equality constraints for each pair and rejects any common root that is an odd integer at least three. It checks 15+28+45=88 pairs, with the reason for each impossibility recorded. This covers d=3 within the full domain.

The eleven asserted reply edges, including Z_d to C_d, were all found among the independently generated one-step moves. The last edge is specifically `decrement[6]` in the one-based increment convention. The reply from the first child of H_d may also be achieved by a merge, but the draft's stated final deletion is indeed present.

## Mex obligations and unknown option values

The following are review conclusions about the submitted proof, not SG values computed by an evaluator:

| Family | Required witnesses | Full exclusion check |
|---|---|---|
| T_d, target 2 | Its P rows supply 0; row four has established SG 1. | Four P rows, the established SG-1 row, and row six's legal SG-2 reply cover all six children. |
| H_d, target 1 | Any of its five P rows supplies 0. | The other three rows have legal SG-1 replies; hence all eight children avoid 1. |
| C_d, target 2 | Its first and last rows are P; the H_d row supplies SG 1. | Six rows have legal SG-2 replies; one has established lower bound at least 3; the remaining three are the exact 0,1,0 rows. |

Thus the proof checks both halves of each mex statement: all lower values occur, and the candidate value occurs in no option. In particular, it never treats the existence of an SG-2 reply as an exact value for the replying child. The use of `G(1,1,1,0,d,1)>=3` only excludes 2 and is sufficient.

The checker prints and checks the coverage of all three obligation summaries. It explicitly treats imported positive values as named theorem inputs, rather than advertising them as newly computed values.

## Citation domains and the d=3 boundary

I read the cited portions of the fixed input files and checked the substitutions against their actual stated domains.

| Submitted use | Checked input and domain |
|---|---|
| G(1,1,0,d)=2 | Four I.6 and III.2 prove the odd row formula; odd d>=3 is included. |
| G(1,1,0,d,0)=1 | Four III.2, equation (2.4), gives the required odd-parameter value. |
| G(1,1,0,0,d,0)=2 | Four I.6 explicitly proves the odd rectangle family for d>=3. |
| G(3,0,d,0,1)=2 | Four I.4.3 explicitly includes odd d=3; its U/V calls use even d-1>=2, not an invalid c>=4 call. |
| G(1,1,d+1,0,1)=2 | S2 Section 3 applies with even c=d+1>=4 and q=0, including d=3. |
| G(1,1,0,0,d-1,0,1)=2 | For odd d>=5, Four I.7 applies with even c=d-1>=4. At d=3, Closure Section 3.6 proves exactly (1,1,0,0,2,0,1) separately. |
| G(2,1,d,0,0)=1 | First Section 3.1 proves this auxiliary L_d for every odd d>=3. The draft does not reuse the previously rejected P claim about (1,1,1,d,0,0). |
| G(1,1,1,0,d,1)>=3 | Zero Section 4 proves this from independent 0,1,2 children before, and without, the present Z_d exclusion. No circular dependence appears. |

The extra protected-ends use is also valid: `(3,0,d,0,0)` has canonical word length d+8, which is odd, begins with EEE, and ends with NNN. These are precisely Old Corollary 1.1's hypotheses. The checker records those symbolic length and end conditions.

The most delicate central-decrement case therefore has an explicit and valid two-branch domain proof. No formula restricted to c>=4 is silently extended to c=2.

## Uniform DFA verification

The existing DFA is an adopted mathematical input. This review verifies every finite-state identity claimed in the new note; it does not re-prove the external theorem identifying the automaton with P positions.

The independently copied table matched the pinned table data. All eight claimed fixed prefix states, seven E-run identities, and five fixed suffix identities were checked. The JSON prints the actual paths. For the ten distinct P-family identities (one is used in both H and C), the observed endpoint states are:

| Use | Prefix state | State after the symbolic E-run | Suffix | Final state |
|---|---:|---:|---|---:|
| T.1 | 7 | 8 | NN | 2 |
| T.2 | 7 | 8 | NN | 2 |
| T.3 | 2 | 2 | NN | 2 |
| T.5 | 5 | 8 | NN | 2 |
| H.2 | 2 | 4 | NNN | 2 |
| H.3 | 10 | 4 | NNN | 2 |
| H.4 | 7 | 5 | NNN | 2 |
| H.5 | 2 | 4 | NNN | 2 |
| H.8 / C.10 | 7 | 8 | NN | 2 |
| C.1 | 13 | 15 | NNEN | 14 |

Both endpoint states are accepting. These are unbounded identities: the checker writes d=3+2k, k>=0, and verifies a finite initial E-run followed by a genuine EE cycle. For d-1 it uses E^(2+2k); for the separately stated even-c identities it verifies the length-two anchor and the EE cycle. It does not substitute a few d values and extrapolate.

## Execution record

The final locked run was:

```bash
python3 /workspace/scratch/261f044369bd/q_c_candidate_symbolic_check.py \
  --repo /workspace/scratch/261f044369bd/open-math-research \
  --proof /workspace/scratch/261f044369bd/q_c_candidate_final.md \
  --output /workspace/scratch/261f044369bd/q_c_candidate_symbolic_observations.json
```

It exited with status 0 and printed the actual counts:

```json
{
  "proof_sha256": "0afa86c6772847d0ad2301007e89831c67b931c30282121686f103f1b3e41055",
  "raw_moves": {"T": 9, "H": 11, "C": 12},
  "distinct_options": {"T": 6, "H": 8, "C": 10},
  "symbolic_noncollision_pairs": 88,
  "one_step_replies": 11,
  "unbounded_DFA_run_identities": 7,
  "uniform_P_rows": 10,
  "mex_obligations": ["T", "H", "C"]
}
```

After execution, I inspected the per-row move lists, the actual reply edges, the P-row transition paths, the domain records, and the mex coverage records. The structured output is the auditable observation record; the approval rests on that record together with the separate mathematical and source-domain review above. No broader test or new mathematical claim was added after this verification.

## Publication reproducibility correction and final default-path run

After the mathematical review, the publisher identified a checker reproducibility issue: the published continuation also updates the status and adds a new section to the Zero input note. The first checker read input files from the current worktree, so it would correctly reject that changed file against the fixed checkpoint's old hash. This is a **resolved P2 tooling/reproducibility issue**, not a defect in the frozen mathematical proof or an invalid mathematical input.

The publisher supplied a narrowly revised checker. I independently verified both its SHA and the preserved initial checker's SHA before reading their diff:

| Artifact | SHA-256 |
|---|---|
| Final checker, q_c_candidate_symbolic_check.py | `ce23a78caa35213f79437d547b2c948eddc5d0fa431db79b9b465801faa1c359` |
| Preserved initial checker, q_c_candidate_symbolic_check_before_pinned_inputs.py | `21c5586b8fe9930e941595acee579e7f34f3e2ec810e365e48f60ce525121108` |
| Default-publication-path observations, q_c_candidate_published_observations.json | `0dc1e13e29b8cb4df305ab07b0aee27c1526f08ace2102ef3abc094eb6b94e79` |

The exact diff contained only: importing `subprocess`; reading each named input with `git show BASE_COMMIT:path`; hashing those returned bytes against the same eight original expected hashes; parsing the DFA constants from the already-hashed bytes; and adding `input_source` metadata. No input hash was changed or removed. No shell interpolation is used for the git command. The option generation, affine collision checks, reply checks, DFA identities, domain records, and mex-obligation checks were unchanged.

I approved that scope-preserving publication correction and ran the checker once with its default published proof path:

```bash
python3 /workspace/scratch/261f044369bd/q_c_candidate_symbolic_check.py \
  --repo /workspace/scratch/261f044369bd/open-math-research \
  --output /workspace/scratch/261f044369bd/q_c_candidate_published_observations.json
```

It exited with status 0. The proof read was exactly
`/workspace/scratch/261f044369bd/open-math-research/research/CRIM4_Q_LEFT_ZERO_C_REPLY.md`,
and its observed SHA remained
`0afa86c6772847d0ad2301007e89831c67b931c30282121686f103f1b3e41055`.
The stdout again reported raw moves 9/11/12, distinct options 6/8/10, 88 symbolic noncollision pairs, 11 legal reply edges, 7 unbounded run identities, 10 uniform P rows, and all three mex obligations.

A structural comparison of the old and new observation JSONs found exactly two changed top-level fields: `proof_artifact` (the path now points into the repository) and the newly added `input_source`. **Every mathematical observation and all eight enforced input hashes were identical.** The earlier observation files were preserved. No mathematical check was broadened, no new inference was added, and the proof verdict remains APPROVE.
<!-- END VERIFIER RECORD -->
