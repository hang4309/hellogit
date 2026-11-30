# Q v=4 closure: independent proof review and symbolic verification

Date: 30 November 2026 (UTC+8).
Fixed old-input checkpoint: `064d7b7d2f1e389a07e329b8e4357ba1e5895bed`.

## Result and exact boundary

The three new proof notes establish

$$
G(X_d(4,4))=2\qquad(d\ge5\text{ odd}),
$$

and the one-step corollary

$$
G(X_c(5,4))\ne2\qquad(c\ge4\text{ even}).
$$

The latter includes Q(5,4), without assigning its exact value. The
previously accepted fifteen exclusions and zero/one witnesses at v=4
are fixed inputs. Only three previously unresolved replies are added:
M1,2 and M2,3 merge to R meld(d,1^4)=2, and M7,8 merges its central
d with the following 1 to A meld(d+1,2,1)=2.

The auxiliary theorems are K_c=(3,0,c,3)=2 for even c>=2,
H_d=(3,0,d,2,1)=2 for odd d>=3, short R E(0)=2 for even c>=4,
short R J(0,0)=2 and R meld(d,1^4)=2 for odd d>=5, and
A E(0)=2 for even c>=4. Here R=(3,1) and A=(1^4).

This does not prove v=4 at d=3, a general R strip, a general A E/J
family, the full u=4 strip, general even-even X5, general Q exclusion,
exact Q=3 or the staircase conclusion. The next selected parent is
X5(4,6), still unproved. The separate even-u>=6,v=0 SG-1 witness
gap remains open.

## Separation of roles

The coordinating author wrote H/K; separate research authors wrote
the short R chain and the A/v=4 closure. An independent Reviewer
wrote none of these proofs. A fresh-context Verifier read the proof
artifacts and pinned sources without reading author checking code
or the Reviewer's reports. A separate document reviewer checked
the current summaries, hashes, links and historical-record boundaries;
that review is not represented as a mathematical reproof.

Each mathematical review began by recomputing the submitted artifact
hash. Both independent mathematical roles approved the stated chain
after executing their own symbolic checks. The only draft finding
was a nonblocking H/K source-parameter name, t=0 instead of q=0;
the displayed family was unambiguous and the final note corrects it.
No P0 or P1 defect remained in the new chain.

## Actual executed evidence

The Reviewer independently implemented affine one-step move and reply
checks. Its H/K run checked V/K's six children, H's eight, the three
four-child short bases and the NN witness. Its R/A run checked the
two terminal-two families, the short E/J families, the restricted NN
supports, and the complete fourteen-child R X4 and A E tables.

The fresh Verifier independently executed 16 complete named-family
certificates, 70 specified legal-reply checks and 67 symbolic DFA
checks. The latter counts are calls, including expressions reused
across certificates, not counts of distinct theorems or sampled
parameter values. Its complete observed output and every classified
child and source-domain application are retained in the raw records.

Both methods represent an arbitrary nonnegative integer by affine
lengths and solve equality/positivity/parity conditions algebraically.
Finite state closure of arbitrary EE and EN blocks establishes the
unbounded word identities. DFA acceptance certifies P only; positive
SG values require the stated old theorems and the new complete mex
arguments. The proofs distinguish NN from NNN and explicitly cover
K_2, H_3, R E_4 and A E_4's old X_3(4,2) endpoint.

The accepted old eighteen-child v=4 list was not regenerated or
retested. No SG evaluator, recursive game-tree expansion, parameter
sweep, old certificate, old test or CI run was used. This is a
symbolic proof with independent executable checks of its new finite
obligations, not a Lean formalization or a reproof of every old input.

## Frozen proofs and publication binding

| Published note | Approved final SHA-256 |
|---|---|
| [H/K replacements](../research/CRIM4_Q_R_SHORT_REPLACEMENTS.md) | `0dfd7590f0311656dbbdbfd155fad7b82177a350ecc77bfb89e5489b4599de91` |
| [R with four right ones](../research/CRIM4_Q_R_FOUR_RIGHT_ONES.md) | `61a4b86341226b55961f5a11fa519b7424577c3a3bfcd22c3ea6f988b6b91e6d` |
| [A E and v=4 closure](../research/CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md) | `bf7aaba74a44c1c72601e6da75cb69e1a5e104e6b4bb405aee1f93d31ea922d6` |

The [draft/final manifest](crim4_q_v4_closure_integration/note_bindings.json)
records both identities. Both mathematical roles independently read
the actual publication diffs. The 37 displayed mathematical bodies
are unchanged; the alterations concern final status/provenance,
relative links, upstream hash bindings, GitHub display delimiters
and the q-name correction. Mathematical checks were not repeated
for these editorial differences.

Old input hashes refer to Git objects at 064d7b7, including the
fifteen/three version of the v=4 reduction. The later working-tree
update of that ledger to eighteen closed rows is not fed backward
into any new proof. The previous ced35bb and M6,7 review records
retain their own fixed-commit scope and original execution records.

## Byte-preserved review records

| Record | SHA-256 |
|---|---|
| [H/K Reviewer](crim4_q_v4_closure_reviewer/REPLACEMENT_REVIEW.md) | `2755a3d71a19e415a92eea242c92ce3f50b3d6312f55bbe0727b04e1e4675a97` |
| [R/A Reviewer](crim4_q_v4_closure_reviewer/RA_CHAIN_REVIEW.md) | `2c5c94ec9c159f555144faad863129c3d9801fdd74f72822467ca2436b5e9f6b` |
| [Reviewer publication binding](crim4_q_v4_closure_reviewer/PUBLICATION_BINDING_REVIEW.md) | `3c5d136642a7bf5d03304f25afdcf2d8a9994b5604102a56da4bb716a3c812a3` |
| [Fresh-context Verifier](crim4_q_v4_closure_fresh/INDEPENDENT_VERIFICATION_REPORT.md) | `fa058e2fba0c14ed514472b618c1ab173a20441a064b744383d4c13199287d04` |
| [Document scope reviewer](crim4_q_v4_closure_scope/Q_V4_CLOSURE_DOCUMENT_SCOPE_REVIEW.md) | `e273ea4d7944b015a18803966d31ad5a52f115a1d8db7ed9f4e12eae6697aebb` |

The [archive manifest](crim4_q_v4_closure_integration/archived_records.json)
binds every copied report, script, observation, frozen draft and
independently generated diff to its original bytes. The
[fresh run's output](crim4_q_v4_closure_fresh/draft_run/observed_output.txt)
is the actual observed execution; its
[JSON report](crim4_q_v4_closure_fresh/draft_run/verification_report.json)
contains the full symbolic records. Scripts retaining their original
scratch paths are execution archives, not portable entry points.

The scope review preserves two earlier diagnostic records: the first
hash evidence preceded display-delimiter finalization, and the first
extra-evidence row count included the Move header. Its v2 evidence
corrects that count to eighteen. Those earlier diagnostics are not
represented as current final bindings.

## Portable reproduction of the new verification

From the repository root, the fresh Verifier provides:

```bash
python audit/crim4_q_v4_closure_fresh/verify_q_v4_published.py \
  --repo . \
  --proof-hk research/CRIM4_Q_R_SHORT_REPLACEMENTS.md \
  --proof-r research/CRIM4_Q_R_FOUR_RIGHT_ONES.md \
  --proof-a research/CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md \
  --out /tmp/crim4_q_v4_closure_reproduction
```

Keep the adapter and verify_q_v4.py in the same directory with their
published names. The adapter checks the original executed script's
SHA-256, adds only the independently approved final proof hashes,
and calls the same mathematical code. It neither changes the proof
obligations nor runs old tests. This command is supplied for later
reproduction; the actual execution used the frozen author artifacts
and is recorded in the report. The coordinator did not rerun it.

Output path metadata may differ in a reproduction. Preserve the
archived observations rather than overwriting them.

## External checks and integration boundary

Before publication the coordinator rechecked PR #5 at 064d7b7: open,
Draft and unmerged, on the existing research branch. The actual main
ref remained f82d7321cad795548e12c22adcfe503092250e91. The latest public
Claude audit was still [issue #15](https://github.com/hang4309/open-math-research/issues/15),
whose historical-HANDOFF backticks were already repaired on this branch.
The connected, verified personal Gmail search returned only the old
run 46286014849 notice, with no next page. No new proof gap was found.
These are coordinator account observations, not mailbox checks by
the mathematical reviewers. No private mailbox identifier or body
is included in the public records.

The current Q summary is Section 17; Sections 15 and 16 are explicitly
historical. The new HANDOFF replaces only its current prefix. Its
17,004-byte historical suffix retains SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.
Two pre-existing missing relative targets inside that frozen suffix
remain historical limitations; all new links are checked separately.
The reviewed prefix's commit placeholders receive only the actual
mathematical commit SHA and short SHA after that commit exists.

Integration checks compare archive bytes, proof hashes, changed-file
scope, the staged Git tree, and exact remote readback. Publication uses
the existing research branch with [skip ci]. No work mailbox, outgoing
mail/comment, merge, main update or base sync is performed; PR #5
remains Draft. No new CI success is asserted.
