# Narayanan 0/1 — round 3 evidence index

Date: 2026-12-01 (UTC+8). Research branch: `narayanan-01-20261201`.
Continuation baseline: `bf3eb6569ac547a6edd97c0913a21c1c2dc9cc8a`.

**The unrestricted Narayanan target is still unproved in this work.** The new claims are joint Hall theorems for specified negative source families, plus a structural obstruction to one proposed capacity certificate. They are not a proof for every graph meeting a degree inequality. No new Lean compilation or CI run is claimed.

## 1. Published mathematical inputs

The three research files are byte-identical copies of the final reviewed manuscripts. The historical reviewer paths below explain their original filenames.

| Published file | Reviewer input | SHA256 |
|---|---|---|
| [Shared T4 Hall](../../../research/NARAYANAN_01_JOINT_SHARED_HALL.md) | `cycle_competition/joint_hall_switching.md` | `48e16b14c1ad97263cc5407b7d57c4396481cdb32b966bb580ae369500c88a40` |
| [Disjoint even-cycle layers](../../../research/NARAYANAN_01_JOINT_LAYER_HALL.md) | `union_hall/joint_even_layer_hall.md` | `da34230144e830efcc19a00e5b16e3b3b76ff3ee9aa74cf0f8a4df7b45f2499a` |
| [Uniform common-base obstruction](../../../research/NARAYANAN_01_COMMON_BASE_OBSTRUCTION.md) | `reversible/common_base_obstruction.md` | `05a7b0cf43248b195064eb752ecf8e60b43a5bf22f81b8c505c89119fe72c272` |

Shared T4: triangle and pentagon loads are added at every target. The sufficient bound is
`2/[3(k−Δ−1)] + 4k/[5(k−Δ)] ≤ 1`, with the exact integer thresholds stated in the manuscript. The extra `Δ=0` certificate uses T2 and T4 together.

Layered Hall: for every mixed subset of the union of single-odd-cycle-plus-matching sources indexed by `1≤j≤k−Δ−1`, the specified relation has neighborhood size at least `3/2` of the source size. Its unique target long-cycle length makes the reservation between included types observable. This does not reserve targets against excluded types.

The obstruction disproves a particular uniform common-base budget on an unbounded family with `k=Δ+2`. It does not disprove global Hall or the original inequality.

## 2. Role-separated mathematical review

Two fresh-context reviewers did not participate in drafting the manuscripts. They checked the input hashes before reading, independently examined the arguments, wrote their own local diagnostic programs, and ran them. These are internal checks within the same model family, not external peer review or proof-assistant certification.

- [Shared-capacity review](review_shared/review.md), [independent program](review_shared/local_audit.py), [actual stdout](review_shared/local_audit.log).
- [Layer/obstruction review](review_layers/review_report.md), [independent program](review_layers/targeted_review_checks.py), [machine-readable results](review_layers/local_check_results.json), [actual stdout](review_layers/raw_run.log).
- The raw reviewer manifests are retained in their respective directories. Some refer to the original temporary input paths; they are provenance records, not portable checkout-wide manifests.

### One corrected P1

The initial shared-capacity draft incorrectly placed all nine old K4–bridge–triangle sources outside S3. In fact six have type 3+4, but three have type 3+2+2 and belong to S3. The final manuscript both corrects this split and proves that those three sources have degree zero in the new switch relation. Thus the old obstruction remains unresolved.

The [initial draft](frozen/shared_hall_initial.md) is frozen at
`e806dab514c29a2f41ae6cbe27b953e37d9a42e57e00b92faf6d5d55afc8b06f`;
the [exact correction diff](section10_p1_fix.diff) has SHA256
`d0bf358e836eda2eb4d614ad720d560a5e2a912057108538a029706f2b0842e3`.
The shared-capacity reviewer rechecked the corrected manuscript at `48e16b14…`. Its main Hall calculation was not changed by this correction. No unresolved P0/P1 was reported for the final, explicitly restricted claims.

## 3. What was actually checked by code

The code checks local candidate multiplicities, reverse degrees, orientation conventions and specified structural examples. It does not enumerate all graphs of increasing size and does not supply the unbounded proofs.

| Check | Observed result |
|---|---|
| Complete local template, S3 to T4 | Degree 24 at k=3; reverse degree 8 |
| S5 direct deletion D | Degree 5; reverse degree 4; one missing internal chord removes one candidate |
| S5 external merge E at k=3 | Degree 40; reverse degree 32; one missing cross edge removes 8 candidates |
| S5 local merge L | Degree 20; reverse degree 16; one missing chord removes 6 candidates |
| C9 specified benchmark | S3=462, T2=324; S5=1206, T4=1944 |
| Layer relation, S5 to T6 at k=3, Δ=0 | Degree 20; reverse degree 12 |
| K_(5,5) plus 5 isolated vertices | The specified boundary S5 source has degree 0 |
| Old K4–bridge–triangle matching-type sources | Degrees 0, 0, 0 |
| Uniform-base family, k=5 and k=9 | `(t,p,q)=(5,50,10)` and `(9,162,18)`; exact budgets fail as proved |

The `462>324` comparison concerns S3 to T2. It is not a total-size obstruction for S3 union S5 to T4; `1668<1944` also does not prove Hall.

## 4. Reproduce from the published checkout

From the repository root, using Python 3 and only its standard library:

```bash
python3 audit/narayanan01/round3/reproduce.py
```

Optional final argument: `shared` or `layers`.

The runner verifies the exact hashes of all three final mathematical inputs, the initial shared draft, and the two archived reviewer programs. It stages their expected original relative layout in a fresh temporary directory. The shared program is run unchanged. For the layer program, a temporary copy changes exactly one hard-coded `ROOT` directory locator to a location relative to the script; no mathematical check or expected result is changed. Its output is written only into that temporary directory. The runner prints the adapted script hash and each actual subprocess exit code.

The checkout's proof files, archived scripts and historical logs are never rewritten by this command. The separate publication verifier's run and report are in [verify_bundle](verify_bundle/).

## 5. Scope, version and Lean evidence

[initial_state.json](initial_state.json) records the exact latest-issue query, the 20 returned issue/PR records, the empty comment list for #20, and the baseline branch/main/PR5 states.

Relevant new issue [#20](https://github.com/hang4309/open-math-research/issues/20) was read, and its configuration findings were verified against the files: Narayanan01 is not a Lake target; the existing workflow does not trigger on this branch's pushes or explicitly build/audit this module. The new checkpoint states **historical local compilation only, no Narayanan CI success**. This round does not modify Lake/CI or close the issue.

`Narayanan01.lean` remains unchanged at SHA256
`7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9`.
Its compiled scope remains the first-round count/matrix/weight correspondence and n=1. The full claim is still a `Prop` definition, not a proved theorem. All new structural notes are unformalized.

The first- and second-round manifests bind their historical commits (62f27e2 and bf3eb65); their old HANDOFF/status hashes cannot verify the current checkpoint. [PUBLICATION_SHA256SUMS.txt](PUBLICATION_SHA256SUMS.txt) is the current root-relative publication manifest. It covers HANDOFF/status, all three new proof notes, unchanged Lean source, and this round's evidence files, excluding the manifest itself. The review-input manifest is deliberately frozen before the separate publication verification.

Main, CRIM files and PR #5 are outside the changed file set. The main historical HANDOFF payload is retained byte for byte; its hash and length are stated in HANDOFF.
