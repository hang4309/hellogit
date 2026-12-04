# R52 final integration — Phase B execution wording and scope review

**APPROVED FOR PUBLICATION at the four file hashes below. No new P0, P1,
or P2 defect was found in this integration.** The local execution claims
are supported by the separate verifier's actual saved commands, compiler
output, source snapshots and frozen gate result. The mathematical scope
continues to be the two previously approved auxiliary source-union
theorems. The arbitrary-n Narayanan conjecture remains **OPEN**.

This is an independent review of the final prose and its evidence binding,
not a second Lean-verifier verdict. This reviewer did not compile Lean,
rerun the axiom gate, rerun the graph controls, or edit any production file.
Only new Phase B files were written in this directory. The original
33-file review seal and all 18 files in the Phase A seal remain intact.

## 1. Exact reviewed handoff

The input handoff was hashed before review. All four current files match
`audit/narayanan01/round52/integration_prepublication.json`, whose SHA256 is
`5d7d83ddc331ba48e42f7bee7f9dd3bf61b5e46650d836479ae1cef0549eb45e`.

| File | Reviewed SHA256 |
| --- | --- |
| `research/NARAYANAN_01_ROUND52.md` | `159842aa7cb14d77607d277ecddff4514cbad5e72590c6ccdcee919a97bfee9d` |
| `HANDOFF.md` | `4ab625521cb466138b3f96db9377fdc8e7ebfd3a4cb91432562bebb313911e35` |
| `research/NARAYANAN_01_STATUS.md` | `af6bf53b49193a8287be37d3fdcdef3bd63490265a7a7c0201861b8047f3c2f3` |
| `audit/narayanan01/round52/README.md` | `606b799580218add32209bc8c869b2babd7719b644b3056c77bf1f0ce62ba18e` |

The manuscript differs from the Phase A snapshot
`a01effa2ec751f102b199681a687dde046df2a7569f0c6938194c67df56bc453`
only in section 15's execution-status paragraph. The exact diff is saved
as [phase_b_manuscript.diff](phase_b_manuscript.diff). Everything before
section 15 and from section 16 onward is byte identical. The changed
paragraph replaces pending local execution with the completed independent
local result and expressly separates later remote CI.

## 2. Execution wording agrees with the actual records

The separate verifier's report has SHA256
`ef825f00cb00cf81b65a50a1fc42285a3e3568d87de77684f1e38e80c58df70f`;
its summary has SHA256
`2c2da33828de177e83b54c198ea360faa6c8f545622c717500f5cebbb0db7872`.
Both are under `audit/narayanan01/round52/formal_contract/`.

Receipt-level checks independently established the following agreements:

- The delivered module, the compiled source snapshot, and the verifier's
  recorded input all have implementation SHA256
  `d0a373550abae8ba446235d80c060743d1608089fe520e28d826d4efda21450c`.
- The eight command records contain the two compiler-environment queries,
  five explicit fresh module compilations (R50, R51, R52, independent
  definitions, original frozen contract), and the original axiom gate.
  Every recorded return code is zero. Each actual stdout/stderr hash and
  byte count agrees with its command record and summary; all stderr files
  are empty. The contract compiler output has 26,405 bytes.
- The compiled contract snapshot is byte identical to the original frozen
  contract. All five compiled source hashes and all retained snapshots
  match the records. The frozen specification, definitions, manifest,
  checker and baseline inputs also remain unchanged. The approved public
  inventory is eleven definitions, twelve theorems, eleven independent
  definition equalities and twelve complete typed wrappers.
- Parsing the actual compiler output directly recovers exactly 57 unique
  closure names, equal to the frozen manifest and gate record. All 57
  declaration types and all 22 public/independent definition bodies are
  printed. The entire recovered axiom union is exactly `Classical.choice`,
  `Quot.sound`, and `propext`.
- The receipt identifies a newly empty project object directory, excludes
  the normal project object paths, records nine dependency revisions all
  matching the pinned manifest, and records unchanged source bytes after
  execution. Phase A already reviewed the actual runner code that enforces
  these conditions. This does not claim a rebuild of the dependency cache.

The fresh execution receipt is SHA256
`42fdad9639e92680e03a710133ff3ac8f3f5c706bf64ae8c0ea7157e79bea89a`;
the actual contract stdout is
`b8d058c46713ad09a54f9a9c41bdcf90eb8d619fa4bc97eb56d8906f9b7d3e78`;
the original gate result is
`1fc1fd3ca154a2abb09c006f82f8810fd1efff8d7ab92f5344ed019990bc57fc`.

These observations support the final manuscript's local-execution wording
and the matching summaries in HANDOFF, STATUS and README. They do not
convert this reviewer into the implementation's author or its separate
Lean verifier.

## 3. Mathematical scope and completeness remain precise

The new HANDOFF sections 52.1–52.7, STATUS prefix and README faithfully
summarize the already approved mathematics:

- Theorem 52.1 applies to the exact R50+x graph and original R25 core-C5
  sources with one arbitrary actual C4 and four actual even circles of
  lengths at least 190. It retains all actual partitions, tours and
  directions. The short pool exclusion is an original-K exclusion only;
  actual short receiver inverses and their complete unchanged baseline
  remain in the physical column.
- Theorem 52.2 applies to one C4 wholly in the ordinary clique and one
  actual even circle of length at least 30, for every actual core support.
  It does not assert existence of every possible support size. At most
  two affected short directions share one four-slot missing reserve at a
  core-root receiver. Ordinary-root long receivers retain the exact eight
  unchanged short directions and their full baseline `2/(3m)`.
- For lengths 30 through 37 the complete same-column short and long
  normalization reserve pays the repair; no separate per-long-edge raw
  weight claim has been introduced. The bound at 30 remains `151/153`.
- The enlarged union is exactly R51 section 14.3 plus the two stated
  domains, together with all originally qualified R21 rows. Each affected
  actual direction combines its loss once. Every unchanged competitor
  retains its complete original W and its actual physical column. No
  private type budget or duplicate normalization surplus is claimed.
- The finite evidence is accurately described as two named graphs and
  three complete physical columns. It is distinguished from the
  unbounded analytical proofs. The earlier weaker draft and failed
  implementation history remain identified as such.
- The finite/algebraic Lean contracts are not presented as encodings of
  graph legality, original-K classification, source identity, complete
  graph columns, the analytical source union, or the main conjecture.
- Section 16 is the current remaining obligation: a C4 meeting the core
  with one arbitrary long circle and genuinely qualified positive short
  loss. Other uncovered short profiles remain open. No necessary R36
  relay, complete direct-column failure, or deficient full-I cut is
  asserted.

The two historical corrections and the unknown notation-loss cause are
reported consistently with the sealed issue audit and correction review.
The manuscript's Phase A approval of its unchanged mathematics therefore
continues to apply.

## 4. Publication and historical attribution

Every final document distinguishes the first checkpoint's eight inherited
successful workflows from the new R52 workflow. The local execution base
is `2992c94715d74d5e49a5c6c27bec47fa45407da3`; direct read-only inspection
of that Git tree confirms the new module is absent. The local result is
therefore correctly attributed to recorded source bytes rather than to a
successful R52 remote run on that checkpoint.

The text leaves the complete continuation's remote publication, exact
head/run/jobs, and artifact verification pending actual readback. This
review authorizes publication of the reviewed material; it does not
assert that those future actions or remote jobs have already succeeded.

The entire old R51-and-earlier tails are byte identical to their original
files at `fccb4745e281890f633c8ed183102ac2fa7dbec9`:

| Historical suffix | SHA256 |
| --- | --- |
| HANDOFF | `478165f393f7628d9dc7ef9e3c7d4eea8bc63d3d76f57ab272ddfdb5114346c3` |
| STATUS | `e956e2f3410913fc45dba1495272d3c1cdab3739dd4f3d28619e86e37341be4b` |

## 5. Mechanical evidence and preserved parser correction

[check_phase_b.py](check_phase_b.py) performs only hashes, text comparisons,
raw-output parsing and read-only Git inspection. Its completed execution
returned zero with 100 checks and 111 hashed inputs. The complete result
is [phase_b_checks.json](phase_b_checks.json). All 33 original sealed files
and all 18 Phase A sealed files matched their original manifests.

The first execution of this receipt-only helper stopped because its parser
treated the receipt's structured `{expected, actual}` hash record as a
plain string. That initial helper and its exact failure identification are
preserved as `check_phase_b_attempt001.py` and
`phase_b_check_attempt001.json`. Correcting that local parsing error was
the sole helper change; no input evidence changed. The second execution
is separately recorded. This was not a Lean failure or mathematical
counterexample and no existing verifier evidence was altered.

The approved final state is ready for the parent's already authorized
research-branch publication. Subsequent remote-CI attribution must remain
bound to the actual published SHA and its own retrieved evidence.
