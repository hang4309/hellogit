# Original M34 publication-only binding verification

## Verdict

**ACCEPT the publication byte/scope binding for the exact core manifest
below.** No blocking publication-integrity, current-navigation, or scope
defect was found. This is a publication-only judgment. It performs no new
mathematical verification and does not alter either earlier mathematical
decision or seal.

Core manifest:

`audit/crim4_q_m34/publication_core_manifest.json`

SHA-256:

`a7d58b54719ea12da0a1decd6df57811f0416a2fc4b2d03ac8143e0f82d3fb7c`

The checked repository HEAD was exactly the accepted input
`9b1535a18da79a7b65d1c0bd6d3033e035957f87`. The checks concern its local
publication candidate, not a claim that a remote commit has already been
published. Later declared publication evidence and the final acceptance
object may be appended under the stated final-payload gate; those future
objects are not retroactively included in this fixed 197-file core.

## 1. Exact file set and hash coverage

The verifier checked the supplied manifest SHA-256 before reading it.
It then independently recomputed both byte length and SHA-256 for all
**197** entries. Every entry matched; there were no duplicate manifest
paths, missing files, or symlinks substituting for regular artifacts.

The actual Git change set was compared as a set with the core paths plus
the core manifest itself. The two sets are exactly equal:

| Observed set | Count |
|---|---:|
| Files bound by core | 197 |
| Core manifest itself | 1 |
| Actual total changed/new paths | 198 |
| Modified tracked files | 4 |
| Untracked publication files, including core manifest | 194 |

The only modified tracked files are:

- `HANDOFF.md`
- `research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md`
- `research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md`
- `research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md`

There is no unlisted working-tree change and no core entry that is absent
from the actual publication change set. The full observed file/hash list
and tracked diff are retained with this verification record.

## 2. Published proofs bind to the independently reviewed bytes

Both published proof titles are unchanged. Their differences from the
frozen manuscripts are confined to the initial current
status/review/navigation paragraph. The new paragraph links to the M34
audit and current Q §27 and labels the preserved author-review statements
as historical provenance.

For each proof, the byte sequence beginning with the exact marker
`**Fixed accepted input:**` is identical to the frozen author copy and to
this verifier's own original mathematical input. This comparison is direct
byte equality; it does not rely on the coordinator's diff claim.

| Proof | Frozen SHA-256 | Published SHA-256 | Unchanged body bytes, including marker |
|---|---|---|---:|
| Main original M34 | `97e9566a142fbfbe0b6a63084ade6f4f23620addfff38b8cb3c9141b79632ff8` | `8f7bb04eebcf51448a11649c41a383479cd86728712e491ef99f0a8726316e28` | 30,868 |
| Terminal supports | `4d3af4d27a7f18ecbb632c6c2f7a086b8b71aaf1418ff1814d097e94d971bd25` | `e73d85f6cba4d2c332caa5187d696e02fdd56cc968a6e97e93eb21b84b0d5cf8` | 14,194 |

The unchanged body hashes are respectively

`ef6ed14ccff08ad0e4bd67426dd2c10e01eab19da1ae78fa0aee74d227b0a6cd`

and

`2bf744e10b1a079dc03cc6b68da5d1987a10d22307a6f149089367e735f8c3a7`.

The separately archived `proof_bindings.json` agrees with the core's
binding map. Its published/frozen object hashes and the archived
publication diff are consistent with the observed changes.

No mathematical checker, accepted theorem program, DFA extractor, or SG
routine was run for this comparison.

## 3. Historical bytes and current scope

The actual root `HANDOFF.md` historical tail begins at the marker

`## 以下完整保留原有总交接（历史快照）`.

Including that marker, it is exactly **17,004 bytes**, has SHA-256

`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`,

and is byte-identical to the corresponding tail in the fixed accepted
commit. This is the actual repository-root handoff, not a newly created
substitute.

Additional preservation comparisons establish:

- Q Sections 1–26 are byte-identical to the fixed accepted version.
- Q's research-hygiene body is unchanged; only its section number changes
  from 27 to 28 to make room for the new §27.
- The proof plan's entire prefix before its current-checkpoint section is
  byte-identical to the accepted version.
- The original eighteen-child parent note's `**Status:**` paragraph and
  all following proof body are unchanged. Its current navigation alone
  points to the new §27 and updated remaining list.

The current root handoff, Q header and §27, plan checkpoint, parent-ledger
navigation and new audit index consistently bind to the prior sealed
mathematical decision. They identify the current two-right-ones tuple
`L=(1,1,2,1,1,d,1,1)` and close **only original M34**. The ten reply-summary
rows in Q §27.2 were compared with the already sealed L ledger as stored
data; no move was reapplied and no value recomputed.

| Domain | Closed | Still open | Exact remaining rows |
|---|---:|---:|---|
| Odd d>=5, including selected d=5 | 13 | 5 | D3, D4, D5, M23, M45 |
| d=3 | 12 | 6 | D3, D4, D5, D7, M23, M45 |

The d=3 original D7 remains `(1^6,2,1,1)`. The current navigation does not
identify it with a terminal-zero support or with an older same-letter
family. Parent SG=2, general Q exclusion, exact Q=3 and the staircase
conclusion remain expressly unproved. The research branch and Draft
boundary are retained in the current instructions.

## 4. Current navigation and audit links

The verifier checked **53 local link occurrences**, including fragment
targets, across these current surfaces:

1. Root HANDOFF above the preserved historical-tail marker.
2. The proof plan's current-checkpoint section.
3. Q's current header and new §27.
4. The original-parent note's current navigation.
5. Both complete published proof files.
6. The new M34 audit index.

Every checked target exists, and each explicitly referenced local heading
fragment resolves. The new proof-to-audit links and all new §27 navigation
anchors are valid.

The scope intentionally excludes the root's preserved historical tail,
whose two preexisting missing navigation targets remain historical
documentation matters. It also excludes rewriting relative links inside
raw archived accepted/source manuscripts: their exact historical bytes
are being preserved. Neither category is a new proof dependency or a
reason to modify a mathematical seal.

HTTP(S) references were recorded as external URLs, without making network
calls. The later `publication_acceptance.json` and declared publication
reports are future additions outside this frozen core; this check does
not pretend those absent future objects were already examined.

## 5. Sealed report and execution-archive binding

All **53 archived Verifier files** are byte-identical to their original
files in the verifier's stopped support and main trees. This includes the
reports, inputs, source snapshots, machine ledgers, all original execution
records, the failed first AST-extraction attempt, and both seals. Each
member of each original checksum manifest was rehashed for integrity only.

The original support manifest remains

`70782a5fcdb6b50b3535602c7d1a159523ce9c8028231b3f43413a3ddbd5d6b9`,

and the original main manifest remains

`1da1e438014caed04fcc2ded6f3d7d7413e5dca6badf865042373dabde1e13a4`.

The verifier also independently recomputed the archived members named in
the other roles' stopped seals:

| Seal or manifest | Bound artifact entries checked |
|---|---:|
| Reviewer auxiliary seal | 17 |
| Reviewer main seal | 35 |
| Main-author artifact manifest | 25 |
| Root-author short-support manifest | 29 |
| Terminal-author manifest | 14 |

The Reviewer seals overlap in their inherited members; these figures are
per-seal obligations and are not advertised as disjoint files. The
main-author seal's manifest hash and artifact count also match its actual
archived manifest.

All four report entries in `accepted_reports.json` bind to the appropriate
archived role report and the exact correct manuscript hash. Their report
hashes are:

| Role and scope | Report SHA-256 |
|---|---|
| Reviewer auxiliary | `81fb7f3f408faf62d3bf6b41f69a4b7c1106477a32b8fe5f96e3cf2e0ba85ca5` |
| Reviewer main | `9a8a07ba6ff6224ad13327ba9fd179b278e0b7569ae2143ab0ab369e9f2c0b54` |
| Verifier auxiliary | `35322647d39d08267d662fa5de92ebb3c6b2efcfeee40b464db76d16f09be53f` |
| Verifier main | `2f285e6318e84d987e52fede5da0f5ea562aa9789b9192c944b1f2bd785edbc5` |

The recorded source/output hash bindings and inner exit codes were checked
for 15 archived other-role execution records: three Reviewer attempts,
four root-author attempts, six main-author runs, and two terminal-author
runs. The original terminal `named_tables_v1.log` retains its original
raw-transcript format; it was not rewritten to imitate a later richer
metadata schema. Two root-author failures and the Reviewer's first main
failure remain visibly nonzero records. The verifier's own prior failed
AST attempt likewise remains unchanged. No archived script was executed.

These checks establish faithful publication of the original records. They
do not turn an author's successful run into an independent mathematical
grade, and they do not reinterpret a failed inner checker as a success
because a surrounding wrapper completed.

## 6. Post-decision exposure is separate from mathematics

Other-role seals, report scope text, author run metadata and some embedded
stdout were first read by this verifier during this publication phase,
after both of its mathematical decisions and manifests had been sealed.
The verifier also read the sanitized archived external-status records
locally to check that the publication index's branch, Draft and historical
workflow descriptions agree with those records.

None of this post-decision information supplied evidence for, revised,
or retrospectively strengthened the earlier independent mathematical
judgments. No new mathematical judgment is made here.

The verifier did not contact GitHub, a mailbox, or any other external
service. Static external records were checked for internal consistency,
not refreshed. A later remote branch/commit/tree/readback action belongs
to the coordinator's separately authorized publication workflow.

## 7. Actual publication-only executions

Both new checkers and their recorder were frozen and hashed before
execution. Exactly two publication-only checker executions occurred;
both exited 0. No failed attempt, revision, or rerun occurred in this
publication pass.

| Run | Frozen source SHA-256 | Exit |
|---|---|---:|
| `publication_001_core` | `40991905761f46839dbeb3a28fae275d55b5dbfd2c649867e85dd56b597b9bf2` | 0 |
| `publication_002_scope` | `c4718b6da1c90c9a98d7507b3a3a8cff84840e6aa93a3e95cc0dcf94503c6c4a` | 0 |

The recorder SHA-256 is
`ff625107206fcb7c8230516b1d6e53ce066860891ed8b1f9d39f2e794f26c492`.

The two runs started at `2026-11-30T12:26:54.532792+00:00` and
`2026-11-30T12:32:23.839968+00:00`. Their raw stdout, raw stderr,
UTC start/end, duration, return codes and before/after source hashes are
retained in `runs/`. Both stderr files are empty. The observation files
contain each checked file/hash, proof-body binding, local link, seal member
count, report gate and archived execution linkage.

The verifier wrote only inside its new `publication/` directory. It made
no repository edit, changed no old seal, sent no message through an
external service, and executed no mathematical program, old or new.
Acceptance here applies exactly to the fixed core SHA-256 stated above.
