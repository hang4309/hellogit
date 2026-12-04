# R55 execution and publication attribution

## Initial exact state

The research ref and independent Git fetch both returned
805145cf9ff3cce775c50da097c60a4ea063ccda. Its tree was
d0268250d72eda9ff9d4b22aeea13a5a15405824. The existing local checkout
had an unpublished local commit with that identical tree; a fresh local
clone was switched to the actual fetched commit before R55 work.
No reset or force push occurred. The fetch's old local remote-tracking
pointer update is not a remote history rewrite.

R54 run 47376656371 and all eleven push workflows at the exact initial
SHA were read as completed/success. Their evidence is retained in
`intake/`; they do not certify any new R55 implementation. The PR #5
metadata read was Draft, open and unmerged on its unchanged CRIM branch.

## First strict checkpoint actually published

Published remote commit:
4fe7f12de664dc15ae1422a310712b347c5bb684.
Parent: 805145cf9ff3cce775c50da097c60a4ea063ccda.
Exact tree: 1a04fdaf7d9e657dd9ba3a446a9e7e9ab35983c7.

This contains the first strict two-ordinary-C4 short restoration lemma,
the independent root review/control, full 72-slot ledgers, updated
HANDOFF and the explicit still-unclosed long obligation at that stage.
It was uploaded BEFORE the full source-union proof and Lean implementation.

The local checkpoint commit a8d9336 has this same tree but different
commit metadata from the API-created remote commit. Ordinary git push
could not authenticate in this environment, made no remote change, and
was replaced by the authorized GitHub Git-data API. The new remote tree
was checked against the exact local tree, and the research ref advanced
with force=false and an expected-parent lease. API readback and independent
Git fetch then agreed on the remote SHA. All later local work starts from
that fetched remote commit, not the abandoned local commit metadata.

All eleven inherited workflows at 4fe7f12 subsequently completed with
success; their actual IDs are in `intake/checkpoint_all_ci_success.json`.
No R55 Lean module was present in that published tree, so those successes
are not described as R55 formal verification.

## Mathematical and document verification

The independent mathematical reviewer approved exact hashes of both
components, the full union, two-positive-channel witness, public formal
specification and the next remaining profile. Its independently authored
fixed-core and named controls passed. The root replay driver then actually
ran all four scripts in a new fixture, with all eight pinned inputs,
and independently compared the complete JSON and stdout. All four result
byte hashes also match. Those execution sources were uncommitted at
execution HEAD 4fe7f12: receipts attribute them by source digest and do
not misattribute them to that earlier published tree.

The independent document verifier rechecked all 53 reported positions,
three additional current-document corrections, exact space-only diffs
and immutable R48 bytes. It executed 13 public tests and 17 independent
direct/selected-file controls, with 93 recorded observed assertions.
The repair author's initial incorrect test fixtures and their failed
output remain in their original attempt. There were no independent
document-verification failures.

## Formal freeze before production

Approved PUBLIC_SPEC SHA256:
7b29a95ede01584c9a367887f8e2c53aa1aa46abb2f1f8c33e8078b2dd597fb0.
Independent freeze receipt SHA256:
5c45ef4d6f2cbf303ed5b2cb4186aed345d366ac1652507898e735b1b9245a73.
FrozenContract SHA256:
11d8bab8cc06587fea592e2cb64351b5ae3b3501f68d76e4336e77269a125794.

At the freeze, no Narayanan55 production module existed. The mathematical
specification was approved independently; the verifier froze twelve new
and seven reused independent definition bodies, nineteen rfl checks, nine
complete typed wrappers, seventy-five type/axiom prints and thirty-eight
definition-body prints. The actual pre-freeze type syntax and inherited
definition checks passed. Those syntax checks are not a proof of the new
nine theorems. The implementation began only after the freeze was recorded.

## Completed production and actual independent verification

Production Narayanan55TwoShort.lean SHA256:
7efc67d22f82310f6c034a7470dd64293f5bb16a31abc6bc7e153a8c0568bbbe.
The implementation-author compile and nine-theorem axiom self-check
actually returned zero. Ten development/self-test attempts, including
five failed attempts, and the scalar helper's separate success remain
in `lean_implementation/`. They are explicitly author self-tests.

The independent verifier executed the unchanged preimplementation
runner on 2026-12-04 from 18:07:31 to 18:08:08 UTC. It started with an
empty project-object directory, excluded all prior project build paths,
checked all nine external dependency revisions and compiled all eight
source snapshots. Every compile returned zero. Nineteen rfl checks,
nine complete typed wrappers, seventy-five type/axiom closures and
thirty-eight definition-body prints passed. The only reported axioms
are propext, Classical.choice and Quot.sound.

The actual before/after HEAD was 4fe7f12de664dc15ae1422a310712b347c5bb684.
The new production and two independent harness modules were not in that
commit. The receipt's explicit HEAD-blob comparisons identify those
working-tree-only inputs and their actual hashes; this is not evidence
that the earlier checkpoint or its old CI verified R55 contracts.

Independent execution receipt SHA256:
66106c03d23e0426ba9ddddb6bdd27df665b560505a65a3c7994807f5d2da424.
Independent axiom-audit SHA256:
230eee388704ba2fa4a9565dc8f3408a1abbd0fc297713b13714146cab731046.
The complete execution is in `formal_contract/verification_runs/attempt01/`.
No frozen contract, independent checker or production file was changed
to make this execution pass. No formal graph-level claim or main
conjecture proof is made.

## Full proof publication and the first actual remote execution

Full mathematical proof, production Lean and all frozen contracts were
published as 2fa296ab8ae478be688e4c6cc256fca1aebe87d0, with parent
4fe7f12de664dc15ae1422a310712b347c5bb684 and exact tree
4576b924f133e4eb070f20defb4870a937a3817e. API ref/commit reads and an
independent Git fetch agree. The local same-tree commit was 0ceeb59;
the Git-data publication advanced only the research ref with force=false
and an expected-parent lease. `publication/full_proof_readback.json`
preserves the actual responses.

The new R55 run 47395558694, job 145260037141, actually succeeded.
Its independently downloaded artifact has SHA256
db116078c17b841659a6bc4718d555de94032950c517b32f1770b4b4b282e55e.
The independent audit checked all source snapshots and command output
hashes, all eight actual compile results, nine dependency pins, nineteen
rfl checks, nine complete wrappers, seventy-five type/axiom closures,
thirty-eight body prints and all four controls. All eight source-to-HEAD
comparisons are true and before/after HEAD is that exact published SHA.
The checker was independently rerun against the downloaded actual
compiler output. The full job also passed the old notation lint, exact
53+3 issue gate, thirteen tests and selected prose checks. The original
remote audit records 109 successful assertions.

The exact full-proof revision nevertheless had only eleven of twelve
workflows succeed. R54 run 47395558385, job 145260037080, failed at its
frozen-input check before compilation. Its downloaded artifact confirms
the only mismatch was lakefile.lean: R54 pins the whole Lake file, and
the newly added R55 library line changed it. No R54 mathematical source
or frozen evidence was modified. The full failed log, ZIP and receipt
remain sealed separately; the successful new R55 run does not erase it.

## Forward compatibility correction

The correction is published as 91ca0f4862ae32de2b759689fcfb43e82996e61e,
parent 2fa296ab8ae478be688e4c6cc256fca1aebe87d0, tree
3857cf871c7790be432fcf0ce3cb427c39e7e4e4. API and independent Git
readback agree; publication again uses force=false and an expected-parent
lease. No history was rewritten.

Only two configuration lines change: restore the Lake file to its exact
R54 frozen bytes and prepare dependencies using the existing R54 target.
The unchanged R55 verifier still directly compiles every one of the eight
sources, including the new production module and complete frozen harness.
It does not need a registered Lake library for that direct compilation.
Production, public specification, frozen checks and every mathematical
source are unchanged. No R54 runner, workflow or exception was edited.

The initial independent configuration review missed this cross-workflow
frozen-input dependency. Its original report is retained; the separate
V2 review explicitly acknowledges the miss and approves the exact minimal
correction. The earlier successful local R55 independent execution already
used the exact restored Lake file. The compatible revision's new remote
R55 run is 47397304941 and R54 run is 47397304892. Both ACTUALLY completed
successfully, as did all twelve push workflows and their complete jobs
at this exact revision. The root independently read their actual
head_sha, branch, run attempt and completed conclusions; those reads are
under `publication/compatible_platform_readback.json`.

The independent remote reviewer downloaded both new ZIPs and matched
their actual byte digests to the GitHub artifact metadata. R55 again
passed 109 recorded assertions: all eight actual source compilations,
nine dependency pins, nineteen rfl checks, nine complete wrappers,
seventy-five type/axiom closures, thirty-eight body prints, all source
snapshots equal to HEAD, stable HEAD, all command/output hashes and
four independent controls. Its complete job passed the original lint,
exact issue gate, thirteen regression tests and selected prose gate.

The corrected R54 artifact passed 81 independently observed assertions:
the original seven sources really compiled, all nine complete contracts,
sixty types/axiom closures and twenty-eight body prints passed, all
original frozen inputs including the Lake file match, all nine dependency
pins match, and all four original controls reproduce their complete
canonical stdout. Its HEAD is stable at the same exact compatible SHA.
The compatibility defect is resolved by this new actual execution; the
old failed run and its separate evidence seal remain unchanged.

## Final evidence seal boundary

The final evidence commit adds these actual remote records and updates
the R55 status/HANDOFF. It does not change any mathematical source,
production Lean, frozen contract, checker, workflow or Lake configuration
relative to the successfully verified compatible revision. The seal's
own SHA and final branch readback are reported after publication rather
than fabricated inside a self-referential source file.

The final issue refresh at 2026-12-05 02:28 UTC+8 found all complete
issue/comment objects and the entire repository issue/PR inventory
unchanged. main, CRIM and Draft PR #5 remain at their original exact
state. No issue message, reply or closure was made.
