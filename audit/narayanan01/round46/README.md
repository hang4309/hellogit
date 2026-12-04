# ROUND46 evidence: a same-side C5 selector and one common table

Initial actual HEAD: `be49e2c4acf40595a23bdd341bdbfc696ace957f`.
First strict checkpoint: `cdfa93e3cde0589fba042be0ec35ec54cb1954ef`,
committed and read back before the common-flow continuation.
Proofs: [ROUND46](../../../research/NARAYANAN_01_ROUND46.md).
The arbitrary-n symmetric 0/1 permanent inequality remains OPEN.

## 1. Strict mathematical scope

For the EXACT +5-8,+7-9 carrier, every even q>=2 and ALL actual residual
even covers/tours/directions are included. The exact induced-long-odd
classification is four core C7s, one core C5 T and four satellites; the
original selector and full-cover conditions are unchanged. C5 and C7
old/target matching layers are genuinely disjoint. The support-specific
halves at T roots 9,10 and thirds at C7 roots 1,2,3 give ONE common legal
table for all original-K-qualified R21 plus all original R25 rows.
Every old row uses complete W and each receiving column retains all
qualified inverse directions, including unchanged ones.

The weak C5 case really has d=4,a=2. Its fixed repair block occurs once
in one actual circle and receives at most two old directions. Four
missing same-circle slots pay the factor-two per-edge increment. The
unbounded five-C_N family proves that some withdrawal is necessary for
ANY T direct allocation; the unbounded weak family has actual W>K.

The added-6-10 graph is only a NEXT obligation, not part of the theorem.
The manuscript gives an actual second R25 C5 and an unbounded qualified
row sharing its matching layer with T; it asserts no overload or full-I
deficiency. The uniform-root recipes and the main conjecture remain open.

## 2. Direct issue refresh and independent review

- `r46_issue_review.md` and `r46_issue_refresh_inventory.json`: direct
  bodies/appendices and ALL comments for 20–27; unchanged body hashes,
  empty comments, no newer issue in the complete listing.
- `r46_geometry_checkpoint_review.md`: hash-bound independent review and
  actual first-checkpoint manuscript binding, including the explicit
  long-odd qualifier and inherited vertex order.
- `r46_common_flow_review.md`: independent C5/C7 analytic review, unbounded
  families, next-geometry witness and final integrated statement binding.

No issue/PR message or closure was made. Frozen evidence was not edited.

## 3. One independently reconstructed named q=4 control

A fresh verifier had no prior reviewer/implementer context, no expected
numbers, and no earlier verifier code. From original R21/R25/R36 and the
pinned first-checkpoint geometry it reconstructed the ONE requested target:
root 9, matching {0-10,3-11}, actual circle
(4,5,6,12,1,2,13,14,8,7), and four satellites on 15..34.

| Quantity | Exact observed value |
| --- | ---: |
| Formal direction slots / actual inverse rows | 20 / 8 |
| Original-K-qualified / affected rows | 4 / 2 |
| Complete old H | 33/272 |
| S_0, S_K, S_W | 3/5, 1/5, 107/1360 |
| Selected increment | 1/8 |
| Final load / slack | 67/272 / 205/272 |

The two unchanged qualified directions each retain 1/34. Each affected
direction has K=1,W=8/5, degree 32, four complete pool groups/edges and
two legal exits. Its single loss is 1/8 and each increment is 1/16.
Two other pairs of legal directions have W=3/2 but original K<1, so are
correctly excluded. No W>=1 substitution for the original gate is made.

Canonical source `r46_fresh_verify_portable.py`, exact report
`r46_fresh_report.md`, and losslessly compressed full raw ledger
`r46_fresh_ledger.json.gz` are retained. The original execution source and
both actual exit records are also retained. The portable source only
changes path/CLI handling and was really rerun; the raw report and ledger
were byte-identical. This is not another mathematical sample or sweep.
Uncompressed ledger SHA256:
`86b0fab73c669d2fe6a95f2707931936d4562ec91bed103833ffdcaef8091f20`.

`r46_fresh_manifest.json` is the verifier's full original SCRATCH inventory;
`r46_archive_mapping.json` explains the compact repository archive. Four
old manuscripts remain at pinned cdfa93e3cde0589fba042be0ec35ec54cb1954ef,
compiled binaries are reproducible, and duplicate rerun outputs are not
stored twice. See `r46_fresh_reproduce.md` for exact git-show extraction and
the runnable command. Use a fresh output directory. Finite controls do not
replace the unbounded proofs.

## 4. Exact Lean semantics and actual local execution

New module `Narayanan46RowRestoration.lean`, SHA256:
`c7cd92dca7bde649a52d1c3bd70d0a4e3b9e62570eacc58d08726c7efbef6283`.
It imports the unchanged R45 definitions. With disjoint finite P,A,
|A|>0, |P|<=2|A| and all explicit sign/constant-pool hypotheses, it derives
the actual loss bound, increment<=2hc, loss/addition equality, pointwise
update formulas, nonnegativity and complete Fintype sum conservation.
It assumes neither row conservation nor the desired column capacity.

- `lean_implementation_execution/`: the implementer's actual compilation.
- `local_validation/`: root's four-target build, notation scan, all four
  axiom printouts and gates; all nine real commands exit zero. The exact
  declaration count is 23 original/R44 plus one R45 plus one R46 = 25.
- `r46_fresh_lean_report.md`, execution/output files and independently
  written `r46_fresh_LeanCheck.lean`: fresh semantic audit and a separate
  R45/R46 rebuild, followed by the public-spec wrapper and axiom check.

Lean version is 4.36.0; actual axiom closures use only propext,
Classical.choice and Quot.sound. No sorry/admit/custom axiom was used.
The graph/selector/edge/K/W/common-column theorem is NOT formalized.
`run_local_validation.py` can repeat local commands with a new output path.
The existing default Main and old research modules remain unchanged.

## 5. Research-branch CI and protected state

The first checkpoint's existing workflows succeeded: research run
47281014000 and R45 run 47281013960. They did not include the new R46 module.
The new branch-only workflow `narayanan-round46.yml` builds the explicit
new target, prints the actual theorem type/axioms and checks pinned source
hashes. ALL THREE workflows actually PASSED on proof commit
`9e9be661849630fe74a677164f42612689b947cc`:

| Actual workflow | Run | Job | Scope |
| --- | ---: | ---: | --- |
| Narayanan research verification | 47283011672 | 144872918828 | Original/R44 builds, notation, 23 exact declarations |
| R45 row restoration | 47283011646 | 144872918483 | Explicit R45 build, actual theorem and one axiom declaration |
| R46 unequal row restoration | 47283011751 | 144872918596 | Explicit R46 build, actual theorem and one axiom declaration |

Every job step completed successfully. `remote_ci/` contains complete
decoded job logs and actual run/job/step metadata. These logs bind the
tested SHA, original/new source hashes, real builds and exact gate outputs.
The logs preserve nonfatal module-migration/cache warnings. They are not
reported as failed proof checks. This final evidence-only continuation
keeps the reviewed manuscript, Lean sources and all tested workflows
byte-identical to that proof commit; future HEAD is always reread.

`protected_inputs_check.json` compares 1,051 preexisting source/evidence
files against actual R45 HEAD and verifies its 86-entry historical seal
AT THAT PUBLISHED COMMIT. Live HANDOFF/status/lakefile may advance; the old
seal and all frozen evidence bytes are unchanged. main remains
f82d7321cad795548e12c22adcfe503092250e91; CRIM/PR5 remains
e9800af1bcff47dffb8afcf181f580f859370f96, Draft, open, unmerged.
No main/CRIM/PR mutation, merge, promotion, reset or force-push was made.


## 6. Published-byte seal and reproduction boundary

`public_reproduction.json` records root's actual execution of the archived
portable source using the four pinned git-show originals. Its exit was
zero and both resulting mathematical artifacts were byte-identical to the
canonical originals. This checks the published command on the SAME named
control; it is not a second sample or an additional unbounded claim.

`SHA256SUMS.txt` and `verify_seal.py` bind this round's published proof,
formalization, workflows, live handoff/status and complete evidence.
The verifier checks byte integrity and lossless-archive structure only.
It does not recompute the graph theorem or promote the finite control.
Run it at the published commit; later live-document updates should not
silently rewrite this historical seal. The frozen portability unified diff
contains three context-only space lines, preserved exactly; the clean-text
diff check excludes that raw data artifact rather than editing its bytes.
