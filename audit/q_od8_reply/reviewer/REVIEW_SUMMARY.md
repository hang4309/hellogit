# O-D8 independent Reviewer acceptance and sealed evidence

## Decision

**All four frozen mathematical manuscripts are ACCEPTED for their exact statements and domains. P0: none. P1: none. P2: informational scope and boundary guards, already respected.** The Reviewer supplied no repair manuscript or author proof.

Accepted old-source pin: `e223fab2ac62853f5fba48fcc040e4f5ea14294a`.
The working HEAD matched this pin and the accepted `research/` source bytes matched `git show` bytes. The initial and subsequent source identity records observed a clean working tree. The repository, author drafts and previous `reviewer_om12` / `reviewer_om67` packages were not modified by this review.

| Frozen manuscript | SHA256 | Independent report |
|---|---|---|
| CRIM4_Q_O_D8_ODD_MIDDLE_SUPPORT.md | c814b13cd399d19d1f3e060ef6b2e1f550eac75857be837801fab0d0b1e06405 | [Odd middle](REVIEW_ODD_MIDDLE.md) |
| CRIM4_Q_O_D8_EVEN_LEFT_REPLY.md | a9c49488915c42e3d66319e1fc3bff1be0420aa71d73347bc853daf48eb0cbb4 | [Even left](REVIEW_EVEN_LEFT.md) |
| CRIM4_Q_O_D8_THREE_ZERO_REPLY.md | 742657471d4409ef2ef7f6284030e8d9b20270d0cbbb51de87df48aa74e825bd | [Actual R2 and odd V](REVIEW_THREE_ZERO.md) |
| CRIM4_Q_O_D8_REPLY_TWO.md | 07d662aa4e973596554fe9011ad242e8074813f9da1aab58115c99d7d719b5db | [Main theorem and scope](REVIEW_MAIN.md) |

Every mathematical input was hash-checked before its text was decoded. These frozen bytes are included under `frozen_inputs/`.

## Exact result and remaining obligations

The completed main theorem is

\[
G(E_d)=G(2,1,0,0,1,d,0,1)=2\qquad(d\ge3\text{ odd}).
\]

For O_d=(1,1,1,0,0,1,d,1,1), the actual O D8 child is
S_d=(1,1,1,0,0,1,d,0,1), whose M12 reaches E_d. Therefore S_d!=2 and **exactly O-local D8 is newly closed**.

The accepted current noncentral list D2,D8,M89 reduces to **D2,M89**. Pointwise the central C_d condition remains, giving three conditions in general. At d=3 its D7 reply reaches the actual old O1=2 base, leaving two conditions. At larger d the same reply needs the smaller O_(d-2)=2 premise. The all-odd O=2 statement is equivalent to the two universal noncentral exclusions; neither side is proved here.

The original X_d(6,2) counts remain 13/18 for odd d>=5, with D3,D4,D5,M23,M45 open, and 12/18 at d=3 with original D7 additionally open. O-local D8 is different from the original parent's already completed D8. O=2, original D4, original-parent equality, general Q=3 and a staircase result remain outside acceptance.

The supporting exact values accepted here are T_d=(2,1,0,0,d,0,0)=1 and F_d=(2,1,0,0,d,0,1)=2 for odd d>=3; R_c=(2,0,0,0,c,0,1)=2 for even c>=4; the actual fixed R2=(2,0,0,0,2,0,1)=2; and V_d=(3,0,0,0,d,0,1)=2 for odd d>=3. All symbols are scoped by these complete tuples.

## Independent method and proof-object accounting

The Reviewer implemented fresh affine composition operations, simultaneous row-equality solving with exact rational arithmetic, literal DFA transition reading, prefix/actual-seed/EE/suffix verification, fixed-word checking, two independent fixed conjugacy calculations, explicit one-step replies, exact theorem-domain substitutions and complete mex certificates. Mathematical scripts compare their generated operations and profiles with the frozen tables; they do not merely reproduce supplied totals.

No author code or observations were read or executed. No SG value evaluator, recursive game tree, numerical parameter sweep, old mathematical checker/certificate or CI was run. Old accepted positive results and the complete DFA classification remain explicit premises; their transitive proofs are not claimed as newly re-established. Only DFA acceptance proves zero; every positive value uses an exact old contract, an accepted new companion, an actual fixed conjugacy, or one of the six complete new mex proofs.

| Manuscript | Complete tables | Raw operations | Sum of rows within tables | All-domain affine pairs | Fixed pairs | EE profiles | Fixed child words |
|---|---:|---:|---:|---:|---:|---:|---:|
| Odd T/F | 2 | 21 | 14 | 43 | 0 | 14 | 0 |
| Even R | 1 | 10 | 6 | 15 | 0 | 6 | 0 |
| Fixed R2 and odd V | 2 | 20 | 12 | 15 | 15 | 6 | 6 |
| Main E | 1 | 13 | 10 | 45 | 0 | 10 | 0 |
| **Total** | **6** | **64** | **42** | **118** | **15** | **36** | **6** |

There are three new fixed conjugacies in the R2 boundary argument. The six fixed child words are not counted as EE profiles. Rows are counted within tables, not as globally different positions. The unused author L=1 exploration was not read, used or counted.

Supplemental scope verification regenerated the accepted O table (16 operations, 14 rows, 91 pairs and 14 profiles), checked the actual accepted O1 by both boundary word and Ferrers transpose, and reconstructed the original parent's 18 different options and 153 pairs. These are separately labelled in `main/observations.json`; they are not added to the six new tables, 36 new EE profiles or three new conjugacies.

## Source and dependency guards

`ACCEPTED_SOURCE_CONTRACTS.json` binds the 14 unique accepted source files and all exact positive contracts used. Important endpoints were checked explicitly:

- CF_c from Four I.7 has even c>=4. F3 uses the distinct actual CF2 proof in Closure Section 3.6.
- The new R-even theorem has c>=4. V3 uses the separately proved actual R2; V at odd d>=5 uses c=d-1>=4.
- Main E's CF/R calls use even d+1>=4; its F/V/U/B calls use the unchanged odd d>=3.
- The three fixed conjugate targets use old even parameter 4, which is inside each exact old contract.
- The protected-terminal value-one use checks its literal EEE beginning, NNN ending and word length d+10, not a generic positive-nimber prefix rule.

The dependence is acyclic: old inputs -> T/F and R-even; old fixed inputs -> R2; R2/R-even -> V; F/R/V and precise old contracts -> E; then S M12 -> E. There is no new E/V/O induction. The central old O descent is conditional and used only for the stated scope equivalence.

## Actual execution history

The three mathematical programs each ran once and succeeded with exit 0 and empty stderr. `capture_command.py` saved the exact executing script, core, contract module and runner bytes **before** each subprocess launch. Records contain actual argv, UTC start/end, exit code and original binary stdout/stderr, plus text copies and hashes.

| Actual run | UTC start | UTC finish | Exit |
|---|---|---|---:|
| initial_supports_01 | 2026-11-30T21:55:29.972543+00:00 | 2026-11-30T21:55:30.055715+00:00 | 0 |
| three_zero_01 | 2026-11-30T21:56:55.199686+00:00 | 2026-11-30T21:56:55.264157+00:00 | 0 |
| main_01 | 2026-11-30T21:59:12.185415+00:00 | 2026-11-30T21:59:12.262690+00:00 | 0 |

There was one earlier real failed command, **fixed_sources_01**, exit 1, UTC `2026-11-30T21:50:09.826527+00:00` to `2026-11-30T21:50:09.983207+00:00`. The Reviewer's initial locator wrongly required a basename to be unique across the repository; historical audit snapshots provide multiple matches. It failed before mathematical text was decoded. The complete failed script snapshot, stderr, empty stdout and actual execution record are preserved. The locator was then changed to the exact canonical `research/<name>` path, and fixed_sources_02 succeeded. This was a source-path assumption failure, not a manuscript defect or failed mathematical argument. Later source-list additions only bound the additional explicitly cited old sources.

No failed mathematical run was omitted, no historical script was reconstructed after execution, and no timestamps were invented. `EXECUTION_INDEX.json` lists the captured mathematical/input-reading commands and their real records. Final report/index/manifest assembly is administrative, not another mathematical check.

## Actual commands and portable replay

These are the actual successful mathematical commands, not hypothetical commands asserted to have run:

```bash
python /workspace/scratch/41e6a1a96562/reviewer_od8/review_initial_supports.py \
  --repo /workspace/scratch/41e6a1a96562/open-math-research \
  --proof-dir /workspace/scratch/41e6a1a96562/reviewer_od8/frozen_inputs \
  --output-dir /workspace/scratch/41e6a1a96562/reviewer_od8/initial_supports

python /workspace/scratch/41e6a1a96562/reviewer_od8/review_three_zero.py \
  --repo /workspace/scratch/41e6a1a96562/open-math-research \
  --proof-dir /workspace/scratch/41e6a1a96562/od8_frozen_inputs \
  --output-dir /workspace/scratch/41e6a1a96562/reviewer_od8/three_zero

python /workspace/scratch/41e6a1a96562/reviewer_od8/review_main.py \
  --repo /workspace/scratch/41e6a1a96562/open-math-research \
  --proof-dir /workspace/scratch/41e6a1a96562/od8_frozen_inputs \
  --output-dir /workspace/scratch/41e6a1a96562/reviewer_od8/main
```

For replay, `--repo` must name a separate checkout/worktree at the exact accepted pin above; its accepted source working bytes must match that pin. `--proof-dir` may point to a relocated directory containing the four exact frozen manuscripts, including a later publication's research directory. `--output-dir` should be a new destination, not this sealed evidence directory. The scripts and their two local helper files move together. The first script also supports explicit `--odd-manuscript` and `--even-manuscript`; the third-zero script supports `--manuscript` and `--companion`; the main script supports `--manuscript`.

Publication relocation alone does not require another Reviewer run. No gate or mathematical assertion was weakened for portability.

## Final evidence files

- Four independent reports listed above.
- `initial_supports/observations.json`, `three_zero/observations.json`, `main/observations.json`.
- `ACCEPTED_SOURCE_CONTRACTS.json`, `PROOF_OBJECT_COUNTS.json`, `EXECUTION_INDEX.json`.
- Four frozen mathematical texts, 14 exact pinned source files, capture logs and actual pre-execution snapshots.
- `SHA256SUMS.txt`, using relative paths and covering every other regular deliverable file. Its own digest is communicated separately to avoid self-reference.

After sealing, this package is not edited. No claim about a separate fresh Verifier's outcome is made by this Reviewer report.
