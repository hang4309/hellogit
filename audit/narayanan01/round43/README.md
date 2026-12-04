# ROUND43 evidence: two-support theta, one complete common flow

Date: 2026-12-04 (UTC+8). Research branch: narayanan-01-20261201.
Actual starting HEAD: fa73944d2d500d151fa66d23f19114366a836f60.

Read [the main manuscript](../../../research/NARAYANAN_01_ROUND43.md)
and [the live handoff](../../../HANDOFF.md). The arbitrary-n symmetric
0/1 permanent/Hamilton-ordering inequality remains OPEN. The result is
the simultaneous R21/R25 auxiliary source union on the explicitly stated
double-C7 theta-plus-clique carrier, not all negative sources.

## 1. Strict analytic result and its first remaining obligation

For every even q>=2, join an ordinary K_q to the theta with common path
0-1-2-3-4 and closures4-5-6-0,4-7-8-0. Attach four C5 satellites, each
by one bridge to0, and put theta vertices first in the selector order.
ALL original-K-qualified R21 rows and ALL R25 rows admit ONE legal
unit-row/at-most-unit-column table, across BOTH supports and EVERY
residual even cover, actual tour and direction.

The proof classifies actual matching signatures with root exclusion.
A single-signature old direction has four pool outputs; a double row has
eight, with common root0,2 or4 and both branch pairs in its matching.
The eight losses use one row budget. Three exhaustive A/B/C repairs give
four or eight exits outside both pools. At each actual column, the selected
inverse blocks yield at most four or six increased directions in each
receiving R. A root-word zero in that SAME R supplies at least four absent
direction slots. Thus6h w_R<4w_R for h=2/7 pays the total increment.
The complete identity1-H=S_0+S_K+S_W retains all unchanged qualified
ancestors and their own full W. No support receives a private capacity.

Two unbounded examples, even N>=40 and q=7N-2, have whole-group direct
residual<7/4<2 for both supports and all actual tours. One combines two
support losses on each of two actual old directions. The other has four
different single-support directions increasing the same repair column.
Both have actual positive withdrawals and all seven old channels occupied.

The first next obligation is genuinely larger support overlap. With a third
short branch, the main §11 constructs real originally qualified rows with
two other-branch cyclic neighbors at the pool root, r26 and
K=(8L-52)/(L+1)>=1 for every odd L>=9. The present exhaustive recipe proof
does not apply. The common three-support table is left open; this example
is not claimed to have no exits, a positive overload, or a deficient cut.
Arbitrary F, K<1 sources, k3, other negative sources and nonempty residual
paths remain open. No unrestricted legal-I Hall failure is asserted.

## 2. Frozen author evidence

| Artifact | Role | SHA-256 |
| --- | --- | --- |
| Main manuscript | Integrated all-group proof and both unbounded witnesses | 63806bbe6360e949afab8773eed42c1dfa5e3e40a81d93d83996af8bc47ee7a2 |
| [COMMON_FLOW.md](COMMON_FLOW.md) | All-q/all-cover structural proof | a77271092bd0c978a3970f15fe70d80f6922e31ec5bb74b1d0ad1c6ea64711b2 |
| [SIGNATURES.md](SIGNATURES.md) | Actual signature intersections and weak-chain boundary; read with erratum | cb7436d7c5501c6d9b5f5db5700b656143e25cb6b25e0fc2ee2a9f02457762b3 |
| [WITNESS_ANALYSIS.md](WITNESS_ANALYSIS.md) | One actual row with both support losses | 77df0314d2001118fb555929dd3267236604ced37557884850863c14fd9bbf0b |
| [CROSS_SHARED_ANALYSIS.md](CROSS_SHARED_ANALYSIS.md) | Four distinct actual rows share one repair | 694664ead2fdc3f125272300dde3cb9a84af6fddbe731df8be0ceda73abf8996 |

Read [SIGNATURES_ERRATUM.md](SIGNATURES_ERRATUM.md), SHA-256
435aeba0cbad3bbe67a3a889c32a571d1bae69db3cdb52ba6b573d4917d9df24.
Frozen SIGNATURES §8 calls an additional cross-support edge potentially
marked. At its root7 target, block08 is legal and qualified but type1;
the final A-single recipe chooses type0 pair12, so that edge remains
unchanged baseline rather than a selected increment. Fresh review found
this precision issue independently. The main/common-flow proof does not
use the overstatement; the frozen note remains unchanged with this sidecar.

The [signature seal](SIGNATURES_SHA256SUMS.txt),
[original witness seal](WITNESS_SHA256SUMS.txt), and
[additional witness seal](CROSS_SHARED_SHA256SUMS.txt) retain exact author
code, results, commands, stdout, stderr and exits. Author operation helpers
adapt earlier author code; this is disclosed and is not independent evidence.

## 3. Actual executions, including the unsuccessful coverage attempt

| Execution | Exact scope | Observed status |
| --- | --- | --- |
| SIGNATURES_check.py | Fourteen fixed theta signatures and named q4 chain; no graph-order sweep | exit0, empty stderr |
| WITNESS_diagnostic.py | One N40,q278,n307 dual-signature witness, all current inverse channels | exit0, empty stderr,1.874s |
| CROSS_SHARED_diagnostic.py | One additional target and its eight withdrawal columns on the SAME N40 graph; disclosed author helper reuse | exit0, empty stderr,0.788s |
| ROOT_reproduce.py | Exact frozen WITNESS script copied to a separate output directory, not a new implementation | exit0, empty stderr; result byte-identical |
| FRESH_STRUCTURE_attempt1_check.py | First independent fixed q14 control selection | exit1 at the extra positive-restoration coverage assertion; exact code/traceback preserved |
| FRESH_STRUCTURE_check.py | Same q14 graph; representative key additionally records conflict-pair theta content and old theta count | exit0, empty stderr,10.160s |
| FRESH_WITNESS_reconstruct.py | Fresh independent original witness, one N40 graph | exit0, empty stderr,7.817s |
| FRESH_WITNESS_CROSS_reconstruct.py | Focused distinct-source control, same N40 graph and same independent verifier core | exit0, empty stderr,8.104s |
| ROOT_issue_checks.py | Real Issue26 control, exact rational checks and historical/document evidence | exit0; no Lean/Lake/CI |

The unsuccessful structural run completed its structural assertions but
selected no representative with positive restoration. The preserved failure
was the additional coverage assertion, not a discovered counterexample to
the common flow. The succeeding run changed the representative selection
on the SAME graph, retaining the operation, K, W, ledger and repair logic.
Its observed controls include nine genuine positive-restoration columns.
No further graph orders or optional sweep were run after sufficient checks.

The root reproduction record is [ROOT_REPRODUCTION.json](ROOT_REPRODUCTION.json).
It gives actual argv/cwd/timestamps, unchanged script hash, exact stdout,
empty stderr and byte equality of the author result. It is reproduction,
not a third independent implementation. Finite code is not an infinite proof.

The delivery-audit harness initially stopped with KeyError because the
signature author's execution hashes are nested under sha256, whereas the
other author records use individual fields. ROOT_integrity_attempt1.json
and ROOT_integrity_attempt1.py preserve that exact unsuccessful harness
version. The corrected checker reads each actual schema explicitly; no
mathematical fixture or recorded execution result was changed.
Its first final-manifest pass also exposed a path-resolution error for
the repository-root HANDOFF.md entry. ROOT_integrity_attempt2.json and
ROOT_integrity_attempt2.py retain that unsuccessful version and actual
traceback. The final helper distinguishes the repository-wide manifest
from audit-relative reviewer seals. Both are delivery-harness corrections.

## 4. Independent review and exact integration gates

Both reviewers started fresh, read original definitions and hash-verified
prose before reconstructing their own tests. Neither read/imported author
executable or result files. The witness followup reuses its OWN independently
written core and discloses that reuse. It is not another independent verifier
of that verifier. Root personally read both complete review trails.

- [FRESH_STRUCTURE_REPORT.md](FRESH_STRUCTURE_REPORT.md), SHA-256
  3277697010dea0cc2211f937ad89881bbee242ec7beaca31db532cc07a6c201a:
  all-parameter theorem and frozen main integration PASS; P0/P1 none;
  companion-note P2 resolved by the erratum. The independent q14 controls
  include5,968 actual directed seeds,455 complete repair inverse inventories,
  12,554 full row profiles and2,075 complete target ledgers.
- [FRESH_WITNESS_REVIEW.md](FRESH_WITNESS_REVIEW.md), SHA-256
  de7fe779199d6791d343f006a73250ef49f42c5d698562531e60650834b45619:
  original unbounded witness scoped approval;21 actual columns,11,632
  inverse slots/forward identities and11,316 complete row profiles.
- [FRESH_WITNESS_CROSS_REVIEW.md](FRESH_WITNESS_CROSS_REVIEW.md), SHA-256
  ae4f19df98bf38910b9852f1bf77a361063f14ab3ec392e314687b4a803ff577:
  distinct-source witness scoped approval;9 actual columns,4,960 inverse
  slots/forward identities and4,664 complete row profiles.
- [FRESH_WITNESS_INTEGRATION_REVIEW.md](FRESH_WITNESS_INTEGRATION_REVIEW.md),
  SHA-256669d0268df2ae5e222271277fc7503cc7175ef31a3df9785eafb165a390fb4f5:
  main §§8–9 exact fractions and §11 qualified open-obligation example
  checked analytically, with no additional graph execution.

The [structural integration gate](FRESH_STRUCTURE_INTEGRATION.json) and
[witness integration gate](FRESH_WITNESS_INTEGRATION_GATE.json) both name
the exact main hash above. The seals are
[FRESH_STRUCTURE_SHA256SUMS.txt](FRESH_STRUCTURE_SHA256SUMS.txt),
[FRESH_WITNESS_SHA256SUMS.txt](FRESH_WITNESS_SHA256SUMS.txt), and
[FRESH_WITNESS_CROSS_SHA256SUMS.txt](FRESH_WITNESS_CROSS_SHA256SUMS.txt).
They preserve the reviewed and actually executed bytes, not a later rewrite.

## 5. Exact named current-column checks

For N40,q278,n307 every retained old channel is included:

| Quantity | Dual-signature row example | Four distinct single-support rows |
| --- | --- | --- |
| Actual marked directions | 2, each with both support signatures | 4, two per unique support |
| Marked original K and complete W | 151/140 | 71/70 |
| Marked complete D | 604 | 568 |
| Complete repair H | 21730589/23903904 | 18253735/20468448 |
| True combined increment | 6149930009/8190150018043 | 6855491/4421523722 |
| Final load | 1179627756470045513/1296533508456279072<1 | 7394333599657/8277092407584<1 |
| S_0 | 1/70 | 1/35 |
| S_K | 0 | 0 |
| S_W | 64114073/836636640 | 8149501/102342240 |
| Qualified actual channel counts | 72+6*80 | 64+6*80 |

Both named sibling groups in the first example have whole direct residual
2349049959498239/4102090030158120<2. In the second example there are eight
distinct actual withdrawal columns, each with H=4448213/4856400>5/7.
In its created repair channel, complete W is71/70 on58 directions,
143/140 on4 and36/35 on2. All64 qualify at the same K=71/70, but their
different current weights MUST remain in H. The independent code checks
this variation, rather than assigning the marked rows' W to all ancestors.

The structural reviewer also exhibits true four-row/two-support sharing
across TWO actual C4 channels on its fixed q14 graph: H21/40,
S_0=3/8,S_K=0,S_W=1/10,Delta=1/168. Its separate weak-chain target has
ten qualified pool-ancestor directions but only two selected C directions
and Delta0, honestly distinguishing current occupation from restoration.

## 6. Raw records, issue audit and publication integrity

The full independent original ledger is preserved losslessly as
[FRESH_WITNESS_results.json.gz](FRESH_WITNESS_results.json.gz).
It decompresses to122,468,647 bytes at SHA-256
b253e18801402247e021823e3e71a6ff4674584cac483e87311c0d865f2323ea;
the deterministic gzip is3,001,272 bytes. The packaging record explicitly
records removal only of its redundant uncompressed duplicate.
The additional [cross ledger](FRESH_WITNESS_CROSS_results.json.gz)
decompresses to52,378,888 bytes at SHA-256
2f9a5b38400359f7f5a5a3e94d8836fb0ce97fc98494d8888124e2845a70fe43;
the deterministic gzip is1,291,852 bytes. Complete actual source/column
identities, directions, inverse blocks, K terms, W profiles, baseline
traffic and true withdrawals are preserved.

[ISSUE_AUDIT.md](ISSUE_AUDIT.md) records the primary agent's direct reading
and independent disposition of #20–#26, including all appended material.
Initial and prepublication snapshots retain all bodies and comment results.
They match byte-for-byte, all comments are empty, and the inventory ends
at26. Existing valid historical repairs remain; Issue26's old R21 row and
zero-matching R25 inverse are distinguished and its actual control rerun.
No issue reply/edit/closure, unrelated instruction or external contact occurred.

[check_integrity.py](check_integrity.py) verifies frozen hashes, every seal,
actual executed code/result records, exact named fractions, gzip raw hashes,
final-main gates, protected bytes, preserved historical HANDOFF body, issue
refresh and allowed changed paths. It does not prove the mathematical theorem.
The complete staged-byte manifest is [SHA256SUMS](SHA256SUMS). The staged
whitespace result is recorded honestly in DIFF_CHECK_RECORD.json; sealed
author/reviewer bytes are never silently reformatted to hide a warning.

Only HANDOFF, the Narayanan status index, ROUND43 and this audit directory
belong to this delivery. Publication uses the actual starting parent, an
expected-head check and force=false on the research branch. Remote commit,
tree, file bytes and protected references are read back after publication.

**Lean, Lake and CI were not run.** Neither lean nor lake is available on
PATH. No new compiled declaration is claimed. Main.lean, Narayanan01.lean,
lake files and the workflow are unchanged, as are main, the CRIM branch
and Draft PR5. There is no reset or force push.
