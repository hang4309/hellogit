# Q audit: shared even replies close O-M23 and O-M67

Date: 1 December 2026 (UTC+8). Fixed accepted repository input:
`40ef6b9aef3663d4e1efbb1dd70541d7291ef0de`.

## Accepted result and exact closure count

The [shared A proof](../research/CRIM4_Q_O_M23_M67_SHARED_REPLY.md)
establishes

\[
G(A_c)=2,\qquad A_c=(1,2,0,0,c,1,1),\qquad c\ge4\text{ even}.
\]

For every odd d>=3, the O-M23 child
`(1,2,0,0,1,d,1,1)` has M56 to A_(d+1), and the O-M67 child
`V_(d+1)=(1,1,1,0,0,d+1,1,1)` has M23 to A_(d+1).
Both children therefore avoid two. The [separate Y proof](../research/CRIM4_Q_O_M67_EVEN_REPLY.md)
establishes G(Y_c)=2 for Y_c=(1,1,0,0,0,c,1,1), even c>=4,
and gives V_c another single-step reply, D3 to Y_c.

There are three actual reply edges but **exactly two distinct O
closures**. The global noncentral residual decreases from six to
four: D2,D8,M12,M89. For arbitrary fixed d, the central child
C_d=(1,1,1,0,0,1,d-1,1,1) remains separate, giving five pointwise
conditions. At d=3 its actual O1=2 reply removes it. At larger d
the smaller O_(d-2)=2 premise must first be established.

O=2, original D4 and original-parent equality remain unproved.
The original parent remains 13/18 closed for odd d>=5 and 12/18
at d=3. General Q=3 and the staircase formula remain open.
There is no A2 or Y2 claim.

## Frozen mathematical objects and independence

Each mathematical manuscript was hashed before its independent
handoff. The accepted bytes are copied unchanged into `research/`.
Internal author/pending wording records the author's freezing stage;
the independent decisions below state the accepted scope.

| Manuscript | SHA-256 | Accepted contribution |
|---|---|---|
| [Terminal-two support](../research/CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md) | `e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e` | T2=(1,0,0,c,2)=1 and T3=(1,0,0,0,c,2)=2 for every even c>=2 |
| [Even Y reply](../research/CRIM4_Q_O_M67_EVEN_REPLY.md) | `11c0e70a7e360f92a2c1b205c3940a149fb2dd3d3deb2c0a37fcf9dc248b3c64` | Two exact value-one supports, Y=2 for even c>=4, and O-M67 excluded through V D3 |
| [Terminal candidate obstructions](../research/CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md) | `ddb094e50841ac84e5438e7b5b6831f7afdec4f5c57c2919f15314f6ccb873f3` | Odd (1,0,1,0,0,t,1)=2, even (1,0,1,0,0,c,2)=2, and two V candidate exclusions; no O closure by this note alone |
| [Shared A reply](../research/CRIM4_Q_O_M23_M67_SHARED_REPLY.md) | `aa1a7a34c60b18a2374353782ce93969ca635db159008fb215ca12152978e155` | Actual fixed L2, explicit short supports, A=2 for even c>=4, and both O-M23/M67 exclusions |

The shared A proof imports only T2 from the new terminal support.
The Y proof imports only T3. Neither main proof depends on the other.
The terminal-candidate note supplies no premise to either main proof.
Equal letters in different manuscripts are local names; references
across manuscripts use their complete tuples.

The Reviewer did not author the proofs, write repairs, or read/import
author checkers and observations. The fresh Verifier began without
the author's or Reviewer's conversation history and did not read their
code, output, or review decisions. Both rebuilt their proof objects
independently from the frozen mathematics and pinned old contracts.
The publication assembler's author checks are never counted as an
independent verdict.

The Reviewer accepts all four stated scopes with no P0/P1 defect;
remaining parent claims and stated parameter limits are retained scope
restrictions. The fresh Verifier independently accepts all four with
no P0/P1 mathematical defect. The [Reviewer evidence](q_om67_m23_reply/reviewer/)
and [fresh Verifier evidence](q_om67_m23_reply/verifier/) preserve their
actual decisions, source ledgers, scripts and executions.
These are mathematical and symbolic checks relative to the exact
accepted old theorems, not Lean formalization or a new proof of every
transitive old theorem.

## What was actually checked

The independent code reconstructs each legal one-layer operation,
including leading-zero trimming, internal/final zero preservation,
all adjacent merges and final deletion. Distinctness is checked by
solving full affine coordinate equalities on the entire stated parity
domain. Canonical-word identities use the actual minimum exponent,
an exact EE transition identity, and the exact suffix.
Positive values come from complete mex reasoning and theorem contracts.

| Mathematical object | Complete table instances | Raw operations | Sum of distinct rows within tables | Exact row pairs |
|---|---:|---:|---:|---:|
| Terminal support | 2 | 17 | 12 | 30 |
| Even Y reply | 4 | 47 | 34 | 145 |
| Terminal candidates | 2 | 22 | 16 | 56 |
| Shared A reply | 9 | 82 | 60 | 182 |
| Total | 17 | 168 | 122 | 413 |

The fresh Verifier records 116 variable DFA profiles, six fixed words,
16 complete mex certificates, three actual fixed conjugations and
66 contract calls. V's full table is the one table used for an
inequality rather than a new exact mex. Counts are symbolic proof-object
accounting, not parameter samples or globally unique game positions.
Role-specific supplementary checks are reported separately in their
own evidence and are not added to the manuscript denominators.

The sensitive endpoints were explicitly checked:

- T2's c=2 central profile has run state 6, then EE reaches 11;
  its suffix states are 5 at c=2 and 12 afterward. The proof uses
  the actual F2(1)=1 reply, not a false fixed-point claim or DFA
  nonacceptance as a positive value.
- The shared proof separately proves L2=(2,0,0,2,1)=1 from all
  six children. Its central child is actually conjugate to
  (1,1,3,0)=2. The old EvenL c>=4 contract remains unchanged.
- S1=(3,0,0,1,1,0) has the literal central child
  (3,0,0,0,1,0), with a zero-length E seed and retained zeros.
  This proves the exact endpoint needed for even B2.
- Odd B3 uses the established even B2; A4 then uses odd B3.
  This is an acyclic dependency chain, not an implicit parity
  induction or an assumed A2 value.
- The other main proof uses old T at c-1>=3 and C-prefix F at
  c>=4. Its specific OAE call uses actual prefix (2,0,0,0)
  and exactly the old (c-1,1,0) suffix.
- The terminal obstruction's actual A1 is conjugate to
  (1,1,3,2)=2. Its rank (t-1)/2 strictly decreases by one.
  Its two candidate paths each have two edges from V and are
  explicitly not counted as V's value-two replies.

Actual commands, timestamps, stdout, stderr, exit status, and script
hashes are retained. The Reviewer's initial terminal text-guard
capitalization failure is preserved and disclosed; it required no
mathematical manuscript change. The fresh Verifier had no failed
verification run and needed no mathematical correction.

No SG evaluator, recursive game tree, numerical parameter sweep,
old mathematical checker/certificate or CI was run. The old DFA
program was read only as literal data. Previous CI success is not
evidence for these positive-nimber proofs.

## Remote audit and publication boundary

The live research branch and PR #5 were read as `40ef6b9a...` at
resumption. The previous even-K package was already published and
was not recommitted. The live main ref was independently checked as
`f82d7321cad795548e12c22adcfe503092250e91`.

The [incremental remote audit](q_om67_m23_reply/remote_incremental.json)
at 2026-12-01 04:21:45 (UTC+8) checked issues, Claude #16/#17,
comments, PR discussions, inline comments and reviews. No new proof
gap was reported. Personal Gmail was accessible and checked, with
an interval overlapping the previous check by 63 seconds: zero
matching messages, zero unavailable IDs and no next page.
No email or GitHub comment was sent. The [prepublication refresh](q_om67_m23_reply/remote_prepublication.json)
records the final actual refs, PR state and incremental mail query.

Publication changes only the research branch, with one commit based
on the verified input and a leased ref update. PR #5 remains Draft;
there is no merge, main edit or baseline synchronization. Remote
success is established by subsequent ref/tree/file readback, not by
prefilling an unknown commit ID into these files.

The HANDOFF historical marker-to-EOF suffix is unchanged: 17,004
bytes, SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.
Independent navigation review checks the exact four-row frontier,
qualified central condition, unchanged original-parent counts,
new links and section anchors. A [publication check](q_om67_m23_reply/publication_checks.json)
records the assembled hashes and actual replay from final paths.

## Evidence and continuation

The [evidence README](q_om67_m23_reply/README.md) gives portable replay
commands. [EVIDENCE_MAP.json](q_om67_m23_reply/EVIDENCE_MAP.json)
binds role, source and published paths; [SHA256SUMS](q_om67_m23_reply/SHA256SUMS)
binds the complete publication artifact set and excludes itself.

Continue Q with O's four noncentral rows D2,D8,M12,M89, preferably
the M12 child (2,1,0,0,1,d,1,1). Begin with its complete named
one-step table and real replies; do not assume its positive value.
Keep the central induction premise and all source endpoint limits.
