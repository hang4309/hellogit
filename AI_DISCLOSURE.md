# AI disclosure and verification boundaries

This research used ChatGPT with separate AI-agent instances for source triage,
mathematical derivation, Lean implementation, literature searches, exact
computations, adversarial review, and evidence verification.
The coordinating agent integrated the proof. Independent agents reviewed frozen
artifacts and inspected CI evidence; a fresh context-free statement check was
also used. All reviewers were AI systems, not human referees.

## Change from the initial archive

The original 28 November research archive had no compiled Lean proof.
The subsequent 29 November continuation produced a complete formalization
and ran it on a GitHub-hosted Linux runner.

At commit `45d4267cf037dbed18a3b62f72c5bdcc9b6f708f`,
[run 46170355328](https://github.com/hang4309/hellogit/actions/runs/46170355328)
successfully built Main.lean, compiled the separate Audit.lean source-alignment
examples, and audited the final declarations' axioms.
The exact successful source hash and environment are recorded in FORMALIZATION.md.
Earlier failed attempts are retained as failures.

The proof uses standard Lean/Mathlib foundations and no placeholders, custom
axioms, or native-evaluation oracle. The finite residue certificate is checked
by the kernel. Independent finite searches are supplementary evidence and are
not used to infer the infinite theorem.

## Limits

Formal verification checks the encoded statement; source alignment received
separate AI review. Shared model errors in interpretation remain a reason for
human inspection. Formal correctness does not establish novelty. The bounded
literature audit is not comprehensive and no worldwide priority claim is made.

No institutional affiliation, academic credential, human referee report,
journal acceptance of this work, or endorsement by the source authors is
invented. No external correspondence was sent in this continuation.
