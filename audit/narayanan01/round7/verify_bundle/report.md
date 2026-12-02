# Round 7 publication verification

## Verdict

**PASS for the frozen round-7 publication inputs. No blocking publication defect found.** All three specified public checker commands were actually executed once; each returned 0, produced empty stderr, and reproduced its frozen reviewer stdout byte for byte. Protected repository bytes and modes, the exact target section, Lean source hash, historical HANDOFF tail, and current local links passed the checks below.

This is a fresh-context, same-model internal publication check by a verifier who did not author the manuscripts or their mathematical reviews. It is not another mathematical review, external certification, an originality judgment, Lean verification, or evidence that the unrestricted conjecture is solved. The mathematical scope below is taken from the actual frozen review reports. No additional mathematical tests were introduced.

## Frozen intake and repository protection

Before reading release content, the verifier checked `REVIEW_INPUT_SHA256SUMS.txt` against the supplied SHA256:

`963bc310bc8f6ab7308cfa7ef9bb83429891a6231f854045f8c3cf565650b21e`

All **29 entries** matched. The three reviewer-directory manifests also matched their checker, report, and stdout files. The final input-manifest check after execution still matched, guarding against changes during reproduction.

The baseline commit is `5f9b536e552348c1f17a76c5ef75c8cc7a8edfaa`; HEAD still equaled that baseline at this prepublication check. Of **256 parent-tracked files**, only `HANDOFF.md` and `research/NARAYANAN_01_STATUS.md` had changed. The other **254 files retained exact bytes and Git file modes in the worktree, index and HEAD**. The two editable documents also retained their modes. All 18 new release-candidate paths were the three specified new manuscripts or paths below `audit/narayanan01/round7/`. No protected file was restored, removed or edited by this verifier.

The public verifier allows a later publication HEAD when the baseline remains an ancestor. It continues comparing protected contents and modes with the fixed baseline; it does not require publication to leave HEAD at the parent commit. Ignored runtime caches are outside the release-candidate check unless staged.

| Protected item | Actual result |
|---|---|
| STATUS section `## 1. Exact fixed target` | Byte-identical to parent; SHA256 `9811081f9a210cc6b37fc58f57c14f67929c889a4eeeab9291965e91c5990581` |
| `Narayanan01.lean` | SHA256 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9` |
| Final HANDOFF tail beginning `## Current live state` | Exactly 16619 bytes, equal to the parent's tail |
| Historical tail SHA256 | `1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4` |

## Actual public-command reproduction

The commands were run from the repository root exactly as listed in the round-7 README. The actual command arguments, stdout, stderr and exit codes are archived in this directory as `joint.*`, `contract.*` and `nested.*`. These are captured execution files, not reconstructed transcripts.

| Reviewer command | Exit | stderr | stdout compared with reviewer log | stdout SHA256 |
|---|---:|---:|---|---|
| `review_joint/check.py` | 0 | 0 bytes | Exact match | `4d2f888cca3b07b9e8a0b142c2d294e25aaf38f4c66cbb3d214dd6f0df204d9d` |
| `review_contract/check.py` | 0 | 0 bytes | Exact match | `a4ac657237cfb826d40c6001c79982ee8326b9fa71975ec918da07739356f127` |
| `review_nested/check.py` | 0 | 0 bytes | Exact match | `5b6e18a6cbf4c26cd714248c23d691efd9cc999d70e3912b84e82b0a0f2a726a` |

The verifier itself exited 0 with empty stderr. Its captured summary is `verification.stdout.txt`; machine-readable details are in `results.json`. Successful output contains no scratch-directory paths or timings. No successful diagnostic was repeated.

Public verifier command after this directory is installed, using an output directory outside the checkout:

```bash
python3 audit/narayanan01/round7/verify_bundle/verify_bundle.py \
  --repository-root . \
  --output-dir /tmp/narayanan-round7-publication
```

The script verifies the supplied input-manifest hash before interpreting release contents and before invoking the three existing checkers. It does not overwrite archived evidence. A fresh public run creates new output files in the selected external directory.

## Claim-to-review scope check

The verifier read all three bound mathematical reports and compared them with the current HANDOFF prefix, STATUS and evidence README. All reports accept their stated partial results with no P0/P1 finding. The publication descriptions preserve these divisions:

| Current claim | Review coverage and retained qualification |
|---|---|
| Shared table for `O union A* union P* union B*`; full P/A range `e >= 8 Delta + 6`; full B range `e >= 24 Delta + 20` | Covered by the joint review. Actual complete rows, actual legal inverse degrees and a single column budget remain explicit. The B theorem is not attributed to the technical review. |
| V capacity, both old I identities, D/V/C multiplicities, h5/h4 domains and isolated-component compatibility | Covered by the technical review and the relevant joint-review sections. The h5 range alone does not imply full triangle coverage. Component compatibility retains the entire-component and empty-path conditions. |
| Old-source eligibility and normalization | Eligibility remains that of the chosen established O. It is not silently replaced by `q >= 1`. The actual joint stdout includes the diagnostic `q=32440/31119>1`, `Gamma=29611/31119<1`, excluded under original-Gamma O. Actual q and Theta are used as normalization denominators. |
| Exact two-nonneighbor correction, residual injection, hereditary deletion and minimal-counterexample restriction | Covered by the nested review, with comparable external neighborhoods required for nonnegativity/deletion. The auxiliary `g(empty)=0` does not alter Hamilton conventions. |
| Bridge/C4-block application and xy-edge discussion | The old solved-class attribution is retained. Only the direct exceptional correction is nonnegative under the xy change; no monotonicity claim for the entire defect is made. |

The unrestricted all-order, all-graph target remains explicitly unfinished. General low-row sources, incomparable-neighborhood compensation, nonempty residual paths, general negative layers and the old K4–bridge–triangle mixed collision remain open. The old bridge benchmark is explicitly unpassed. The new results are not described as Lean-formalized, and no new Lean, Lake or CI success is claimed. The technical manuscript's limited scope revision and the author's symbolic-comparison correction remain disclosed.

The verifier did not rederive any theorem or elevate author calculations or finite diagnostics into mathematical certification. Historical mathematical inputs were byte-checked, not re-proved or retested. The initial remote-state JSON is frozen evidence from the integrator's earlier queries; this verifier made no independent remote-state query and cannot certify future remote branch or PR states.

## Links and publication boundary

The check examined **49 local Markdown link occurrences** in current HANDOFF/STATUS, the three new manuscripts, the evidence README and the three review reports. All current input links exist. Two missing targets were the expected prospective outputs at this preinstallation stage:

- `audit/narayanan01/round7/verify_bundle/report.md`, supplied by this package.
- `audit/narayanan01/round7/PUBLICATION_SHA256SUMS.txt`, to be generated by the integrator after installing this package.

The final publication manifest did not yet exist and is not claimed to have been checked here. It must bind the installed verifier outputs and frozen inputs, excluding itself. This package's `SHA256SUMS.txt` binds every delivered verifier file except that manifest itself.

Exactly three missing links occur in the byte-preserved historical HANDOFF tail: `research/CRIM4_COMPOSITION_GAME.md`, `research/CRIM4_ONE_DOMINO_OPTIONS.md`, and `research/CRIM4_T_FAMILY_OPTION_AUDIT.md`. They are inherited exceptions, not new round-7 defects. Their absence was recorded; CRIM content was not restored. External URLs were not opened or tested.

All verifier writes were confined to the scratch output package. No repository mutation, remote write, issue comment, contact with an external person, Main/CRIM/PR5 change, Lean/Lake execution, CI invocation, old-suite run, or additional graph enumeration was performed by this verifier. The three authorized round-7 diagnostics are the complete execution scope of this check.
