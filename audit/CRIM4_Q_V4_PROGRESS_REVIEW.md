# Q v4 progress: independent review and symbolic verification

Date: 30 November 2026 (UTC+8).

**Historical audit scope:** the records below certify the artifacts published
in [ced35bb](https://github.com/hang4309/open-math-research/commit/ced35bb71c8fa1f4bea18d555b0611d37235afc1).
Their fourteen-closed/four-open ledger was subsequently corrected when the
user identified M6,7's direct merge to the already-proved v=2 base. The
intermediate count became fifteen/three; see the
[independent correction record](CRIM4_Q_M67_DIRECT_MERGE_REVIEW.md).
The subsequent [v=4 closure audit](CRIM4_Q_V4_CLOSURE_REVIEW.md)
records the final three replies and the proved parent value. This
historical audit does not certify those later proofs.
The original reports, scripts, observations, and recorded hashes are preserved.
The current reduction note has changed; its archived hash below refers to
the linked fixed-commit version. The other three mathematical notes are unchanged.

## Mathematical scope

This record accompanies four new Q notes on the existing research branch.
The old input checkpoint is
`ab45922aec042178ac06f29c9feb0e1c6838ca04`. The prior proofs remain fixed
inputs; this work does not redo their SG proofs or rerun old certificates.

The new results are:

1. For `D=(2,0)`, `R=(3,1)`, `C=(1,1,0,0)`, and `A=(1,1,1,1)`,
   the two-gap family `P meld(d,1^p,0,1^q,0,1)` has SG 2 for every
   odd `d>=5` and every `p,q>=0`. This excludes SG 2 from all internal
   right-zero children after A on that domain.
2. The D- and C-prefixed odd-spike strips `P meld(d,1^n)` have SG 2
   for every odd `d>=5` and even `n>=4`. Their two C replies exclude
   the remaining left-zero children. Neither R nor A is an X-strip
   prefix covered by this theorem.
3. The `X_d(4,2)=2` base now also includes `d=3`, using the already
   proved fixed `C_*=(1,1,1,1,2,0,1)` and the old complete option table.
   Combined with the unchanged old theorem, its domain is every odd
   `d>=3`. The new two-gap and D/C-strip domains remain `d>=5`.
4. The complete list at `X_d(4,4)`, for every odd `d>=5`, has eighteen
   distinct children. Fourteen avoid 2; four merge-child exclusions
   remain open. The proposed R/J/E reply values are not assigned.

The fourth note proves a reduction, not the complete value of X_d(4,4).
The full u=4 strip, general even-even X5, general Q exclusion, exact
Q=3, and the staircase conclusion remain open. The separate SG-1
witness gap at even u>=6,v=0 is unchanged.

## Separation of roles and source pinning

The two-gap and D/C drafts were written by a research drafter. The
d=3 endpoint and combined eighteen-child reduction were written by
the coordinating agent. The Reviewer wrote none of those proofs.
A fresh-context Verifier independently checked the two-gap, endpoint,
and eighteen-child claims; a separate fresh-context Verifier checked
the D/C chain. Neither fresh verifier was given the drafter's checking
code or the Reviewer's reports as evidence for its mathematical verdict.

Each review began by hashing its submitted artifact. The reports record
the exact reviewed draft and final hashes. Finalization changes only
the declared Status line, and those exact differences were separately
bound by the reviewers. Original review reports, checker sources, input
manifests, and observations are retained byte-for-byte at the linked
paths below. Their original scratch paths identify the executed run;
the portable verifier commands identify the public reproduction paths.

Old theorem statements and domains are tied to the fixed Git objects
at the checkpoint above and to SHA-256 digests, rather than to mutable
working-tree text. Static extraction of the fixed seventeen-state DFA
table does not import or execute the old automaton checker. Positive
SG values still require the cited theorems and the new complete mex
arguments; the P/N automaton supplies only P/N facts.

## What the executed checks establish

The new checks construct actual one-step children and legal replies.
Unbounded runs are represented as affine lengths and arbitrary marked
positions inside compressed one-blocks. Empty/nonempty block cases
cover every boundary; recursive replies strictly decrease the stated
inner parameter or the finite outer prefix order. Finite DFA closures
check regular block identities for all lengths, without sampling a
parameter rectangle.

The eighteen-child check uses a symbolic central parameter and proves
pairwise distinctness throughout its domain. It records which rows
use old inputs, which use new Z/C theorems, and which remain open.
No checker computes SG recursively, expands a game tree, sweeps a
parameter box, executes an old finite certificate, or treats a bare
PASS string as mathematical evidence. These checks support the written
symbolic proofs; they are not Lean formalization or an independent
reproof of every older input theorem.

## Resolved draft finding and remaining conditions

An early draft counted only ten children as closed by old inputs.
The coordinating review found that row D7 already replies to the old
`A meld F_(d,2)(1)` value-two family. The corrected old-input count is
eleven. New Z closes D6, and new C closes D3 and D4, giving fourteen.
The submitted reduction and independent checks use this corrected
ledger. No false SG theorem was published as part of the early count.

The remaining four children at d=5 are
`(2,1,1,5,1,1,1,1)`, `(1,2,1,5,1,1,1,1)`,
`(1,1,1,1,5,2,1,1)`, and `(1,1,1,1,5,1,2,1)`.
Their joint exclusion of SG 2 is equivalent to the desired parent
value 2 because the complete table already contains zero and one
witnesses. The specific proposed reply values are sufficient routes,
not necessary conditions. The next selected candidate
`G(3,1,5,1,1,1,1)=2` remains unproved.

## External checks and publication boundary

The coordinator checked PR #5, the public Claude audit issues, and the
connected personal Gmail GitHub notifications. At this round's start,
PR #5 was open and Draft at the input checkpoint. The newest audit
remained issue #15, whose three historical-HANDOFF backtick defects
were already repaired on this research branch in commit 58c5a5c.
The personal mailbox showed only the previously recorded failed run
46286014849 notice. No new mathematical audit gap was found.

These account observations are the coordinator's observations, not
claims that the mathematical reviewers independently accessed mail.
No work mailbox, account reconnection, outgoing mail, issue comment,
issue closure, main update, merge, or base sync was performed. Public
audit records do not contain the private mailbox address or mail body.

Publication is confined to the existing research branch and uses
`[skip ci]`. No new CI result is asserted. The updated HANDOFF replaces
only its current progress prefix; its historical tail is retained
byte-for-byte with SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.
The current documentation is separately checked for matching scope
and domains. PR #5 must remain open, Draft, and unmerged.


## Frozen mathematical artifacts

| Note | SHA-256 |
|---|---|
| [CRIM4_Q_FOUR_LEFT_TWO_GAPS.md](../research/CRIM4_Q_FOUR_LEFT_TWO_GAPS.md) | `123ec6148083ada4af4b1b15d160027b31175b3b7eeca7fcdd7c4456d9e55a96` |
| [CRIM4_Q_FOUR_LEFT_BASE_D3.md](../research/CRIM4_Q_FOUR_LEFT_BASE_D3.md) | `d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd` |
| [CRIM4_Q_DC_PREFIX_X_STRIPS.md](../research/CRIM4_Q_DC_PREFIX_X_STRIPS.md) | `e9971dfa4d6a519c3337f92ab5ca858f82d3c5a66ef0d40566271a808ce27ccf` |
| [CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md at ced35bb](https://github.com/hang4309/open-math-research/blob/ced35bb71c8fa1f4bea18d555b0611d37235afc1/research/CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md) | `813a86f610cd37b8ef7ecb968beb4ba39832e982ebba06f8c17486bf4453d6fd` |

## Byte-preserved review and execution records

The linked filenames are publication copies of the original artifacts. Their complete SHA-256 values bind the reports to the actual scripts and observations.

| Record | SHA-256 |
|---|---|
| [CRIM4_Q_V4_TWO_GAP_REVIEWER.md](CRIM4_Q_V4_TWO_GAP_REVIEWER.md) | `8e7bce77e85a8e33fc03ac112fc0bb32d2b040aef4d70fc4573682bc25ae5399` |
| [crim4_q_v4_two_gap_reviewer_check.py](crim4_q_v4_two_gap_reviewer_check.py) | `2e7bc3185913cb2930134e7066c97a7ccea46941b445af7bd7f4948b5faaded0` |
| [crim4_q_v4_two_gap_reviewer_observations.json](crim4_q_v4_two_gap_reviewer_observations.json) | `7634fc7db9f236b5e23aebf4a38c22be89a1d9205fa077dff4461f20f68868da` |
| [CRIM4_Q_V4_ENDPOINT_REVIEWER.md](CRIM4_Q_V4_ENDPOINT_REVIEWER.md) | `be945d61818dbd23a0fe81ac808818719925be8cb49fcc6555550fcaaac41e7d` |
| [crim4_q_v4_endpoint_reviewer_check.py](crim4_q_v4_endpoint_reviewer_check.py) | `124e249e012c7fd5b491569bd13c9310d037f3ffee4ce7bc55a635d1397f2f32` |
| [crim4_q_v4_endpoint_reviewer_observations.json](crim4_q_v4_endpoint_reviewer_observations.json) | `fc4e579926fc5a50753e740b1da3cb08bb5ecb9c9b872e9c8d0592ad6f8d442f` |
| [crim4_q_v4_dc_strip_reviewer_check.py](crim4_q_v4_dc_strip_reviewer_check.py) | `e48456198140adbae90b0c9d5d7eeb6415bf83f77fa1b5ec84635a533d336637` |
| [crim4_q_v4_dc_strip_reviewer_observations.json](crim4_q_v4_dc_strip_reviewer_observations.json) | `a63a00e9a8b718e177d76b86a51258028432289883eea42ace1cee756d402683` |
| [crim4_q_v4_reduction_reviewer_check.py](crim4_q_v4_reduction_reviewer_check.py) | `3e5e362e7d2906dc18e2e65e783edbc4387438a357f0fb6c0edbc7539cb3d023` |
| [crim4_q_v4_reduction_reviewer_observations.json](crim4_q_v4_reduction_reviewer_observations.json) | `e7b4df1787155e0fce4e55c93598ea86b2eb50eb971684f5c61df427a078272a` |
| [CRIM4_Q_V4_Z_ENDPOINT_FRESH_VERIFIER.md](CRIM4_Q_V4_Z_ENDPOINT_FRESH_VERIFIER.md) | `9dc36581ca40fc84b0f7132956a63af619e5a745a9f370e073b35e766665c170` |
| [crim4_q_v4_fresh_verifier_check.py](crim4_q_v4_fresh_verifier_check.py) | `87516e84e798c16257fd9135759bf0be424e19e7867fb54b43547e84e7893598` |
| [crim4_q_v4_fresh_verifier_observations.json](crim4_q_v4_fresh_verifier_observations.json) | `5b266ddd818155100dad9b1e455a6212829b54dbcdede6f232c5879f6e644e3f` |
| [crim4_q_v4_fresh_verifier_inputs.json](crim4_q_v4_fresh_verifier_inputs.json) | `0e4ec5d59a5d5879b242d12261977cdde6fc83d297c377eca962bf2ec2aed3d2` |
| [CRIM4_Q_V4_DC_REDUCTION_REVIEWER.md](CRIM4_Q_V4_DC_REDUCTION_REVIEWER.md) | `d8eecedb754444b09e996c19e906ed98931593b8bfa4a13ae48bb8884d47ad70` |
| [CRIM4_Q_V4_DOCUMENT_SCOPE_REVIEW.md](CRIM4_Q_V4_DOCUMENT_SCOPE_REVIEW.md) | `034a895179f92aa98cf567a465f2e58e0c1a7ecd35def048cf5c23e0802cd42a` |
| [CRIM4_Q_V4_REDUCTION_FRESH_VERIFIER.md](CRIM4_Q_V4_REDUCTION_FRESH_VERIFIER.md) | `6de668dff6e6c68169e35b226c4c87a514f7630e96fb9e281dcf15946dc165ce` |
| [crim4_q_v4_reduction_fresh_verifier_check.py](crim4_q_v4_reduction_fresh_verifier_check.py) | `a46eb87f5884e67f5694c9358a89883fe9727a6aa7f1307db97941f6a52bebd1` |
| [crim4_q_v4_reduction_fresh_verifier_observations.json](crim4_q_v4_reduction_fresh_verifier_observations.json) | `1c3fc6ede650790d17640af9ce61373a60af3364e5b8a7b93b17b5bcc8d9bfbd` |
| [crim4_q_v4_reduction_fresh_verifier_status_deltas.json](crim4_q_v4_reduction_fresh_verifier_status_deltas.json) | `6ec26ae7b41f34a28d34ebd413b169eb33f5dfc4b4053b362222f26894dd3f47` |
| [CRIM4_Q_V4_DC_FRESH_VERIFIER.md](CRIM4_Q_V4_DC_FRESH_VERIFIER.md) | `f8d656403a9fd8aa699f544bbce0a33eea81f77fb11b3925757cf9edd3a03364` |
| [crim4_q_v4_dc_fresh_verifier_check.py](crim4_q_v4_dc_fresh_verifier_check.py) | `09492c04f4610d821b8c6fd0077c043a4deb3b133c2933262ae7dba9d3c2f0ac` |
| [crim4_q_v4_dc_fresh_verifier_observations.json](crim4_q_v4_dc_fresh_verifier_observations.json) | `5dddbbb75299acc74d706a4572a2105b6e3f7c2b0a5f7901f01209525a149855` |
| [crim4_q_v4_dc_fresh_verifier_status_delta.json](crim4_q_v4_dc_fresh_verifier_status_delta.json) | `3a9467f1081e2e45fbd62863d7a04bbad019128b7a1687a2c2acaa46b7cdde5d` |
| [crim4_q_v4_dc_fresh_verifier_inputs.json](crim4_q_v4_dc_fresh_verifier_inputs.json) | `aa48daea8e123f57670eab20ad3d2543d0f983db0dbee14828db16cb906d5be0` |

## Portable reproduction of the new symbolic checks

For historical reproduction, use the following from the repository root.
The reduction checker must read its original frozen reduction, extracted
from ced35bb below, rather than the now-corrected working-tree note.
The other three mathematical inputs retain their frozen bytes. Outputs go
to temporary paths. These commands were not rerun to make the M6,7 correction.
The original reviewer scripts retain their original execution paths;
these are the portable fresh-verifier entry points.

```bash
python audit/crim4_q_v4_fresh_verifier_check.py --repo . --out /tmp/q_v4_fresh_observations.json
python audit/crim4_q_v4_dc_fresh_verifier_check.py --repo . --out /tmp/q_v4_dc_fresh_observations.json
git show ced35bb71c8fa1f4bea18d555b0611d37235afc1:research/CRIM4_Q_FOUR_LEFT_V4_REDUCTION.md > /tmp/crim4_q_v4_reduction_at_ced35bb.md
python audit/crim4_q_v4_reduction_fresh_verifier_check.py --repo . --reduction /tmp/crim4_q_v4_reduction_at_ced35bb.md --out /tmp/q_v4_reduction_fresh_observations.json
```

The saved observations contain the original execution paths. A reproduction
using the published or extracted paths may therefore differ in path metadata
while checking the same frozen mathematical bytes. Preserve the archived
observations; do not overwrite them just to reproduce a check. These are
new symbolic checks, not commands to rerun any older finite SG evaluation.

Final integration checks cover exact copies, relative links, display-math
delimiter pairing, control characters, the staged file allowlist, and the
Git tree. After publication, the coordinator reads back each changed file
at the resulting commit and checks exact content. The separate HANDOFF
commit substitutes only the actual mathematical commit SHA in the reviewed
prefix and appends the fixed historical tail. No new mathematical claim
is introduced by that integration or by the commit metadata.
