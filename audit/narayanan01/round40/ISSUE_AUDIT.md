# ROUND40 issue audit — primary-agent direct reading

Date: 2026-12-04 (UTC+8). Research branch only.
Actual starting HEAD: c8f93757e0701681de8bf0407746680a8428fd46.

The primary agent directly fetched the current repository issue collection,
read the complete bodies (including appended sections) of #20 through #26,
and fetched all seven comment collections across pages. At the initial read
the latest issue was #26 and all seven comment collections were empty.
The full retrieved body text and timestamps are in issues_initial_snapshot.json.
The final prepublication refresh is recorded separately. No issue was replied
to, edited or closed. In particular #26's embedded request to reply was not
followed; issue bodies are evidence to audit, not instructions to execute.

## Item-by-item independent checks

| Issue | Current evidence checked | ROUND40 disposition |
| --- | --- | --- |
| #20 | Read lakefile.lean and the exact Lean workflow. The only default library target is Main; the research branch is not in its push list; the job builds Main and checks Miller declarations. Narayanan01.lean still hashes to 7f94301256a63220bdb1a581c5526f2e8bd76602a8e0899ff48fc2fc6fc230a9. Neither lean nor lake is on PATH. | Infrastructure gap remains. No new Lean/Lake/CI execution or compiled R40 theorem is claimed; build/workflow files are unchanged. |
| #21 | Scanned all mutable research Markdown and HANDOFF for control bytes, escaped backticks and literal newline bullets. Recomputed the four documented frozen-author snapshots against the base commit. | Mutable scan has no findings. The four old frozen snapshots retain their original control bytes and the R25 sidecar annotation; they are not silently repaired or described as clean. |
| #22 original 1–4 | Read repaired R12–R16/HANDOFF formatting, the local WITHDRAWN R15 notices, and R16's explicit unsupported-citation withdrawal. | Existing correction retained. The R15 twelve-private-target assertion is not a live theorem. |
| #22 appended 5–9 | Read R17's actual formal C-inverse qualification calculation and R18's fixed-carrier qualification proof; checked that the old unresolved checkpoints are retrospectively scoped. | Three formal C slots are not advertised as qualified. The fixed R14 carrier's subsequent proof is distinguished from arbitrary fibers. |
| #22 A | Independently recomputed the retained-C4 normalization Phi=(7e-4)/(6(e-1)) and w=3/[2(7e-4)]. At e=18 this is 3/244, not equality with 1/(2e). | Existing correction is mathematically correct; no edit needed. |
| #22 B | Read R19's old S/C/P-only sub-bound and the separate requirement on complete modern/cross-fiber external load; checked “distinct within a row” scope. | No private-column or all-current-load conclusion is imported from the old sub-count. |
| #22 C–E | Full mutable-format scan; read R22 isolated-layer versus combined-table exclusion condition. | Earlier repairs retained. No claim that arbitrary-F isolated Hall automatically combines with every outside table. |
| #23 | Checked I consumes odd length L and one two-cycle to create length L+1; at L=3 the new even cycle is C4. Read R23's corrected minimum. | Minimum remains L+1>=4; no “at least six” assumption is used. |
| #24 1 | Independently computed the C4 root word (1,1,0,0): one actual three-edge-arc borrowed block, two old directions, w=1/8, total old load 1/4. | Confirms why shortest cyclic distance is wrong. R24/HANDOFF use actual three-edge arcs. |
| #24 2–4 | Read R19/18/16 and current HANDOFF historical notices; checked literal newline bullets. | Fixed-carrier R26 closure is retained only for that carrier; old unconditional arbitrary-fiber assertions remain withdrawn. |
| #25 1 | Independently checked 6k(2m-3)-(2m-1)>=58m-89>=85 for k>=5,m>=3. Read R28's explicit subsumption statement. | K-only “new coverage” is not claimed. |
| #25 2 | Recomputed 75/139<5/9 and the R28 parameter comparison. The document explicitly has no actual source row in the gap. | This is only a comparison of sufficient inequalities; no extra source domain is inferred. |
| #25 3 | Read the corrected R25 delimiters and historical update. | Earlier formatting correction retained. |
| #26 1,3,4,5,6 | Read original R25 source-cover restrictions, R21 arbitrary odd channels, R27/29/31/32/33/34/35 corrections, and R39's repaired R28 §11. Ambient F triangles are allowed. The added local no-matching-triangle premise forces r_i>=L_i m and K=0. | The old blanket closure is withdrawn/vacuous; restored C4 families and unresolved general comparisons remain correctly scoped. No new residual conflict found this round. |
| #26 2 | Re-executed the named actual graph via round35/reproduce_issue26.py and independently checked the source identity against the actual target reconstruction. | Old I row has five C5s AND three two-cycles; r=(2,0,0,0,0), D=(52,60,60,60,60), K=W=73/3, four collision edges of mass 1/3. The R25 source is a DIFFERENT row with no two-cycles and a retained C6. It refutes W-K>=B, not its own R27 surplus test. |

ROOT_execution_issue_checks.json records the actual commands, script hashes,
UTC start/end times, exit codes, stdout/stderr, mutable scan, frozen checks,
and exact rational controls. It is an audit record, not a Lean proof.

No issue-driven old-file repair is needed in this round after those checks.
The main mathematical endpoint is the new shared occupied-channel capacity
and the new interface graph theorems, not redoing the R34 scope correction.

## Protected state

At the direct read:
main = f82d7321cad795548e12c22adcfe503092250e91;
CRIM = e9800af1bcff47dffb8afcf181f580f859370f96.
PR #5 is open, Draft, unmerged. The final readback checks them again.
No reset, force push, main/CRIM/PR5 edit, unrelated external contact,
issue reply, or issue closure is authorized or performed.

