# Shared A / even Y continuation: preassembly navigation review

## Verdict and exact review scope

**No actual navigation defect was found in the supplied preview.**
P0 findings: 0; P1 findings: 0; P2 findings: 0.

This is a navigation-preview review only. It neither accepts the four
mathematical proofs nor establishes that independent mathematical review,
fresh verification, assembly, commit, or remote publication has completed.
The retrospective acceptance language in these prospective publication
pages is conditional on the parent's stated gate: both mathematical roles
must accept all four frozen manuscripts before application. This review
was performed without waiting for or presuming that verdict.

I did not edit the repository, the preview, or the preparation script.
I did not execute the preparation script or a mathematical checker, read
an author checker, run SG evaluation, expand a game tree, or rerun old
mathematical tests. The independent mechanical queries here checked bytes,
links, headings, preserved text, and literal affine tuple indices only.

## Hash-bound inputs

Repository: `/workspace/scratch/41e6a1a96562/open-math-research`.
Observed HEAD at start and finish:
`40ef6b9aef3663d4e1efbb1dd70541d7291ef0de`.
The actual repository worktree was clean at both observations.

The following supplied hashes were verified before contents were read:

- `prepare_om67_navigation.py`:
  `bb704fc568e6bcb61d145bae544f9c7ab1cba1e55d062a39b82baff71113614c`.
- `om67_navigation_preview_manifest.json`:
  `52e8b46b1b1504c7a70557602285d7cae2a8186158cd5577fe205746da989dff`.

All five prospective navigation files match that manifest:

| Preview path | SHA-256 |
|---|---|
| `HANDOFF.md` | `566e04d46cf45fd15dd25afd9427c38fe811bfd79a6059364b9c79efdf0ef4ea` |
| `research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md` | `211440b84b4be42336a7360ccadd6919f4d75b6151dff1b61e5c15fc4491003a` |
| `research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md` | `918f69bd79b323b4f58c5e182040fb8d25243dc576b77add1e913749c3b6ba86` |
| `research/CRIM4_Q_D4_O_TWO_REDUCTION.md` | `55e4c50257f9207a2e55a88b04bd3267098439d2cb88cabc4208a9be5fdb2ce8` |
| `research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md` | `90852ca3927483a3046a12e61db6b69a390f4199971c577ea8f74a34a797e45e` |

The four frozen mathematical sources were hashed before reading their
scope/dependency passages. Each preview research copy is byte-identical
to its source in `om67_frozen_inputs/`:

| Frozen/preview mathematical filename | Observed SHA-256 |
|---|---|
| `CRIM4_Q_O_M23_M67_SHARED_REPLY.md` | `aa1a7a34c60b18a2374353782ce93969ca635db159008fb215ca12152978e155` |
| `CRIM4_Q_O_M67_EVEN_REPLY.md` | `11c0e70a7e360f92a2c1b205c3940a149fb2dd3d3deb2c0a37fcf9dc248b3c64` |
| `CRIM4_Q_O_M67_TERMINAL_CANDIDATE_OBSTRUCTIONS.md` | `ddb094e50841ac84e5438e7b5b6831f7afdec4f5c57c2919f15314f6ccb873f3` |
| `CRIM4_Q_O_M67_TERMINAL_TWO_SUPPORT.md` | `e5a45d2d15167d7a0f9f2c43b22585b1f406eca9427b7a6f0f4a8c87ab70789e` |

The common terminal-support hash quoted by the other manuscripts matches
the actual frozen source above. These byte checks do not themselves
establish mathematical acceptance.

## Scope, literal replies, and correct closure count

The main A manuscript and its navigation restrict
`A_c=(1,2,0,0,c,1,1)=2` to even `c>=4`. The independent Y manuscript
and its navigation restrict `Y_c=(1,1,0,0,0,c,1,1)=2` to the same domain.
For odd `d>=3`, substitution `c=d+1` satisfies those bounds, including
`d=3` through `c=4`.

An independent affine-coordinate query represented coordinates as
`a*d+b`, with no sampled parameters or game values. It checked these
literal source and reply indices:

| Operation source | Local operation | Complete target |
|---|---|---|
| `O_d=(1,1,1,0,0,1,d,1,1)` | M23 | `(1,2,0,0,1,d,1,1)` |
| `O_d` | M67 | `V_(d+1)=(1,1,1,0,0,d+1,1,1)` |
| O-M23 child | M56 | `A_(d+1)=(1,2,0,0,d+1,1,1)` |
| O-M67 child | M23 | The same `A_(d+1)` |
| The same O-M67 child | D3 | `Y_(d+1)=(1,1,0,0,0,d+1,1,1)` |

The three reply edges originate in exactly two distinct O children.
The prospective navigation counts two O exclusions, with the Y route
an alternative proof of the same M67 exclusion. It does not count three
closures, confuse O-local rows with original-parent rows, or describe
O itself as moving directly to A or Y.

The query also checked the four remaining noncentral children and the
central child:

| O operation | Complete child |
|---|---|
| D2 | `(1,0,1,0,0,1,d,1,1)` |
| D8 | `(1,1,1,0,0,1,d,0,1)` |
| M12 | `(2,1,0,0,1,d,1,1)` |
| M89 | `(1,1,1,0,0,1,d,2)` |
| Central D7 | `(1,1,1,0,0,1,d-1,1,1)` |

Four additional index checks reconstructed V's two terminal candidates
and their respective D2 replies. Thus fourteen literal affine identities
were checked in total. The candidate-obstruction paths correctly have
two edges from V and are not counted as V's direct value-two replies or
additional O closures.

## Quantifiers and unchanged original-parent scope

All current preview entries consistently state four universal noncentral
O conditions: `D2,D8,M12,M89`. For a general fixed odd parameter the
separate central condition makes five pointwise conditions. At `d=3`,
the actual O1=2 reply removes the central condition and leaves four.
For larger odd d, using the central decreasing reply still requires
an established smaller `O_(d-2)=2` premise.

The universal four-row condition is described as equivalent to all-odd
O=2, with neither side established by this continuation. Original D4,
O=2, the original-parent equality, general Q=3 and the staircase formula
remain open.

The original parent remains `13/18` closed for odd `d>=5`, with
`D3,D4,D5,M23,M45` open, and `12/18` at `d=3`, where D7 is also open.
Current next-step text consistently selects the remaining O-M12 child
`(2,1,0,0,1,d,1,1)` without assuming its value. Previous O-D3,
O-D6/M78 closures and their domains are retained.

The frozen Y note records its own single-manuscript consequence at the
fixed six-row input: it removes only M67. The combined preview instead
uses the shared A theorem to remove M23 and M67 and counts Y as an
alternative for M67. These two differently scoped accounts are consistent.

## Source boundaries and local aliases

The prospective source descriptions agree with the frozen manuscripts:

- The common support states `(1,0,0,c,2)=1` and
  `(1,0,0,0,c,2)=2` for even `c>=2`.
- Shared A imports the first support; Y imports the second. Their stated
  dependency lists do not use each other's main theorem. Neither invokes
  an O equality or an original-parent equality.
- The old EvenL contract remains restricted to even `c>=4`. The fixed
  `(2,0,0,2,1)=1` base is explicitly attributed to the new shared proof,
  with its stated central conjugate and B2/B3/A4 dependency boundary.
- A and Y themselves are not extended to `c=2`; the earlier odd-Y
  obstruction is not confused with the new even-Y claim.
- The candidate-obstruction families are written with full tuples and
  their own positive-odd/even domains, rather than being silently
  identified with the shared A family.

The old Q status shorthand `A>=3` is replaced by the explicit
original-D4 short candidate `(1,1,0,1,1,d,1)` with `G>=3` on odd
`d>=3`. The tuple matches the old original-D4 definition, and the
lower-bound domain matches `CRIM4_Q_D4_CGAP_OBSTRUCTION.md`, equation (2).
It is distinct from the new shared `(1,2,0,0,c,1,1)` A family.

These checks compare stated contracts and attribution; they are not an
independent proof of the imported or new positive values.

## Links, supersession, and preserved bodies

The preparation script was parsed as data. Independent reconstruction
from its literal text and the clean pinned repository exactly matched
all five prospective navigation files. No preparation-script function
was imported or executed.

The preview has one new Section 33 heading:

`33. Shared even replies close O-M23 and O-M67 (1 December 2026)`

Its derived anchor is:

`33-shared-even-replies-close-o-m23-and-o-m67-1-december-2026`

All five new references to that anchor resolve in the preview overlay.
Research hygiene is uniquely Section 34. No existing Markdown reference
to `#33-research-hygiene` was found in the repository or preview.

There are 24 newly introduced local Markdown link occurrences. With the
preview overlay taking precedence over the repository, 21 resolve to
actual files, including all five anchored references. The other three
consistently name the explicitly planned
`audit/CRIM4_Q_O_M23_M67_REVIEW.md` output. That audit and its evidence
README are not assembled yet; their future availability or contents are
not claimed as verified here. Their planned status is not a preview defect.

Byte/text comparisons established:

- Q Sections 1-32 are unchanged; the previous hygiene content is unchanged
  apart from its section number. Current checkpoint/status text explicitly
  supersedes the prior nine/eight/six-row wording.
- The old O page body and earlier headers are unchanged after insertion
  of the new header, which explicitly supersedes their old counts.
- The original-parent file from `**Status:**` onward is unchanged.
- The proof-plan prefix before its current-Q checkpoint is unchanged.
- The HANDOFF marker-to-EOF history is byte-identical to the repository.

The protected HANDOFF history is exactly `17004` bytes, SHA-256
`a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45`.
Its historical text and known pre-existing references were not rewritten.

## Handoff boundary

This report concerns the supplied preassembly preview and remains
separate from mathematical acceptance. The parent will request an
application-time check after the gated package is assembled. That later
check must observe the actual audit/README, final new links, actual
repository outputs, and preserved hashes; none of that later availability
is inferred merely from this preview.
