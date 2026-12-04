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

## Remote execution boundary at full-proof submission

The new research-only R55 workflow pins the exact production hash and
runs the same fresh eight-module verifier, four independent controls,
legacy notation lint and the new conservative issue-repair checks.
Its actual remote run is pending publication at this stage. A later
evidence seal will record the exact published SHA, run, jobs and logs.
