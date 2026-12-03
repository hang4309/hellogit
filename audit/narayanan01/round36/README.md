# ROUND36 evidence: one joint residual table, real shared columns, and a repaired cap cut

Date: 2026-12-04 (UTC+8).
Research branch: narayanan-01-20261201.
Starting remote and local commit:
a97010718ab3c9b8600b41ffe8529f49418384ef.
Starting tree: 45c1c2c275d09f4bc1a5aba92c4d957f91a8746c.

The arbitrary-\(n\) symmetric 0/1 Narayanan inequality is **not proved**.
The complete analytic deliverable is
[ROUND36](../../../research/NARAYANAN_01_ROUND36.md).
Its final SHA256 is
fee706fcdc15583e79548846d4e54c6d4222935cace7e763a93a5e86b698196a.

## 1. What was established

| Result | Exact scope | Evidence |
| --- | --- | --- |
| Joint residual cut | A finite actual-row/actual-column table, normalized old units, fixed outside traffic and stated legal edge ceilings | ROUND36 §§2–3; independent residual derivation |
| Direction split and deduplication | The two directions of a canonically selected ROUND25 induced odd support, with 0/1/2 missing actual rows | Target recovery and explicit splitting |
| Structural partial repair | Selected same-spectrum I-table; every incident qualified row has one triangle with two matching-complete vertices; \(m\ge4\), arbitrary E and odd \(k\ge5\) | Explicit simultaneous residual flow in ROUND36 §4 |
| Theta family and real relay | \(b\ge3,n=8b+23\); all actual ROUND25 groups and all qualified I pool ancestors | Complete analytic inverse/qualification inventory, plus named \(b=3\) diagnostic |
| Fixed-cap failure | Actual F with nine-vertex core, two bridged C4s, four bridged C5s; \(Y=\{s_v^+\}\), demand \(1/2\), cap RHS 0 | Literal graph, actual rows/columns, original K gate |
| Complete repair of that graph | Eight affected actual rows per spectator context; all qualified I and all ROUND25 rows; every shared target charged once | Analytic three-type outside ledger and exact rational diagnostic |
| Unbounded three-pool extension | Any even number of bridged induced odd satellites, each length odd and at least five | Bridges force the same core cover; orientation identities are retained |
| \(V-H\) identity | Every actual odd cycle and borrowed pair, before the output-direction factor two | Algebraic proof; finite binary checks are only diagnostics |

The fixed-cap counterexample is **not** a joint Hall counterexample.
The 37-vertex graph already admits the original normalized I table plus
uniform new traffic, with maximum pool load \(29/60\). The repaired table
is nevertheless a fully checked example of several pools sharing actual
old rows and actual replacement columns. No strict source-domain separation
from every prior successful-group criterion is claimed.

## 2. Files and roles

| Artifact | Role |
| --- | --- |
| RESIDUAL_CRITERION_REVIEW.md | Independent derivation of exact residual cuts and scope; not a graph-feasibility claim |
| POOL_STRUCTURE_REVIEW.md | Exploratory theta construction, all inverse identities, conservative \(m\ge5\) full-clear theorem, real pool relay |
| AUGMENTATION_REVIEW.md | Exploratory three-pool actual graph, original K gate table, fixed-cap failure and complete repair |
| AUGMENTATION_exception.py | Author diagnostic for exactly the named 37-vertex graph and its 138 displayed columns |
| AUGMENTATION_exception.json | Frozen observed author diagnostic output, including the exact F edge list |
| public_exception_run.json | Primary agent's direct rerun; byte-identical to the author output |
| FRESH_VERIFICATION.md | Fresh-context independent verification, severity findings and revision/hash record |
| FRESH_REVIEWED_DRAFT.md | Frozen original reviewed draft, hash cf2e6dd..., retained only as execution provenance; the current proof is the research file |
| FRESH_SHA256SUMS.txt | Verifier's handed-off hash manifest, independently rechecked by the primary agent |
| FRESH_diagnostic_executed.py | Byte-preserved independently written script used for the recorded mathematical run |
| FRESH_diagnostic.py | Rerunnable final-manuscript hash gate; the report identifies its limited gate-only update |
| FRESH_diagnostic.log / FRESH_diagnostic.json | Recorded independent mathematical run and full exact-rational observations |
| FRESH_author_exception_run.json / .stderr | Verifier's actual run of the public author script |
| ISSUE_AUDIT.md | Primary agent's item-by-item direct checks of #20–#26 and actual documentation repairs |
| issues_20_26_snapshot.json | Full issue bodies/appendices and all comment collections |
| prepublication_readback.json | Final recorded issue/ref/PR check |
| check_integrity.py / integrity_checks.json | Protected bytes, source/configuration boundaries, mutable markdown and changed-path checks |
| SHA256SUMS.txt | Final root-relative hashes, excluding the manifest itself |

The exploratory reports are not labelled independent certifications of the
parent manuscript. The verifier began without drafting history, verified the
handed-off manuscript hash before reading, independently rebuilt the directed
objects and rational ledgers without importing the author script, and actually
ran the public script. This is same-model role-separated verification, not a
human review or a Lean proof.

Two scope clarifications were incorporated after review: missing-block caps
require an unspent original-baseline resource ledger; the structural theorem's
same-spectrum current table consists exactly of the selected normalized I
rows. Arbitrary frozen same-spectrum traffic belongs to the general criterion,
not to the unmodified structural formula. The final proof hash above records
those clarifications.

The final independent verdict found no P0 or P1 defect within the stated
domains. The two scope findings and the allowed-edge indexing clarification
were P2 and are resolved in the final proof. The primary agent independently
checked the handed-off report/manifest hashes, ran the verifier manifest check,
and read the report before publication.

## 3. Actual computed observations

### 3.1 The author diagnostic and the primary rerun

From the repository root:

    python audit/narayanan01/round36/AUGMENTATION_exception.py

The observed output has SHA256
64ae18240ce5ab304f45bbb9da27733d3b17d7f7fdad9d5b08ed50b2197a5eac.
The primary rerun matched that output byte for byte.

It constructs one simple undirected F on 37 vertices, with 58 F-edges.
For fixed spectator directions:

- 18 actual two-direction new groups and 90 distinct pool columns;
- exactly eight affected actual old rows, all \(K=W=1\), with 24 I outputs each;
- two rows with 12 collision/12 outside outputs, six rows with 8 collision/16 outside outputs;
- 48 outside columns, with complete original I inverses reconstructed and filtered by K;
- 90 pool baseline loads: 54 zero, 36 equal to \(1/12\);
- all 90 pool loads after repair: \(2/5\);
- 36 outside final loads \(1/8\), and 12 outside final loads \(7/24\);
- an actual shared column with eight formal inverse identities, four qualified;
  baseline \(1/6\), total increment \(1/8\), final \(7/24\);
- the actual singleton-row missing-cap cut: \(1/2>0\).

The counts are actual directed columns, not operation slots that were assumed
distinct. Cyclic rotation is identified and reversal is retained. Spectator
directions are fixed in this script and handled analytically in the proof.

### 3.2 Independent named-graph diagnostic

The independent verifier used successor-arc representations, rather than the
author's rotated vertex tuples. Its actual run records:

- 16 C4 adjacency words, checking both single-missing exclusive claims and
  double-missing claims;
- 1,088 fixed local \(V-H\) binary cases, with the output-direction factor
  checked separately;
- 16 target-set cuts of a small rational network compared with direct
  minimization over group/old-row cut sides;
- all 64 spectator contexts of the one F37: 1,152 groups, 5,760 pool columns,
  3,072 outside columns, 512 affected actual rows and 38,400 formal inverse
  incidences;
- all 128 spectator contexts of the single theta \(b=3\) graph: 1,536 groups,
  16,896 pool columns, 4,352 qualified actual rows meeting pools and 128
  explicitly embedded relays.

These are named-graph identity checks, not a sweep over graph orders or a
proof by parameter extrapolation. Different spectator contexts are disjoint
actual directed identities. The analytic proof, not this finite expansion,
establishes arbitrary b, m, odd count and spectator lengths.

The independent run pinned the pre-clarification proof hash
cf2e6dd89a93a8b32d28c54d20ff1d348e971c6ba5b0a053bb255a0e9c122f3b.
The final hash fee706fcdc15583e79548846d4e54c6d4222935cace7e763a93a5e86b698196a
was then verified and the two changed scope paragraphs plus the explicit
allowed-edge sum index were re-read. The
mathematical constructions and diagnostic assertions were unchanged.
The verification report identifies the executed-script hash separately
from the final rerunnable hash-gate version; no mathematical rerun is implied
by a gate-only check.

## 4. Failed routes and the first unresolved obligation

The following are recorded failures or limitations, not hidden assumptions.

1. A universal nonlanding assertion is false: two actual induced theta
   supports arise from different borrowed pairs of the same old row.
2. Preclearing plus the fixed missing-block cap may give zero outside supply
   even though unused capacity exists in other even-cycle channels.
3. For a cone row with \(d=3\), full clearing cannot be justified merely by
   the coarse cap estimate at \(m=4,c=3\): \(2m-3-c=2<c=3\).
   The new theorem uses the smaller **partial** withdrawal.
4. A no-four-consecutive-root-neighbors sufficient rule already gives direct
   slack in its tested domain; it is not evidence that augmentation is needed.
5. \(V-H\) is an exact degree identity. Its contribution already belongs to
   the old row and cannot be spent again after normalization.
6. The structural flow depends on two matching-complete triangle vertices.
   General longer odd cycles or triangles without that property may lack
   the required legal outside reconnections.

The next target is the true joint residual criterion (36.4), or unrestricted
Hall (36.5)/(36.6), on an actual non-cone source union with its complete current
traffic. A restricted cap failure is not a solution or refutation of those
general inequalities. General F, remaining negative sources, k=3, nonempty
residual paths outside prior conditional domains, and the main conjecture
remain open.

## 5. Issue audit and publication boundaries

At 2026-12-03 19:01:17 UTC (2026-12-04 03:01:17 UTC+8), the prepublication
read confirmed:

- research HEAD still a97010718ab3c9b8600b41ffe8529f49418384ef;
- latest issue #26; #20–#26 all open, all comment collections empty,
  all bodies and appendices byte-identical to the initial direct reads;
- main f82d7321cad795548e12c22adcfe503092250e91;
- CRIM branch crim4-staircase-sg-20261129 at
  e9800af1bcff47dffb8afcf181f580f859370f96;
- PR #5 open, Draft, unmerged.

The valid new document edits are two local historical-resolution notices
for stale ROUND16 HANDOFF paragraphs and repaired math delimiters in the
old ROUND23 summary. The ROUND35 source-domain corrections are retained
as prior results, not presented as this round's endpoint.

The 16,943-byte HANDOFF main-history block stays byte-identical, SHA256
23c169a82185229bf2aecb67f4e7d85086ac63119b4b66129a9811c2053699c4.
Main.lean, Narayanan01.lean, lakefile.lean and lean.yml are unchanged.
The Narayanan01.lean SHA256 remains
7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9.
All four frozen control-character audit snapshots are unchanged.

**No Lean, Lake or CI was run.** The unchanged statement module does not
formalize these graph or flow theorems; #20's build/CI evidence gap remains
open. No issue comment/closure, main/CRIM/PR #5 write, reset, force-push or
unrelated external contact was performed.

Publication is a fast-forward on the research branch with the actual parent
SHA checked at update time. The remote commit/tree and delivered text are
read back after publication; the returned SHA is reported in the final
user response.
