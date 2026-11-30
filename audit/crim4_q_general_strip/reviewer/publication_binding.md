# Independent publication binding — L/R/C3/A continuation

**Verdict: APPROVE the exact publication candidates and the HANDOFF
template transformation specified below. P0: 0; P1: 0; P2: 0.**

This is a byte, edit-scope, and current-summary review following the
already frozen mathematical approval. No mathematical checker was
rerun. The mathematical report, checker, and observations were not
modified.

## Exact proof binding

Candidate root: `/workspace/scratch/261f044369bd/q_v6_final`.
Fixed old-input commit: `51e8d15167099ac50de40762d6ab717c0592960a`.

Both supplied binding artifacts were hash-verified before reading:

| Artifact under `audit/crim4_q_general_strip/` | SHA-256 |
|---|---|
| `proof_bindings.json` | `e3afe9276e6774a9bd6c6a99d4dc75d42d34f61e1f546b88eb92345f8c3d71b9` |
| `proof_status_link_changes.diff` | `591f3f02dcb0a1d905e5aa517f47755d259257b410a3adbed27f842683e2b295` |

Every frozen and published file matches the corresponding manifest
hash. Independently regenerating the four unified diffs from those
actual bytes, in manifest order, produces **exactly** the supplied
diff bytes. Inspection confirms that all changes concern status,
audit links, archival source links, or descriptions of the review
status. No theorem, equation, move table, domain, induction argument,
dependency order, or fixed source hash changes.

| Proof | Approved frozen author SHA-256 | Final proof SHA-256 |
|---|---|---|
| L/V — `CRIM4_Q_R_ZERO_THREE_REPLACEMENT.md` | `66ca70e33b3f8827f0c1a1bd68ac12c246e71de670360a294f78ce3744b2b36b` | `70c8fbd0f7a296c3c20ee7ba1cf8679aa97422a605ecbbbf183aba62184240b3` |
| R — `CRIM4_Q_R_GENERAL_STRIP.md` | `c72cee21773b4e985ebb0dda19e3b12c5d081607a9ef3f2a6fe6faf21d43c8eb` | `f99d5f495c2caeabb1286240c2de53b8ba46ddedce1ec78a160569fed763c783` |
| C3 — `CRIM4_Q_A_ZERO_THREE_REPLACEMENT.md` | `17188c28dc388f320249b8ab850ddef6279e0afbafc788582a5f6a8093ee41d8` | `ab40db699348c8ecad728ca0ba167e5d596d0efdda65d026a9c7f3caf5675a5e` |
| A — `CRIM4_Q_FOUR_LEFT_GENERAL_STRIP.md` | `64e67336cd400a1a92a5cc72fe11aa547d2c510b3412484b1dec62429db469b5` | `d0c553a923e3466f9f2ff8987bc26fadd291eccaccafa7e382d941358adae412` |

## Current-summary scope

The three candidate summary files were hash-verified before reading
and diffed against their exact old-commit blobs:

| File under `research/` | Approved final SHA-256 |
|---|---|
| `CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md` | `95923c94eec4b12ee0b6699c8e36f939c32d91bf173b136dc2b846e79d1343e6` |
| `CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md` | `558c8684ffed6680dd48b824006002e3f99f4bb2c21e18860f050b4d537db89b` |
| `CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md` | `07f0ed969fbc75457a4ea44dc3964b72581dc0365be6f03bae5f8aab3fd24013` |

The updates accurately state the new theorem for odd d>=5 and even
n>=6, and the union with fixed n=2/n=4 for positive even n. They
preserve R M/E at even c>=4, new A M/E at even c>=6, the separate
fixed E_4(0) input, and the absence of any E_4(p>0) assertion. The
five-left-one consequence is an exclusion from SG 2, not an exact
Q value. No larger-n d=3 conclusion is introduced.

The v=4 ledger receives only its two-line later-scope pointer; its
accepted eighteen-child content is unchanged. The Q note marks the
v=4 section historical and appends the new current Section 18.

The selected next parent X5(6,0) retains its existing SG-1 witness
gap. The old Q Section 7.2 does contain the cited exact zero-option
lemma; the old later summaries explicitly retain the v=0 one-witness
gap. The updates publish no new seven-child exclusions, no value
for X4(6,0), and no equivalence reducing the whole parent problem
to that unproved candidate. General Q and staircase conclusions
remain open.

## HANDOFF template and permitted final substitution

Approved template:
`/workspace/scratch/261f044369bd/q_v6_handoff_template.md`.

SHA-256:
`c19e7ebda11c0696fedb7556093c20455d40b6ef5473845f05e48862225540cf`.

It contains exactly two occurrences of `__MATH_SHA__` and one of
`__MATH_SHORT__`; no other placeholder type occurs. Approval permits
only replacing the former with the actual mathematical commit SHA
and the latter with its corresponding abbreviated prefix. The final
HANDOFF must equal that literal substitution of this frozen template;
no other byte change is covered by this binding. A concrete final
commit identifier is not invented or certified here.

The whole historical tail beginning at the first separator is
byte-identical to the old-commit HANDOFF: 17,011 bytes, SHA-256
`f748cf4979765bead6ec1fc00f7422e2646337634249452a5eabaacc67f70067`.
The historical snapshot block named by the template is also verified
against its stated SHA-256:
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.

The new current HANDOFF agrees with the reviewed domains, dependency
order, next-parent limitation, and current summary pointers. This
binding pass does not independently re-query external PR, mail, or
main-ref status, and does not replace the separate fresh Verifier
report or final audit-index assembly to which the candidate links.

## Frozen mathematical evidence remains unchanged

Recomputed hashes at the end of this binding pass:

| Artifact | SHA-256 |
|---|---|
| `REVIEW_COMBINED.md` | `1f0c36d5ed2a7580689b8b71124ccd12c0d1d1d28302ce3463179695ed54c539` |
| `review_v6.py` | `450426e93327776b6f028b6ac9e0800a699dd4ce0a9887df056d25cb2c4217dc` |
| `observations.json` | `24b84fecd06a61f19fe0ceb3d8143ef0fcc6b07893933489623c7939962af302` |

Actual mechanical binding observations: **8/8 proof-file hashes
match; regenerated diff byte-identical; 3/3 summary hashes match;
HANDOFF template hash matches; historical tails identical; specified
historical snapshot hash matches; 3/3 mathematical evidence hashes
unchanged.** These are byte and scope checks only, not a new
mathematical execution or a new theorem approval cycle.
