# Round 10 independent mechanical publication verification

Date: 2026-12-02 (UTC). Role: fresh publication verifier, separate from the authors and mathematical reviewers.

## Verdict and scope

**Accept for same-branch publication with a disclosed P2 navigation limitation. This is not an unconditional all-checks pass.** Frozen-input integrity, protected bytes, permitted change scope, accepted-manuscript preservation, review-hash consistency, nested manifests, and the three required public executions pass. Four source-relative links in two archived integration snapshots do not resolve at their archival locations. The canonical published research manuscript has working links. Those four failures remain in the actual checker output; no input bytes or duplicate forwarding directory trees were created to conceal them.

This verdict is mechanical. It does not supply a new mathematical proof review, establish novelty, certify an external peer review, or constitute Lean, Lake, or CI verification. The verifier is a separate same-model internal agent, not an independent-model or external certification service. The original arbitrary-graph conjecture remains unfinished.

The inspected repository is `/workspace/scratch/narayanan-round3-20261201/open-math-research`, branch `narayanan-01-20261201`, at local HEAD/continuation parent `3364154a936ea237b5edb4309e5bc7293f2cc3a7`. The verifier wrote only this scratch evidence bundle. There were no verifier repository mutations, remote calls or writes, old-suite reruns, graph-order sweeps, or Lean/Lake/CI executions.

## 1. Hash-first input boundary

Before reading any handed-off manuscript, review, or publication prose, I recomputed the supplied root manifest hash. It was exactly:

`257a0c53e339522c2548188db737ed95afd950eda978c0c9e03b208fa86a2c32`

The manifest `audit/narayanan01/round10/REVIEW_INPUT_SHA256SUMS.txt` has **125 distinct entries**, and every listed file matched its expected SHA-256. The initial verification, including each expected and observed hash, is preserved in [raw/frozen_input.stdout](raw/frozen_input.stdout), with exact stdout/stderr and execution metadata. The checker verifies the manifest anchor before opening any listed member.

The root manifest and this report cover the frozen pre-publication package. The later `PUBLICATION_SHA256SUMS.txt` and the copied `verify_bundle` are legitimate future delivery paths. Their final repository or remote delivery is the publisher's next step, not a completed action asserted here.

## 2. Protected state and allowed changes

The available parent Git tree contains **388 tracked files**. Direct byte comparison, using each parent Git blob ID, found **386 unchanged files**. Exactly the two permitted existing files differ: `HANDOFF.md` and `research/NARAYANAN_01_STATUS.md`. The 115 then-untracked files are confined to the four specified new research manuscripts and the round-10 evidence directory. No other base file changed.

| Protected material | Observed result |
|---|---|
| STATUS section `## 1. Exact fixed target` | 1,238 bytes; SHA-256 `412cf135f604887d8a17df259c55d8373bdd1a1290cd89d3c7ca920970d81588` |
| Historical HANDOFF suffix | Exactly 16,619 bytes; SHA-256 `1791c4e6d0f0ef09ceffb5e297e3a596acf4c97ae1da5e2e76565fcfc43641b4`; byte-identical to the same suffix in the available parent HANDOFF |
| `Narayanan01.lean` | SHA-256 `7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9` |
| Current branch and HEAD | Exactly the requested research branch and continuation parent |

The attempted local read of `f82d7321cad795548e12c22adcfe503092250e91:HANDOFF.md` failed. The actual error and failed checker attempt are retained, as detailed in section 7. The successful protection check uses the supplied historical-main tail hash and the available parent suffix. It does **not** claim a fresh successful read of the main HANDOFF blob or a live remote-main verification.

## 3. Accepted proofs and review linkage

Each canonical research file is byte-identical to its accepted frozen source and agrees with the packaging map, frozen root manifest, and applicable final review input record.

| Canonical research manuscript | Accepted SHA-256 |
|---|---|
| `research/NARAYANAN_01_ETA_ZERO_D_COVERAGE.md` | `b83cdb161e7c73e31001245ad50d287101a8ce7caa57adfd12c71514eee355e4` |
| `research/NARAYANAN_01_ETA_ZERO_J_BOUND.md` | `eb8244c077cff896168df6521fa1252cb7bf00cb1f9dad7b2c99a5811f066304` |
| `research/NARAYANAN_01_FIBER_RESIDUAL_BUDGET.md` | `32296ac3214287e0f096e330fe75f03aa16dbbd3628e6ab7a805130334cbe128` |
| `research/NARAYANAN_01_NEAR_COMPLETE.md` | `3e2d0241142cf7267326d4607d8d57b1c4b697e9277d1a856fb3d61fdd079d32` |

The following final mathematical review report hashes also match both the delivered bytes and the public README:

| Review | SHA-256 |
|---|---|
| Carrier final review | `1d997468f91ec085e981e661fd0ae5f79c9ef7a495b373e6775f830f5a2952be` |
| Mixed-budget review | `36104bb3794871460f1e51c3208e5a42da920ad280a50588ce9324b1c7701768` |
| Dense joined-chain review | `83c501044761822f12cdae11d00b788420de29cf8928a1e1de15b4316de2e931` |
| Actual integrated-artifact addendum | `b66320651674a389084796f336ee0240405dfb69b730c4811b600abda06145b9` |

I checked the 107 declared packaging copies against their recorded hashes. I also checked **125 nested manifest member assertions**. This second count includes overlapping assertions and is not a claim of 125 additional distinct files. Eight assertions explicitly concern omitted third-party source-inspection artifacts. Their hashes and original paths agree with `packaging_map.json`; the historical `SOURCE_LOCAL_CHECKSUMS` files do not claim those PDFs, images, or extracted pages are republished. The cut review's historical HANDOFF input hash matches the available parent HANDOFF, rather than the subsequently edited current HANDOFF. There are no unresolved nested-manifest assertions under these stated scopes.

## 4. Public claims and command scope

I compared README, current HANDOFF, STATUS, accepted input hashes, final reviewer scopes, and the three public scripts. This is a publication-contract comparison, not another proof review.

| Claim carried by the public summaries | Scope retained in the accepted records |
|---|---|
| Eta-zero D carrier | All odd `L >= 5` belong to the specified covered domain, using the pre-insertion reference table and simultaneous fiber insertion. It is not an arbitrary later-table reassignment or a remaining conjecture counterexample. |
| Eta-zero J bookkeeping | Complete inverse bookkeeping and original `Xi > 1` for every odd `L >= 35`. The small named witnesses are finite calculation evidence, not an extension of that analytic threshold. |
| Mixed local budget | For the complete five-point fiber, all 44 P/B rows can use the 45 local columns with fixed external rows exactly when total external occupation is at most one. The noncomplete-support result is a sufficiency statement, and partial release is conditional on the stated actual-current-table bounds. No post-all-rules deficient ambient graph family is asserted. |
| Near-complete theorem | For `d = Delta(complement G) >= 1` and `n >= 24d + 4`, the stated positive quantitative gap applies. The theorem covers all cycle and residual-path types inside this degree range. It is not the arbitrary-graph conjecture. |

The public documents retain the D-draft P1 revision, the integrated-scope P2 revision, and the empty-fiber clarification. They distinguish internal same-model review, author diagnostics, and Lean verification. They state the original target is unfinished, the four new manuscripts are unformalized, and no new Lean/CI success is claimed. No contradictory completion or new formalization claim was found in these current publication summaries.

The bridge script performs exact rational identities for the named boundary expressions and uniform constants. The dense script performs exact rational constant transcription. Neither constructs graphs. The cut script constructs exactly one fixed five-point incidence relation, verifies 45 leave-one-target matchings, and computes three artificial occupation patterns. It does not construct Gamma-qualified ambient ancestors or sweep graph orders. The `329/330` model in the prose is explicitly artificial and is separately present in the frozen mathematical review; it is not misrepresented as an output of this particular three-pattern public run.

## 5. Exactly three public executions

From the repository root, I executed exactly the three README reproduction commands:

```text
python audit/narayanan01/round10/bridge/arithmetic_diagnostic.py
python audit/narayanan01/round10/dense/arithmetic_diagnostic.py
python audit/narayanan01/round10/cut_extension/local_capacity_diagnostic.py
```

All three exited **0** and produced **empty stderr**. The first two stdout files match the frozen author stdout **byte for byte**.

| Run | Actual stdout SHA-256 | Comparison |
|---|---|---|
| Bridge | `6db5a281e7807bd91a11bbe0422192fe6c4d148b0c4a6c44e7cec2a3c6510d7e` | Exact frozen-author byte match |
| Dense | `9e186c8de73bbbe12c36618feff45053b67688b7db6967c3dff58d9c66ae26c7` | Exact frozen-author byte match |
| Cut | `e8edf2a566a4914da4e99e9b175ce24796c13498053246af7b2cfab565af0c9b` | Fresh publication reproduction |

The cut run observed 24 P sources, 20 B sources, 45 targets, and 45 successful target-deletion matchings. Its three minimum fixed B rows are `94/105`, `1499/1560`, and `192/215`; its zero-occupation minimum B row is `21/20`. These are measurements of the stated artificial local model only.

Every public process has its own actual `.stdout`, `.stderr`, and `.metadata.json` record in `raw/`. Metadata records argv, cwd, UTC start/end, elapsed time, exit code, stream byte counts, and stream SHA-256 values. [public_commands.results.json](public_commands.results.json) records the comparisons. The cut result is not presented as the missing earlier author raw file, and no earlier raw output was invented or reconstructed. No mathematical diagnostic was rerun after these three executions.

## 6. Link check and disclosed P2 limitation

The scanner inspected 33 Markdown files and 52 internal destinations, covering current public documents, the four new manuscripts, and round-10 Markdown evidence. Four destinations fail. All are source-relative links retained inside the two exact archival integration snapshots:

| Archived file | Unresolved source-relative destinations |
|---|---|
| `audit/narayanan01/round10/integration/NARAYANAN_01_NEAR_COMPLETE.md` | `../audit/narayanan01/round10/README.md`; `../audit/narayanan01/round10/lll/TARGETED_PRIOR_ART.md` |
| `audit/narayanan01/round10/integration/frozen-v1/NARAYANAN_01_NEAR_COMPLETE.md` | The same two destinations |

**Severity: P2, archival navigation only.** These are not broken links in the canonical research manuscript and do not alter its accepted bytes, proof scope, or reproduced command outputs. They remain failed rows in [static_publication.results.json](static_publication.results.json), whose overall Boolean is consequently `false`. They are not silently exempted or converted to passing rows. The publisher has explicitly accepted disclosure of this cosmetic limitation while preserving the snapshot bytes.

Working canonical entry points for readers are:

- [Canonical near-complete manuscript](../../../../research/NARAYANAN_01_NEAR_COMPLETE.md).
- [Round-10 evidence README](../README.md).
- [Targeted prior-art record](../lll/TARGETED_PRIOR_ART.md).

Two missing CRIM links occur only inside the byte-preserved historical main HANDOFF tail: `research/CRIM4_ONE_DOMINO_OPTIONS.md` and `research/CRIM4_T_FAMILY_OPTION_AUDIT.md`. They are recorded as inherited historical missing links, not new round-10 defects. No CRIM material was restored. Final publication-manifest and verifier-bundle paths were allowed as the stated future delivery paths.

## 7. Failed attempts retained without rewriting history

1. **Filename discovery:** an initial `rg --files` query included a nonexistent `proofs` directory and exited 2. This was discovery, not a mathematical test. The actual error excerpt and tool-returned exit metadata are preserved in `raw/discovery_rg_attempt1.tool_result_excerpt.json`. The tool returned merged listing/error output; that file accurately labels itself an excerpt and does not fabricate separately captured streams. Subsequent reads used the existing observed directories.

2. **First static-check attempt:** the checker attempted `git show f82d7321cad795548e12c22adcfe503092250e91:HANDOFF.md`. Git exited 128 with the actual error `fatal: path 'HANDOFF.md' exists on disk, but not in 'f82d7321cad795548e12c22adcfe503092250e91'`. The checker then exited 1. The exact first code version is `verify_static_publication.py.attempt1`; Git and checker streams/metadata are in `raw/git_main_handoff.*` and `raw/static_publication.*`. No fetch, remote read, or Git mutation was performed. The corrected check binds the tail to the supplied SHA-256 and available parent suffix. The second-run JSON describes the main object as absent locally; the directly established fact is that the requested local blob read failed, not the reason for that unavailability.

3. **Second static-check attempt:** the corrected checker completed all checks and exited 1 because it found the four real archived-link failures. Its stdout, empty stderr, metadata, and complete per-file/per-link results remain intact. This is the final executed static check, not a discarded failing run followed by an invented clean result. All other static check categories pass.

No new artifact content or mathematical issue was found by either failed tooling attempt. The navigation limitation is the only open finding from this mechanical pass, with no P0 or P1 publication blocker identified within this report's scope.

## 8. Evidence seal and handoff

The frozen bundle contains the verifier code, the exact first static-code attempt, actual raw execution streams and metadata, per-file/per-link results, this report, and `FREEZE.json`. `SHA256SUMS.txt` lists every bundle file except itself using bundle-relative paths; its own SHA-256 is handed separately to the publisher. This avoids a self-referential checksum claim.

The publisher may copy this exact bundle to `audit/narayanan01/round10/verify_bundle` and include it in the final publication manifest. This report does not assert that the copy, final commit, push, or remote read-back has already happened. It remains bound to the supplied frozen input anchor and the local parent above.
