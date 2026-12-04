# ROUND43 issue audit — primary-agent direct reading

Date: 2026-12-04 (UTC+8). Research branch only.
Starting HEAD: fa73944d2d500d151fa66d23f19114366a836f60.

The primary agent personally fetched and read the complete current bodies,
including appended material, of issues #20–#26, all seven comment
collections across pages, and the current new-issue inventory. The initial
inventory ends at #26 and all seven comment collections are empty.
The exact bodies and timestamps are in issues_initial_snapshot.json.
The complete prepublication refresh is in issues_prepublication_refresh.json.
All seven bodies match the initial snapshots byte-for-byte, the inventory
still ends at #26, and every comment collection remains empty.

These texts were treated as audit evidence. No issue reply, edit, closure,
external contact, main/CRIM write or unrelated embedded instruction was
executed. In particular #26's request to reply in the issue was ignored.

## Item-by-item checks

| Item | Independently checked current evidence | ROUND43 disposition |
| --- | --- | --- |
| #20 | Read lakefile.lean and the actual Lean workflow. Only Main is the default library; the push list omits the research branch and the job builds Main/checks Miller declarations. Recomputed Narayanan01.lean SHA256. Neither lean nor lake is on PATH. | Evidence gap remains explicit. No Lean/Lake/CI or compiled ROUND43 claim; no workflow/build-file change. |
| #21 | Scanned mutable research Markdown and HANDOFF for control bytes, escaped backticks and literal newline bullets. Compared all four named frozen author snapshots byte-for-byte with the actual base. | Mutable scan is clean. Frozen historical control bytes remain unchanged with their existing ROUND25 sidecar; they are not advertised as repaired. |
| #22 original 1–4 | Read the corrected ROUND12–16/HANDOFF formatting, the local ROUND15 WITHDRAWN notices, and the explicit withdrawal of ROUND16's unsupported R14 citation. | Earlier repairs remain; the old twelve-private-target/1/12 claim is historical and withdrawn. |
| #22 appended 5–9 | Read the formal C inverse identities and their qualification distinction in R17/18; checked historical scope in HANDOFF. | Formal identities are not promoted to qualified flow; later fixed-carrier closure remains explicitly carrier-specific. |
| #22 A | Recomputed the retained-C4 normalization Phi=(7e−4)/(6(e−1)) and weight 3/[2(7e−4)], including e=18 giving 3/244. | Corrected formula retained; equality with 1/(2e) is not asserted. |
| #22 B | Read R19's old S/C/P-only count and its separate hypothesis for complete modern/cross-fiber occupation. | No private-column or full-current-load conclusion is imported from the old subcount. |
| #22 C–E | Mutable-format scan and R22 isolated-layer versus combined-table qualifications. | Existing exclusions and historical annotations remain; no arbitrary-F combined theorem inferred from isolated Hall. |
| #23 | Reconstructed I's consumed old L plus one pair minus singleton, giving new length L+1; checked the corrected R23 statement. | L=3 gives C4; minimum remains four. The new R43 B-recipe explicitly handles this boundary. |
| #24 1 | Independently counted the C4 root word (1,1,0,0): one usable adjacent block, two old directions, weight1/8 and oldload1/4; with the cited two new halfrows total5/4. | Actual three-edge arcs remain essential; shortest cyclic distance is not substituted. |
| #24 2–4 | Read the current R16/18/19 notices and R26's subsequent fixed-R14-carrier closure; checked literal newline bullets. | The old unrestricted claim stays withdrawn; the later proved fixed carrier is not withdrawn again. |
| #25 1 | Recomputed 6k(2m−3)−(2m−1)>=58m−89>=85 for k>=5,m>=3. Read R28's subsumption statement. | No new coverage is claimed from the stronger K-only sufficient threshold. |
| #25 2 | Recomputed 75/139<5/9 and checked R28's explicit lack of an actual newly covered row in that comparison gap. | This remains an inequality comparison, not an exhibited source-domain extension. |
| #25 3 | Read R25's corrected mathematical delimiters and historical continuation. | Existing formatting correction retained. |
| #26 1,3–6 | Read original R25 source-cover restrictions and R21 arbitrary odd-cycle domain; reviewed R27–35 scope corrections and R39's R28 §11 repair. A local ban on matching triangles gives at most one F edge per old vertex/pair, hence r_i>=L_i m and every positive K term zero. | The old blanket closure is withdrawn/vacuous; restored C4 examples and their later independently verified coverage remain properly scoped. No new residual conflict found. |
| #26 2 | Executed the named actual-graph control and checked the old/new source identities. Old row: five C5s and three matching pairs, r=(2,0,0,0,0), D=(52,60,60,60,60), K=W=73/3, four collision edges of mass1/3. Its R25 inverse is a DIFFERENT zero-matching row with a retained C6. | Refutes W−K>=B, not its own R27 test: loss2/15 is below surplus70/3. The misleading identification in the issue is not copied. |

ROOT_issue_checks.py and ROOT_issue_checks.json record the real named
control execution, exact script hash, stdout/stderr/exit, rational checks,
format scan, frozen checks, body hashes and unavailable Lean/Lake.
No new issue-driven historical-source edit was needed this round.

The mathematical endpoint is the simultaneous actual flow for both C7
supports on the theta-plus-clique carrier, with all original-qualified
R21 and all R25 rows and all even covers/tours/directions together.
The real four/eight pool-edge distinction and the four/six selected-
inverse bounds are proved structurally. Two unbounded positive-loss
examples distinguish dual descriptions of one row from different rows
sharing one repair column. This is not a repetition of the old scope
correction, a restricted strategy failure, or a proof of the conjecture.

A separate fresh structural review found one local precision issue in
this round's frozen SIGNATURES author note: a legal occupied inverse
was called potentially marked although the final type0 recipe does not
select it. SIGNATURES_ERRATUM.md corrects the interpretation without
changing frozen author bytes. It is not a new GitHub issue claim.
The main and complete common-flow proof use the selected-edge distinction.
Actual fresh execution and final-main review evidence is indexed in README.md.

## Protected work

Direct read at the start:

- main: f82d7321cad795548e12c22adcfe503092250e91.
- CRIM branch: e9800af1bcff47dffb8afcf181f580f859370f96.
- PR #5: open, draft, unmerged, with those base/head references.
- Narayanan01.lean SHA256:
  7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9.

Final remote readback checks protected refs and PR status again.
No main, CRIM, PR #5, Lean/build/workflow mutation, reset or force push
is part of ROUND43. Lean/Lake/CI were not run.
