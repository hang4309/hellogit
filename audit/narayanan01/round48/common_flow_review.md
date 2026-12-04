# ROUND48 independent common-flow and formal-contract review

Reviewer: `/root/audit_issues`, independent REVIEWER seat. Date: 2026-12-04
(UTC+8). Repository read-only; no proof repair or implementation authored here.

## Inputs, scope and verdict

The following inputs were hash-checked before reading:

| Input | SHA256 |
| --- | --- |
| Full C5 proposal `r48_c5_flow_draft.md` | `3519e762ca0ad2e59a0cfd12d43aa0522bcca15e44206cdd268da5e1d24e7af9` |
| Geometry/current C7 proposal `r48_geometry_draft.md` | `08e166d25f91159441ea0928ecdd6ec44609bdb5783e066e5f72a5255b3ebf8c` |
| New exact Lean public specification `r48_matching_public_spec.md` | `f3be3774ef637fea91bd63d6747cb99ad81a67cd7b56f5c6fd5bd165e16cdc46` |

The exact geometry, supplied shared-row obstruction and six-type structure
were already reviewed in `r48_checkpoint_review.md`, final SHA256
`174f89edb8042ccd78b49484903a71a2285719dc3146793747d1ef1c73f7be29`.
That report is preserved; this report reviews the subsequent full flow and
new formal contract rather than duplicating the checkpoint audit. Original
R21 §§2–4, R25 §2 and R36 §2 were reread directly during this review.

**PASS, analytically, for the exact stated R48 carrier and original source
union.** The full C5 construction includes every even q>=2 and every actual
retained cover, tour and direction. Together with the separately checked
current C7 continuation and the matching-size invariant, it closes the
original-K-qualified R21 plus original R25 auxiliary union on this carrier.
It does not settle the permanent inequality or all negative source classes.
The general sufficient criterion is conditional on the stated actual-group,
pool, signature, exit and inverse-ledger hypotheses; it is not an assertion
that arbitrary graphs have those properties.

## 1. One actual old row and the current complete baseline

The proof rebuilds the original I baseline on the CURRENT graph, retaining
all original K>=1 rows and all their actual I channels. It normalizes each
complete row by its actual W, so W>=K>=1, every old row has mass one, and
the original full inverse bound gives H_t<=1. The distinct new R25 rows
have m=0 and therefore do not duplicate the old m>=1 sources.

For each selected C5 group the two directed new rows each give one half
to each of its two selected roots. Each active pool consequently receives
aggregate h=1. The structural checkpoint proves that every actual old row
meeting these pools has at most one active type, using the FULL deletion
matching where required; one root also lies in only one operated odd cycle.
Thus all its d actual affected edges form one P_s, not several independently
charged accounts. Every fixed-borrow exit belongs to the same operated Q,
has the same raw beta and the same COMPLETE W, and lies outside ALL C5
pools, including inactive roots. The matching-size invariant excludes C7
pools. Hence P_s and A_s are actually disjoint.

Removing d*beta/W once and adding d*beta/(a*W) to each of the a selected
exits preserves nonnegativity and the complete unit row. The reversal is
a separate row. Other old edges and other old rows remain in the baseline.
Nonnegative complete unit rows also give the R36 legal edge ceiling u=1.
There is no reuse of a W-1 budget after normalization.

The six-type literal counts give d<=2a for all types, and d<=a for V9.
In particular V9's weak neighbor 4 sees BOTH endpoints of borrow 57, so
its weak repair count is a=4, while d can be 2 or 4. This is compatible
with the at-most-twice restoration theorem and is not an invocation of
the old equal-cardinality theorem in the d=2,a=4 case.

## 2. One physical column and every inverse source

Receiving-type uniqueness follows from actual target matching conflicts,
not from an assigned private label. Once that type is fixed, its borrowed
pair B is fixed. In a complete simple even cover the two vertices of B
can form an actual adjacent block at most once and on at most one circle.
The original I inverse reconstruction therefore allows at most two old
directions contributing selected increases to that physical target.

Every type has a genuine nonneighbor of the target root inside B. If its
position is j, starts j+1 and j-2 are unusable. They are distinct modulo
every even circle length >=4, including C4. Their two direction slots each
supply four missing slots on the SAME actual circle. With the complete
target Phi, each inverse raw edge is

`w_R = 1/[4(|R|-1)Phi(E_t)] = beta_s`.

Consequently each increment is at most w_R for V9 and 2w_R otherwise;
the at-most-two directions give Delta_t<=2w_R<=S0/2 for V9, and
Delta_t<=4w_R<=S0 for the other five types. All origins share this single
block and resource account. No support-specific copy of missing slots
is taken.

The identity `1-H_t=S0+SK+SW` is applied to a receiving target, whose even
cover is nonempty. It sums every actual circle, all usable block directions,
every original K qualification and each admitted source's COMPLETE W.
Qualified inverses without the selected type and all unselected inverse
blocks remain in H_t. The final slack is at least S0/2+SK+SW for V9 and
SK+SW otherwise. Active pools have new load one and old load zero;
inactive pools receive no repairs and retain their baseline load. This
establishes a simultaneous column statement, not just a local exit count.

## 3. Scope, all covers and combination with C7

The exact residual graph for each T/U/V source is the stated P6 joined
to O. The q=2 C8 examples prove nonemptiness only. The flow proof makes
no restriction to those examples: every actual one-circle or multi-circle
even cover, tour and retained direction is included.

The current C7 continuation was independently reviewed in the checkpoint
report. In particular the new wholly core extra pair 57 is compatible
with closure 9-10 only; its repair {01,34,57} is outside all C7 pools.
The internal roots still have ordinary cyclic neighbors. Single and double
root-2 target classes remain disjoint; all selected double-zero blocks in
one actual circle share the injective shift budget, and the unique missing
common-pair class uses four absent directions. The proof uses CURRENT
complete K/W and gives Delta<=(2/3)S0. It does not reuse obsolete numerical
values or the old U_D residual P4.

C5 modifications start at matching size three and end at size two; C7
modifications start at four and end at three. Hence neither the affected
old rows nor the receiving columns overlap between these layers. The
remaining original old rows are unchanged. The exhaustive geometry and
selector classification then supply every original R25 source on the
exact carrier. No arbitrary-F classification is inferred.

The reusable C5 criterion is valid with its hypotheses read literally:
actual groups each have two selected half-weight roots, all relevant
same-root pools of the chosen source union are checked, old-row and
receiving conflicts are proved, d<=2a and same-channel legality hold,
and the original complete inverse ledger applies. Its full-D conflict
condition is a substantive extension of the old retained-only argument.

## 4. Independent unbounded positive-withdrawal calculation

For the NEW support V, take even N>=10, q=5N-6, four pure-ordinary C_Ns
and the mixed C_N consisting of its actual six-core residual path and
N-6 ordinary vertices. These are actual covers of all q+6 residual
vertices. The core is selected before the four satellite odd cycles.

At any of the five pool roots, a pure-ordinary inverse has old L=N-1,
m=3 and r=2, since the induced C5 root sees exactly two of its four
deletion-matching endpoints and both borrowed ordinary endpoints. Only
the two positions adjacent to that root lose four outputs each, so the
literal degree is 12N-20. Satellite K terms and actual degrees are zero
separately. Therefore the COMPLETE quantities are

`A=5N/[2(N-1)]`, `beta=1/(10N)`,
`K=W=(6N-10)/(5N)>=1`, `f=1/(12N-20)`.

Four pure-ordinary channels give H_t>=4N/(6N-10)>2/3 at EVERY pool root.
Summing the five direct residual capacities gives at most
`5(2N-10)/(6N-10)<5/3<2`, below the two new directed rows' demand. Thus
positive old-mass movement is genuinely necessary for this unbounded
family under every direct-root allocation. This is not an overload claim
against the completed common table. The same computation also applies
to the older T/U carriers, but repeating them is unnecessary for the new
round's contribution.

## 5. Independent NEW V6 weak family, complete K/W and positive Delta

Use even q>=4, ZERO-BASED O={o_0,...,o_(q-1)},

`M={57,9-10,1-o_0}`, `E empty`,
`Q=(6,0,8,o_1,2,3,4,o_2,...,o_(q-1))`,

and the four actual satellite C5s. The new edge 57 is used. Q is a legal
odd cycle of length q+5, and the full cover has k=5,m=3. I checked the
six core matching degrees at 6,0,8,2,3,4 as 3,3,3,2,1,4. Their missing
counts sum to 20. Since 0 is in Q, satellites have no matching adjacency:
r_sat=30, K contribution zero and actual I degree zero.

The literal release counts at
`6,0,8,o_1,2,3,4,o_2,o_(q-1)` are respectively
`6,2,6,2,2,2,2,8,6`. Every one of the q-4 middle ordinary positions
contributes 12. I checked the weak/weak patterns separately: release 0
uses 6-5 with 8-7; release o_1 uses 8-o_0 with 2-1; release 3 uses
2-1 with 4-o_0. No second pattern exists in those three cases.
Thus actual D=12q-12, and the COMPLETE quantities are

`K=(6q-10)/(q+6)>=1`, `W=(6q-6)/(q+6)>K`,
`beta=1/[2(q+6)]`, `f=1/(12q-12)`.

The original K gate is 5q>=16, so every stated even q>=4 qualifies.
The active V6 root has weak neighbor 0. It sees both endpoints of p=1-o_0
but only endpoint 10 of borrow 9-10. Hence d=4,a=2, all four pool edges
are actual original-selector outputs, and each selected repair edge gains
2/(12q-12). The named receiving target has

`root=6, N={57,1-o_0}`,
`R=(0,8,o_1,2,3,4,o_2,...,o_(q-1),9,10)`.

The selected 9-10 block gives exactly the two old Q directions, yielding
`Delta=4/(12q-12)=1/(3q-3)>0`. Other qualified inverse directions are
retained in the complete H_t, not assigned load zero.

I independently derived the zero positions of the root word as
`{1,3,4,5,q+4}`. Applying j+1,j-2 modulo q+6 gives the distinct unavailable
starts `{1,2,3,4,5,6,q+2,q+5}` for even q>=6. Thus S0=8/(q+6), and

`S0-Delta=(23q-30)/[(q+6)(3q-3)]>0`.

At q=4 the sole merge is q+2=6, giving S0=7/10 and
`S0-Delta=7/10-1/9=53/90>0`. These are analytic all-parameter identities,
not extrapolated finite controls, and S0 is not claimed to be the entire
actual residual.

## 6. Exact new Lean contract approval; execution boundary

The frozen public specification f3be3774... is APPROVED for implementation.
Its generic index and vertex types may be arbitrary. GenericActive uses
root membership in Q and FULL finite D subset of actual matching M, with
Q disjoint from M's endpoint union. RowConflict gives explicit opposite-root
or distinct-intersecting-edge witnesses. GenericRepair is only the necessary
same-physical-root/retained-edge signature, with an independent matching N.
The generic uniqueness statements follow from these structural conditions.

The six concrete kinds, borrowed/retained pairs and all fifteen old-row
conflicts agree exactly with the reviewed graph table. The concrete
certificate and uniqueness theorems must prove their conflicts from the
injective core embedding; callers do not assume those conflicts or column
privacy. Same-root repair conflicts occur only at roots 6 and 9. The
identical retained pairs for T8/T9 do not conflict with this theorem because
their physical roots differ. The specification's SIX public theorems cover
two generic results, two concrete conflict certificates and two concrete
instances, with no graph/flow or compiler claim embedded in the contract.

No enumeration, q sweep, compiler or CI command was run by this reviewer.
No new Lean implementation had been supplied at the time of this report's
initial body. Code semantics, actual execution evidence and the final
integrated manuscript require later exact-hash bindings. No repository
file, old evidence, protected branch, PR or issue was modified here.

## 7. Frozen Lean implementation: independent semantic review

I hash-checked and read the complete new source
`Narayanan48MatchingConflicts.lean`, SHA256
`694037dd45a4348a21d17cb039ad2ef00f03ff971da9d68db7e48fd461e1badc`.
It was compared to the previously approved public specification
`f3be3774ef637fea91bd63d6747cb99ad81a67cd7b56f5c6fd5bd165e16cdc46`.
This section appends to the prior review body without changing it.

**PASS: the implementation's definitions and all SIX public theorem
statements match the approved mathematical contract.** EdgeConflict is
actual distinct finite edges sharing a vertex. RowConflict has exactly the
two opposite-root alternatives and the required-edge intersection alternative.
GenericActive is root membership in Q plus FULL D subset of M. GenericRepair
is a necessary same-physical-root/retained-edge signature, using the separate
receiving matching N. Neither signature is presented as sufficient for a
graph edge, pool membership or a capacity statement.

The generic active proof handles the two root cases by transferring the
required edge into M and contradicting Q's disjointness from M.biUnion id.
Its edge case transfers both actual required edges into M and uses their
shared vertex to contradict distinctness. The generic repair proof first
derives actual root equality from the common v, then applies the receiving
conflict to N's OWN pairwise-disjointness hypothesis. No graph finiteness,
private column label or hidden exclusivity hypothesis is introduced.

The concrete root/borrow/retain table matches all six reviewed types. D is
the finite two-edge collection {B,C}; Active demands both required edges.
The three explicit finite-label edge conflicts are 45/57 at 5, 9-10/79
at 9, and 6-10/0-10 at 10. They are transported through the injective
core map by finite-set image injectivity. Case analysis then supplies the
entire concrete old-row certificate; in particular the U6/V6 versus T8
cases use the BORROWED 9-10/79 conflict. Concrete callers assume no conflict
certificate. The receiving proof derives equal root labels from core
injectivity, leaving precisely the conflicts at roots 6 and 9. T8/T9's
equal retained pair is harmless because their physical roots differ.

The final two uniqueness statements instantiate the generic results with
these PROVED concrete certificates. Their assumptions are exactly the
injective core embedding, the appropriate actual matching and, for Active,
the old-root endpoint-disjointness. Q may therefore be the union of all old
odd-cycle vertices; the statement does not accidentally restrict competing
types to an identical operated cycle. The stronger generic edge-family
interface does not impose or pretend to prove graph adjacency/cardinality.

The imported R47 source was reread at its helper
`matching_edges_equal_of_shared` and its SHA256 remains
`968f19c61369cb4539f9f0f5b887f7c2c26aa22f1ae8ef9bde7df87e7a9b0752`.
That helper is an actual matching-disjointness proof, not a new axiom.
No sorry, admit or custom axiom appears in the new source.

I also inspected, without rerunning, the implementer's retained attempt2
execution record and direct outputs. The copied source has the same
694037dd... hash. The checker hash is
`35620e21c7a38e7f00390aa27613a5835bede5b3f0924a5e4e3446e0725abaf5`;
`attempt2/execution.json` is
`1173cdb134638fbb28c9c48d707ce5de2621d53da6310ba547e31b2669a51651`;
the direct `check_axioms.stdout.txt` is
`7358390eb85f95cdcfb0f0b8d7e80f6e5ef020bc1c2155dc78cf9711e37a4bd1`.
The record identifies actual compile and separate import/check commands,
the dependency path, timestamps and exit status zero. Compile stdout/stderr
and checker stderr are empty. The retained checker output prints the
actual definitions/types, and all six axiom lists contain only propext,
Classical.choice and Quot.sound. These are inspected implementation logs,
NOT compiler execution by this reviewer and NOT research-branch CI.

The approved formalization remains matching-signature uniqueness only.
Full graph geometry, inactive-pool safety, literal I legality/counts,
K/W, restoration instantiation and complete common-column capacity remain
analytical claims with the separately stated proofs. Final integrated
manuscript and independent execution/CI claims still require their own
accurate status and input-hash binding.

## 8. Additional NEW C7 p=57 family: independent analytic check

This input was supplied by root as an additional proposed §13.4, after
the earlier draft review. Its exact data are recorded here so the review
does not depend on an informal reference. For every even q>=4, use
O={o_1,...,o_q}, four actual satellite C5s, E empty, and

`M={01,34,9-10,57}`,
`Q=(2,o_1,6,o_2,8,o_3,...,o_q)`.

**PASS for the stated actual nonempty family and its complete K/W.**
The three core vertices of Q are 2,6,8; all other core vertices are in
the four matching pairs. Every Q edge is actual, including its closing
ordinary-to-2 edge. Thus L=q+3, m=4, k=5, and the full q+31 vertices
are covered exactly once. The construction genuinely uses the new 57.

The matched neighborhoods of 2,6,8 are respectively {1,3}, {0,5,10},
{0,5,7}; all ordinary Q vertices see the eight matching endpoints.
Hence r=6+5+5=16. A satellite sees only its single bridge to matched
vertex 0, so r_sat=39. Its original positive-part K term and its actual
I degree are separately zero.

I checked the actual release positions: 2,6,8 each have two ordinary
neighbors and contribute 16 directed outputs. At o_1, the neighbors 2,6
have exactly one cross pattern, through matching pair 01, contributing
2. At o_2, the neighbors 6,8 have exactly one cross pattern, through
pair 57, contributing 2. The positions o_3 and o_q contribute 6 and 4;
the q-4 remaining ordinary positions contribute 16 each. These positions
are distinct even at q=4. Therefore

`D=3*16+2+2+6+4+16(q-4)=16q-2`.

With A=(q+4)/[2(q+3)] and beta=1/[2(q+4)], the COMPLETE quantities are

`K=(8q-8)/(q+4)>=1`, `W=(8q-1)/(q+4)>K`,
`f=1/(16q-2)`.

The original K gate reduces to 7q>=12 and is satisfied throughout the
stated q>=4 domain. W-K=7/(q+4); literal D has not been replaced by
the weaker degree lower bound 16q-16. No extra odd channel is omitted.

Among the selected internal C7 roots, 1 and 3 are already matched;
root 2 has matching {01,34,9-10} and extra pair 57. Since 9-10 is the
only J closure edge in this M, this is the unique selected C7 type.
Both cyclic neighbors of 2 are ordinary. Borrowing 57 therefore produces
four actual U_D pool outputs, each with a complete residual even tour
on O plus {5,6,7,8}. This retains the CURRENT triangle-with-pendant
residual graph and does not replace it by the obsolete P4.

Borrowing 9-10 instead produces four actual legal repair outputs with
matching {01,34,57}. Root plus all matching endpoints reconstructs
A union {5,7}; within this set vertex 0 has degree one and 4,5,7 form
a triangle. Thus it is not an original induced C7 support. Matching
size excludes C5 pools as well. The exits are outside all original
R25 pools, with complete covers and directions.

This is an unbounded nonemptiness and current-normalization witness for
the NEW p=57 C7 case. The whole incoming pool load H has NOT been
computed for this family, so no positive-withdrawal or positive-increment
claim is approved for it. No enumeration or new compiler/CI execution
was used for this additional check. Final manuscript binding must include
the exact integrated statement when supplied.

## 9. Final integrated manuscript binding and execution-claim review

I hash-checked, read the complete integrated manuscript (including a
separate complete read of §§10–13), and rechecked its unchanged hash:

`research/NARAYANAN_01_ROUND48.md`

SHA256 `4a2cff7f342c5178bff925f099525848c889e5110b891f559af8c29aab0a1f5b`.

**PASS for this exact publication candidate.** No omitted mathematical
hypothesis, changed numerical claim, incorrect reference to a prior result,
or inflated formalization scope was found in the integration. This binding
appends to the previous report without changing any earlier review body.

Sections 1–9 retain the approved strict checkpoint: exact seven-core-support
classification, original selector and all actual covers, supplied shared-row
K/W, cross-pool obstruction and six-type structure. The §8 forward reference
now points to the completed common proof rather than suggesting that the
checkpoint alone proved it. The introduction preserves the main arbitrary-G
inequality as OPEN and states the exact auxiliary source union.

Sections 10–12 correctly integrate the C5 row restoration and single physical
column ledger. The reusable criterion explicitly chooses two DISTINCT
half-weight roots in each ACTUAL group and requires every relevant pool,
inactive root, retained cover and direction in the stated source union to
be included. It does not infer an arbitrary-graph support classification.
All original K gates, whole W values and unchanged qualified inverse
directions remain in the proof.

Section 13 integrates the CURRENT C7 argument, including the new 57 pair,
all matching classes, the shared shift budget, and complete normalization.
The added §13.4 exactly matches the independently checked unbounded family
in §8 of this report. Its explicit statement that complete pool H has not
been evaluated prevents an unsupported positive-C7-withdrawal conclusion.
The invariant separating C5 matching-size-three rows from C7 size-four
rows and their target layers is retained when combining the full union.

Section 14 presents the NEW V five-circle necessity result without treating
the previously known T/U application as new coverage. Section 15 exactly
retains the independently checked V6 weak family, current K/W, positive
Delta, all zero positions, the q=4 merge, and the distinction between S0
and the entire residual. No finite-control value is used to prove an
all-q assertion.

I inspected the separate empirical execution evidence to check §16's
attribution and transcription, without rerunning its controls. The frozen
finite report `fresh_control/FRESH_VERIFICATION.md` has SHA256
`86271ad306e3309ef746fda5a9b37ea0816bcb36b66ae4a8dc5a1cebf9f43d2e`.
Its q=2 counts agree with the manuscript: 228 actual residual covers,
3648 groups and 7296 directed rows, including the 36 changed U_D C6
covers and all two-C4 covers. These are explicitly reported empirical
counts, not additional enumeration by this reviewer.

The q=6 shared-row result agrees with the analytical K=5/3, W=5/2 and
D=60. The q=4 full inverse table retains the two unchanged qualified
9-14 directions and excludes the 08 directions by K=4/5 despite W=7/5.
The reported H=35/306, S0=7/10, SK=1/10, SW=131/1530 sum to one;
adding Delta=1/9 gives 23/102, with remaining capacity 79/102. This is
correctly labelled one named receiving column. It is not promoted to a
universal numerical certificate.

The actual portable reproduction receipt, SHA256
`6afd1c0041fc741afd66584b30d12336ca902a5f505f9b7e9fb9bb482cf73a81`,
records the archived public script, the same three named inputs, exit 0,
and byte equality for the three summaries plus seven compressed ledgers.
The manuscript correctly excludes path-dependent metadata from its identity
claim. I inspected the lossless archive mapping and its serializer; the
recoverable original-summary and aggregate hashes are explicitly recorded.
This was evidence inspection, not another numerical run by this reviewer.

For §17, I inspected `local_validation/execution.json`, SHA256
`f044e3fd6c685913283a654a8db00c4d367621edf12be5a79d60637fd8be0019`,
and the retained build/axiom outputs. The record contains the claimed six
build targets and thirteen command stages, all return code zero. The
axiom outputs cover 11+12+1+1+3+6=34 declarations; their closures contain
only the permitted standard axioms. The new source remains the separately
semantically approved 694037dd... artifact, with unchanged prior source
hashes in the execution record.

The separate fresh Lean report has SHA256
`01925229398bade5b7f72a2a261c0e77ede379d3cc35386e59d2faccb2d85969`;
its actual execution receipt has SHA256
`eea27ea07e5452ba1bf4418fff5a3292459c1a8654ab076bf749feaddce05f55`.
I inspected these records and actual dependency/axiom output. They record
fresh R47/R48 objects, removal of the repository project-object path,
successful compilation of the separate public-interface wrapper and both
--deps calls. The direct dependency output names the verifier's OWN R47
and R48 objects. The six new closures are exactly the standard three
axioms; the four advisory warnings belong to the independent wrapper and
are explicitly preserved. The new source's compile outputs are empty.

The manuscript accurately separates implementer execution, root's local
validation, fresh independent execution and remote CI. It makes no advance
remote-CI success claim; actual CI statuses and tested commit hashes belong
in the evidence index. I have not personally run any of these compilers,
controls or CI jobs, and this integration review does not certify a future
CI run. Only the matching predicates and uniqueness implications are newly
formalized; geometry, selectors, I legality, K/W and the common table remain
analytical. The full auxiliary theorem and main conjecture are not claimed
as Lean theorems.

Section 18 preserves the actual failed local routes and states the next
unclosed general obligation without fabricating a deficient cut. The direct
issue refresh and preserved old evidence agree with this review's earlier
findings. No repository, issue, branch, PR or frozen evidence was edited
by this reviewer during the final integration check.
