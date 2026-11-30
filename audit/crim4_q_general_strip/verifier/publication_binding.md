# Final publication binding — independent Verifier

**Verdict: PASS for the exact publication proof bytes, mathematical summaries, current relative links, and HANDOFF template bound below.** This is a separate binding after the mathematical verification froze. No mathematical checker or old test was rerun during this binding.

## Frozen mathematical evidence

The independent mathematical command exited 0 and reported PASS: 425 symbolic obligations, 18 fixed Git source blobs, nine rejected invalid controls, and no P0/P1/P2 mathematical findings. Its source object checkpoint is `51e8d15167099ac50de40762d6ab717c0592960a`. The three mathematical artifacts remain byte-for-byte frozen:

| Artifact | SHA-256 |
|---|---|
| `check_v6.py` | `c8f41803ada3c5e810bc7ba0da25827c9591dd8eb531aaf01e1b8bf9ee9d03a4` |
| `report.md` | `cea1095f20a8731ab5167320a5c76360d1702a30ad2f955735b6fa4fa2163208` |
| `result.json` | `7c15f6595eda148973eb704ee3536d080b578270494c7a3f2957b503fe9d226b` |

Actual command executed before the binding:

```sh
python /workspace/scratch/261f044369bd/v6_fresh_verifier/check_v6.py --repo /workspace/scratch/261f044369bd/open-math-research --proof-l /workspace/scratch/261f044369bd/q_v6_l_replacement_draft.md --proof-r /workspace/scratch/261f044369bd/v6_r_strip_author/CRIM4_Q_R_GENERAL_STRIP.md --proof-c3 /workspace/scratch/261f044369bd/v6_a_merge_author/CRIM4_Q_A_ZERO_THREE_REPLACEMENT.md --proof-a /workspace/scratch/261f044369bd/q_v6_a_strip_draft.md --out /workspace/scratch/261f044369bd/v6_fresh_verifier
```

Observed mathematical stdout fields were `verdict=PASS`, `fixed_git_sources=18`, `symbolic_obligations_total=425`, `rejected_invalid_controls=9`, and the checker hash above. This is an actual execution record; reproduction can use any explicit equivalent paths, including the archived frozen drafts.

## Frozen-to-published proof mapping

All eight file hashes below were recomputed. Each frozen hash equals the corresponding independently verified mathematical input.

| Proof | Frozen SHA-256 | Published SHA-256 |
|---|---|---|
| L | `66ca70e33b3f8827f0c1a1bd68ac12c246e71de670360a294f78ce3744b2b36b` | `70c8fbd0f7a296c3c20ee7ba1cf8679aa97422a605ecbbbf183aba62184240b3` |
| R | `c72cee21773b4e985ebb0dda19e3b12c5d081607a9ef3f2a6fe6faf21d43c8eb` | `f99d5f495c2caeabb1286240c2de53b8ba46ddedce1ec78a160569fed763c783` |
| C3 | `17188c28dc388f320249b8ab850ddef6279e0afbafc788582a5f6a8093ee41d8` | `ab40db699348c8ecad728ca0ba167e5d596d0efdda65d026a9c7f3caf5675a5e` |
| A | `64e67336cd400a1a92a5cc72fe11aa547d2c510b3412484b1dec62429db469b5` | `d0c553a923e3466f9f2ff8987bc26fadd291eccaccafa7e382d941358adae412` |

The binding manifest `audit/crim4_q_general_strip/proof_bindings.json` has SHA-256 `e3afe9276e6774a9bd6c6a99d4dc75d42d34f61e1f546b88eb92345f8c3d71b9`. The supplied `proof_status_link_changes.diff` has SHA-256 `591f3f02dcb0a1d905e5aa517f47755d259257b410a3adbed27f842683e2b295`. Regenerating every unified diff from the actual frozen/published bytes, in manifest order, gives exactly that diff byte-for-byte.

Every changed hunk was inspected. Changes update draft/review status, replace temporary author locations with repository-relative links, and describe the separate audit provenance. No mathematical statement, parameter domain, move/reply table, DFA identity, induction, or fixed-source hash changed.

## Summary and scope binding

The following summary candidate hashes match the supplied handoff values:

| Candidate | SHA-256 |
|---|---|
| `research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md` | `95923c94eec4b12ee0b6699c8e36f939c32d91bf173b136dc2b846e79d1343e6` |
| `research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md` | `558c8684ffed6680dd48b824006002e3f99f4bb2c21e18860f050b4d537db89b` |
| `research/CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md` | `07f0ed969fbc75457a4ea44dc3964b72581dc0365be6f03bae5f8aab3fd24013` |

Their diffs from the fixed checkpoint were inspected. They accurately distinguish new even n>=6 from reused n=2/n=4, preserve odd d>=5 for the general strip, preserve R M/E at even c>=4 versus new A M/E at even c>=6, keep E_4(0) separate from unproved E_4(p>0), and use the correct J s=0,p>0 reply through d+1. The displayed v=6 replies and positive-even Q(5,n) exclusion agree with the approved proof. The old v=4 ledger changes only by its later-scope pointer. No old v=4 mathematics was rechecked.

The next-parent statements correctly retain the v=0 SG-1 gap and do not assert that X4(6,0)=1 is necessary. The fixed Q Section 7.2 zero-option theorem and Section 7.3 distinction between the parent mex condition and the sufficient central witness were read to check this scope statement; no new proof about X5(6,0) was attempted.

All 37 distinct relative link targets in the four published proofs and three current summaries exist in the candidate tree or at the fixed Git checkpoint. The newly assembled audit index resolves the sole formerly missing target. Its existence was checked; its contents and sibling review reports were not read.

## HANDOFF template

The inspected template has SHA-256 `c19e7ebda11c0696fedb7556093c20455d40b6ef5473845f05e48862225540cf`. Its mathematical summary agrees with the approved scope. Its historical tail is exactly the fixed tail: 17,004 bytes, SHA-256 `a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.

The template contains exactly two `__MATH_SHA__` tokens and one `__MATH_SHORT__` token. Later publication may replace only those tokens with the actual mathematical commit SHA and its short form. This binds the template and permitted transformation; no future commit identifier is certified here.

External GitHub, Gmail, PR status, and main-ref observations in the HANDOFF are outside this Verifier's task and were not independently checked. No external account or outgoing action was used. Those observational claims remain the publishing agent's responsibility.

## Actual binding output

The independent binding command recomputed SHA-256 hashes, regenerated diffs with standard-library `difflib`, checked current file-link existence, compared the historical tail bytes, and verified placeholder counts. It printed:

```json
{
  "publication_binding": "PASS",
  "mathematical_artifacts_unchanged": 3,
  "frozen_proof_hashes_matched": 4,
  "published_proof_hashes_matched": 4,
  "exact_diff_match": true,
  "summary_hashes_matched": 3,
  "relative_link_targets": 37,
  "missing_relative_link_targets": [],
  "handoff_history_bytes": 17004,
  "handoff_history_sha256": "a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45",
  "handoff_placeholders": {
    "__MATH_SHA__": 2,
    "__MATH_SHORT__": 1
  },
  "math_rerun": false
}
```

No changes to the repository or the three frozen mathematical artifacts were made by this Verifier.
