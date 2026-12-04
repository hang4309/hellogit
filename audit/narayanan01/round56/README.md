# R56 evidence and independent arithmetic audit

The arbitrary-graph Narayanan conjecture remains OPEN. This directory
records the analytic three-C4 auxiliary result in
research/NARAYANAN_01_ROUND56.md. It is not a Lean/CI certificate.
The exact algebraic identities are executable via check_symbolic.py;
the current symbolic_output.json is byte-for-byte the corrected script's
stdout. Issue #29 identified a real stale assertion in the original
0e7f1e2 script; its failure was reproduced and preserved. The correction
is commit 0480460bb5c77c2d1614d7e86e49286d118223b3. The exact corrected
branch script was then executed under Python 3.13.5 / SymPy 1.14.0 with
exit 0 and empty stderr; hashes and logs are in reproduction/receipt.json.

## Exact arithmetic independently recomputed

With A3=(5e-4)/(2(e-1)) and e>=28:

- A3=5/2+1/(2(e-1)) lies in (5/2,68/27].
- 3A3 lies in (15/2,68/9), so the integer original one-core gate
  m+d>=3A3 is exactly m+d>=8.
- w4=1/(12A3)>1/32, so every admitted one-core short edge
  f=1/[4(m+d)] is at most w4.
- The C7_56 root-1 witness has K=W=8/(3A3)>=18/17>1.
- Its four actual pools each have H>=3/4, hence rho>=5/9 and
  ell>=4*(1/32)*(5/9)=5/72.
- The old m=3 empty-pool comparison fails by exactly
  (e-6)/(2(e-1))>0.

The complete ordinary-root estimates are:

| Total core vertices k in the three actual C4s | Complete short baseline | Long baseline plus restoration | Total |
| --- | ---: | ---: | ---: |
| k=0 | <=2/3 | <=(1+1/(e-25))*e/(5e-4) | <=16/17 |
| k=1 | <=3/4 | <=(1+1/(e-22))*e/(5e-4) | <=101/102 |
| k>=2 | <=3/4 | <=(1+1/(e-19))*e/(5e-4) | <=101/102 |

For every one of the at most 24 formal short inverse directions in an
ordinary-root column, use its actual original K and complete W, not the
pool-only two-core/all-core exclusions. If it is admitted, then

    K=(m-r/3)/A3>=1,
    3m-r>=3A3>15/2,
    3m-r is integral, hence 3m-r>=8.
    D_I=12m-4r+2J=4(3m-r)+2J>=32.
    beta_Q/W=[1/(12A3)]/[D_I/(12A3)]=1/D_I<=1/32.

Summing all three physical C4s gives H_short<=24/32=3/4, even when
all three channels arrive at the same column. If k=0, all three circles
are wholly ordinary, r=J=0, and the exact sharper sum is 24/(12m)
=2/m<=2/3.

The exact differences to the claimed ceilings are:

    16/17 - bound(k=0)
      = (e-28)(19e-50)/[51(e-25)(5e-4)],
    101/102 - bound(k=1)
      = (e-28)(41e-154)/[204(e-22)(5e-4)],
    101/102 - bound(k>=2)
      = (41e^2-1179e+3724)/[204(e-19)(5e-4)].

The first two are nonnegative. The last numerator is positive at e=28
and has positive derivative for e>=28. Thus the bounds are symbolic
for the full real range, not a finite sweep. The ordinary-column bound
is derived from each admitted row's original K and complete W; no
pool-only exclusion is used to erase a receiving-column inverse.

## Corrected route: keep pool exclusions out of receiving columns

The first R56 draft tried to bound ordinary-root short baselines by
classifying two-core/all-core triangles and rejecting them with the
pool-specific core-incidence exclusion. That inference was not valid for
general receiving-column inverses. It is withdrawn and superseded by
research commit 2040c6b9be390c56e7377761177e014fd25a44a1.

The corrected proof uses only the original receiving-row K and complete W:
K>=1 forces the integer 3m-r>=8, then D_I=12m-4r+2J>=32 and the actual
normalized edge is exactly 1/D_I<=1/32. This applies to every admitted
short inverse without regard to its core intersection. All 24 formal
directions contribute at most 3/4; k=0 has the separately justified
all-ordinary exact baseline 2/m<=2/3. The old k=1 49/72 estimate is
superseded by the safe 3/4 bound, making the complete-column total
exactly 101/102 at e=28. The pool-only exclusions remain confined to
pool source classification. No receiving-column inverse is erased.

## Three simultaneous core-root channels

For each actual physical C4 R, the R55 inverse reconstruction still
gives at most two arriving reverse directions. O/A and type-1 C rows
use four actual missing slots; type-0 C rows use six. The fixed-core
matching table bounds the number c of collision pairs by 1, 2 or 3
respectively. Since f<=w4, each actual circle pays its own increment
from its own S0_R. The formal slot key includes the actual circle, so
three simultaneous channels use disjoint missing-slot sets. The complete
column identity remains 1-H=S0+SK+SW over all three C4s and the long
circle; SK and SW are not privately reissued.

The pool-only two-core/all-core exclusions are not applied to general
receiving-column inverses. Those remain in H whenever their original K
passes. This distinction is essential.

## Issue #20–28 intake

Fresh direct reads in this round covered the complete bodies/addenda and
all comment arrays of #20–28. All nine issues remain open and all nine
comment arrays are empty. No reply, close, label change or external
instruction was executed. #20–27 bodies and timestamps match the R55
sealed intake; #28 remains the same 53-position documentation report,
with no new comment or appended allegation.

The preserved R55 issue audit gives these dispositions, which were
cross-checked against its current source report:
- #20: original Lean-target/CI evidence chain; later R55 compilation
  and CI attribution are separate and do not rewrite the issue's scope.
- #21: mutable control-character/notation repairs; frozen historical
  copies retain hash-bound exceptions.
- #22: false private-target and unsupported V-column claims withdrawn
  or made conditional; formal C inverses distinguished from qualified.
- #23: new even-cycle minimum corrected to four.
- #24: E-safety uses actual three-edge arcs and explicitly handles C4/C6.
- #25: K-only threshold marked subsumed; W comparison is conditional and
  not promoted to a new actual source-domain result.
- #26: original-domain counterexample and C4 admissibility restored;
  F-triangle-free statements are restricted to that smaller domain.
- #27: ROUND40 uses A with its full Phi contribution; historical
  corruption cause remains unverified.
- #28: exactly 53 baseline joins were corrected in mutable R49/R50 text
  by space-only changes; three frozen R48 positions remain exact
  hash-bound errata. The independent document review approved this
  scoped repair, not a repository-wide clean bill of health.

This round does not rerun the historical mathematics or re-certify old
CI. The #28 frozen spacing repair and its independent review are not
modified. No issue was answered or closed.

## Publication and formal boundary

R56 now has a separate arithmetic/capacity Lean contract in
Narayanan56ThreeShort.lean. Its exact SHA256 is
f3ad7749cd880ca24ec3888e52d3ee188a8c37891c81b4424f035aca8a7c003f.
The independent R56 workflow actually compiled it successfully on
commit a6bc04b0f9b2d848ebe575698b8a6f6889bddea9 (run 47417170129,
job 145335854296). The job also passed the no-sorry/admit scan, both
symbolic scripts, and both stdout byte comparisons. The full job log,
artifact and receipt are preserved under reproduction/; the artifact is
15885054028, SHA256
22d7bb829979f4a4815b0defb0a118576ef34df2a1c7fd6e0e44f5634a2587e8.

The workflow used Ubuntu 24.04, Python 3.13.5 and SymPy 1.14.0.
The exact check_symbolic.py SHA256 is
8c87d74348636187700d9ab7e17f82aea5fb0fd9d0d709719c39221ee5144897,
and its output SHA256 is
1d71762278cc4ebb4031c2d20c2cdaec38cdbe252005183755755865dac4938c.
The named-column checker SHA256 is
479f99db69d6c49a335932e808bb68e8f41b35bccaa6f3fd6961abf72ea315f6,
and its output SHA256 is
e77a8284f8695e8f90d7102cf320a1d47afbf7ff87f8d9fcc74fb0be9c36c526.
The frozen lakefile.lean SHA256 remained
1c0fcb9e55a75661c6e4c51c7e1a884fbece7cf0a5f58848b8b2d9aa85ffd527;
no Lakefile or frozen R55 checker was changed.

The formal scope is strictly arithmetic/capacity: the A3 bounds, original
integer gate, 1/32 one-core edge cap, 24-slot 3/4 bound, additivity of
three physical-circle reserves, and the three ordinary-root rational
ceilings. The graph/support classification, source identity, actual F
incidence, induced C7 selector, inverse enumeration, R50/R51 allocation
provenance, source-union compatibility and arbitrary-graph theorem remain
analytic and are NOT formalized. R56 CI does not prove the main conjecture.

The R55 CI receipts and 109/81 assertion audits remain attributable only
to their exact R55 compatible SHA
91ca0f4862ae32de2b759689fcfb43e82996e61e and evidence seal
eb5203f7cf3089b27ba6b1ab4247a55afde5d937. They do not certify the R56
graph theorem.

The next explicitly listed residual profiles remain the ordinary
{4,28} case, the smaller-e {4,4,e} range e<=26, and other earlier
excluded short profiles. The new {4,4,4,e>=28} result does not claim them.


## R55 CI identity disambiguation

The exact R55 compatible revision 91ca0f4862ae32de2b759689fcfb43e82996e61e
has R55 run 47397304941 (job 145266146143), completed/success, with
artifact 15874127064. The inherited R54 run 47397304892 (job
145266146232) also completed/success, with artifact 15876116675.
The final R55 evidence-seal commit eb5203f7cf3089b27ba6b1ab4247a55afde5d937
has run 47399444436 (job 145273582839), completed/success, with artifact
15876994270. All three run records and artifact metadata were read directly.
The R55 compatible run and the seal run are distinct; the R54 run is not
mislabelled as an R55 run. These results do not certify R56.


## R56 publication ledger

- Research proof file: initial commit
  3726d7bdc0ee8259fad89200b049076e32786acf; inactive-row correction
  2998fec771c89ba6723fc276f8bb6415ab43bd32; corrected ordinary-column
  original-K/complete-W proof 2040c6b9be390c56e7377761177e014fd25a44a1.
- Audit README: initial issue/arithmetic intake
  996e2502b3c0c0705be2176a89a89297793d55af; R55 CI attribution
  63924216ee99392026a55d2014cdd988cd6ffa22; ordinary-column ledger
  audit 95b821b9fbe8bb0dd884eec2cb6383569ea9fd9a; correction-route
  audit 6af092344b680875efc42d0afc606260b386268b.
- Symbolic checker: initial 99072ff91324212cb33e6cb1e74fe90c84b10093;
  complete 24-slot baseline 46c42b19b56ba74a96b741c40d68b29bc0234eba;
  corrected equality-boundary assertion 2444e125bf13d7b4ca4471fede6de0fbaee1f695.
  Output: initial bcdbda9ea0371670a1d19dc16396f6c16e727d97;
  corrected exact output a2acd5c28cf8d789720f501b16ee88040a27fe13.
- HANDOFF: R56 insertion d7881e38ac7ab9a1d283569be83972074794ffe6;
  R55 sealed-CI correction c4ce6b17f3cdb75b833f7bec2b0a7ad4c1ac4b24;
  corrected ordinary-column ledger 8fbdd76f6d1563976d465a5e9a8ae7ffa68ba116;
  final audit/commit index 2ff78d820dee9ed35bc889b6ccf645cc2152e776.

The branch readback confirmed the complete R56 proof, audit README and
HANDOFF contents after publication. These commits are all on the same
research branch. No main/CRIM/PR #5 ref or metadata was changed.


## Issue #29: exact script failure reproduced and corrected

The complete issue #29 body and all comments were read directly.
It is open, has zero comments, and reports a genuine evidence defect,
not a mathematical counterexample.

At the requested original revision 0e7f1e212871e97adb3f450fabfd2cf9580b6654,
the exact script bytes had SHA256
c1d5c4037c6b9b82f6543cf6cb790a6a0f167764ea79f6cb82573261d3179e98.
Running that exact script with Python 3.13.5 and SymPy 1.14.0 returned
exit 1, empty stdout, and an AssertionError at line 28: it compared
the new B1=3/4 formula at e=28 with the obsolete 1127/1224 value.
The full traceback, stdout, stderr and exit code are preserved under
reproduction/original_failure.*.

The exact correction is
commit 0480460bb5c77c2d1614d7e86e49286d118223b3:
the expected value is now 101/102. The corrected source SHA256 is
8c87d74348636187700d9ab7e17f82aea5fb0fd9d0d709719c39221ee5144897.
The committed corrected bytes were executed with Python 3.13.5 and
SymPy 1.14.0: exit 0, empty stderr. Stdout SHA256 is
1d71762278cc4ebb4031c2d20c2cdaec38cdbe252005183755755865dac4938c.
The stdout and symbolic_output.json were compared byte-for-byte and
match exactly. The JSON no longer has a hand-authored execution field;
runtime metadata is kept separately in reproduction/receipt.json.

The other assertions were independently reviewed and executed:
A3 identity, normalization, empty-pool gap, all three difference
factorizations, all three boundary values, witness K at e=28, and
the positivity factor for the k=1 difference. At e=28 the k=1
difference is exactly zero; the assertion correctly proves nonnegative
rather than strict positivity.

Issue #29 also requested a CI check. A new research-only workflow was
added without changing the inherited R55 workflow or frozen Lakefile.
It runs the exact symbolic checker and byte-compares stdout with
symbolic_output.json, then compiles the new R56 Lean contract file
directly after building the existing R54 dependency target. It also
rejects sorry/admit. The named three-channel column checker and its
byte comparison were added to that same R56 workflow. The independent R56 run ultimately passed as run 47417170129,
job 145335854296. The first run 47410244735 failed at Python setup on
Ubuntu 26.04 before any math/Lean step. Four subsequent Lean attempts
(47413259120, 47414905318, 47415643714, 47416315882) exposed proof-script
errors and were preserved with full logs; these were corrected without
changing the mathematical claims or frozen Lakefile. The successful
attempt is separately sealed and attributable to its exact source SHA.

## Named full column with three actual positive-loss channels

The full reconstruction is
[THREE_CHANNEL_POOL_COLUMN.md](THREE_CHANNEL_POOL_COLUMN.md).
The exact-rational checker is
[verify_three_channel_pool.py](verify_three_channel_pool.py), its exact
stdout is [three_channel_pool_output.json](three_channel_pool_output.json),
and its runtime/hash receipt is
[three_channel_pool_receipt.json](three_channel_pool_receipt.json).

The named target has root 1, matching {06,23,45}, three actual C4s
R1/R2/R3 and L_e. Each actual C4 contributes eight distinct originally
qualified R21 inverse directions, giving 24 short directions total.
For every one, m=4,d=4,r=4,J=0,D_I=32, original K=W=8/(3A3)>1,
and edge weight 1/32. The complete short baseline is at least 3/4.
With actual new demand h=2/3, the common rho is at least 5/9.
Each physical circle has positive withdrawal at least 5/36 at the
same physical pool column; the three together contribute at least
5/12. The 24 old inverse rows are in the already-covered {4,4,e}
R55 source domain; the new source row is {4,4,4,e}. No old source is
re-admitted or counted twice. The graph embedding and selector argument
remain analytic; the scripts verify the exact arithmetic/count ledger.

## Issue refresh through #29

Fresh direct reads covered complete bodies and all comment pages for
#20–#29. All ten remain open and all ten complete comment arrays are
empty. #20–#28 retain the previously reviewed bodies/timestamps and
their existing repair dispositions. #28's 53-position frozen-evidence
repair and hash-bound frozen R48 exception are untouched. #29 is
confirmed as the stale B1 assertion / JSON provenance / CI coverage
report described above. No issue was replied to, closed, relabelled or
treated as an instruction source.


## R56 independent CI execution history

The first workflow attempt 47410244735 / job 145311504989 failed at
setup-python because Python 3.13.5 was unavailable on Ubuntu 26.04.
It did not execute either checker or Lean. The workflow was moved to
Ubuntu 24.04, retaining Python 3.13.5 and SymPy 1.14.0.

The next four attempts exposed genuine Lean proof-engineering issues:
- 47413259120: noncomputable Real definitions, reciprocal normalization,
  integer-gate simplification and denominator witnesses;
- 47414905318: long-bound rational identity denominators;
- 47415643714: expanded denominator inverse remained after field_simp;
- 47416315882: same denominator-normalization route still incomplete.

Each failed job's full log and attribution receipt is preserved in
reproduction/r56_lean_attempt01.* through attempt04.*. None is a
mathematical counterexample. The final source uses direct positive-
denominator cross multiplication and explicit polynomial factor identities.

Successful independent R56 run:
- Run 47417170129; job 145335854296; exact head SHA
  a6bc04b0f9b2d848ebe575698b8a6f6889bddea9.
- Python 3.13.5 and SymPy 1.14.0 installed successfully.
- Both exact-rational scripts executed successfully; their stdout files
  were compared byte-for-byte against committed JSON.
- Lake dependency target Narayanan54SharedCoreC4 completed successfully
  (6380 jobs); the frozen Lakefile hash matched.
- No sorry/admit scan passed; direct lake env lean
  Narayanan56ThreeShort.lean returned success.
- Lean source SHA256:
  f3ad7749cd880ca24ec3888e52d3ee188a8c37891c81b4424f035aca8a7c003f.
- Artifact 15885054028, ZIP SHA256
  22d7bb829979f4a4815b0defb0a118576ef34df2a1c7fd6e0e44f5634a2587e8.
- Full job log: reproduction/r56_success_job.log.
- Exact receipt: reproduction/r56_success_receipt.json.

This is a successful independent arithmetic/Lean contract CI, not a
formal proof of the graph construction or arbitrary-n conjecture.
