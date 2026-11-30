# Main M34 author provenance

This record describes author work only. It is not an independent
review, fresh-context verification, acceptance decision, or self-grade.
The mathematical manuscript is separate and was frozen before delivery
to the independent review roles.

## Mathematical object delivered

- Frozen file: `frozen/CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md`.
- SHA-256: `97e9566a142fbfbe0b6a63084ade6f4f23620addfff38b8cb3c9141b79632ff8`.
- Accepted input HEAD: `9b1535a18da79a7b65d1c0bd6d3033e035957f87`.
- Scope: the shorter A=(1,2,1,1,d,1), the original M34 child
  L=(1,1,2,1,1,d,1,1), and expressly named necessary supports;
  odd d>=3 for the requested result.
- The main manuscript contains the full H/J0/J, Eshort, B/F/P
  arguments, the complete A and L tables, exact domains, collision
  proofs, DFA profiles and source hashes. It uses the separately
  frozen terminal Z/U/V manuscript through its specified sections.
- `MAIN_HANDOFF.json` binds this object and the three frozen author
  contributions. `accepted_source_hashes.json` binds the accepted
  repository sources used directly.

No repository file, external service, branch, PR, email, or commit was
modified by this child author. All author files stayed in this task's
assigned scratch directory for the root's later audited integration.

## Actual named computations

The six source programs and six actual run records below are retained.
Each run record contains its actual command, the source SHA-256,
actual exit code, stdout, stderr and UTC completion timestamp. All six
recorded mathematical program invocations exited 0 with empty stderr.
No earlier failed invocation of one of these six programs is omitted.

| Fresh source | Actual run record | Deliberately limited scope |
|---|---|---|
| `inspect_named_m34.py` | `named_m34_initial_run.json` | Complete symbolic one-step A and L tables, DFA seeds/EE identities and affine collisions |
| `inspect_a_merge_supports.py` | `a_merge_supports_run.json` | Named tentative targets (4,1,d,1) and (3,2,d,1), one-step P/N only |
| `inspect_a_common_supports.py` | `a_common_supports_run.json` | Named shared tentative target (1,2,1,d,1) and short row (4,1,d), one-step P/N only |
| `inspect_a_m23_zero_route.py` | `a_m23_zero_route_run.json` | Named A-M23 child (1,3,1,d,1), tentative zero reply (1,3,0,d,1), and short (1,3,d), one-step P/N only |
| `inspect_a_m23_even_route.py` | `a_m23_even_route_run.json` | New H/J and actual fixed J0 tables, with even domain starting at 2 and a separate literal base |
| `check_final_literal_tables.py` | `final_literal_tables_run.json` | The nine final named parent tables and prescribed reply edges only |

Their matching raw mathematical outputs are the corresponding JSON
ledger files. No script imports or executes an accepted mathematical
program. The old automaton source is parsed with AST solely to obtain
its literal transition table and accepting set. No script evaluates
SG, computes a mex recursively, samples a parameter range, expands a
game tree, invokes an old test/certificate, or runs CI.

The final actual invocation constructed nine explicitly named parent
tables: 81 raw operations and 78 distinct children. It checked 351
within-table affine pair equations on their full domains, 34 specified
positive-reply edges, seven exact non-one source-contract labels, the
single original-parent M34 edge, and the exact fixed OAE prefix.
These counts describe the computation performed; they are not proof
acceptance or a grade. Positive values still require the mathematical
source contracts and complete mex arguments in the frozen text.

The root author separately supplied Eshort and B/F/P contributions.
Their frozen mathematical hashes are in `MAIN_HANDOFF.json` and the
main manuscript. The root's own actual runs and two corrected
rejecting-state draft errors remain in its separate provenance; this
main author's six run records do not purport to include those runs.

## Rejected or unused drafting routes

All corresponding one-step ledgers are retained; they were not deleted
when a route ceased to be useful.

1. The tempting common target (1,2,1,d,1) cannot be SG 1: its D2
   move reaches the accepted (1^3,d,1)=1. It was therefore not used
   as a reply for either of A's middle merge children.
2. The tentative target (4,1,d,1) was rejected as an SG-1 reply
   after the author examined its drop child (4,1,d). That shorter
   six-child analysis uses old G(3,1,d)>=4, Pi_d=(4,0,d)=2,
   three P children, and old G(4,1)=3, giving a value-one drop
   target. This exploratory short-row argument is not a dependency
   of the final manuscript and is not promoted as a separately
   reviewed new theorem.
3. The shared target (1,4,d,1) is excluded from SG 1 by its M23
   move to accepted (1,d+4,1)=1, S2 Section 2.1 at positive odd
   d+4. No full table or positive value was assumed for that target.
4. The tentative zero reply (1,3,0,d,1) was inspected only for
   one-step P/N and then abandoned. No exact SG value for it is
   claimed. The shorter (1,3,d) was later recognized as an already
   proved Four Part III.3 row; no new result for it was needed.
5. The ultimately used (3,2,d,1) route was proved by the root's
   distinct short B/F supports, actual P1 base, and odd induction;
   it was not inferred from its rejecting DFA state or the first
   tentative-target inspection.

The successful M23 route is instead J_(d-1), with J_c=(1,3,1,c,1)
at even c>=0. Its actual c=0 base and full induction are included
in the mathematical manuscript. The original pre-integration
`M23_EVEN_REPLY_FRAGMENT.md` is preserved at SHA-256
`846bb174b20d2aca330d58e4b3435cc95c86d6e476ebcecaace0807841e746d1`.
Before freezing the integrated main text, an overbroad sentence in
that fragment's collision prose was corrected: only the noninitial
decrements D2-D5 have length five, while D1 is one of the explicitly
listed six length-four children. The complete tuple table and its
collision conclusions did not change.

## Read and assembly corrections

One source-search command initially looked for accepted note basenames
at the repository root and returned exit 2 because those files are in
`research/`. The corrected read used that directory. This was a path
lookup failure, not a mathematical check.

During manuscript assembly, mechanically renumbered subsection
headings briefly had duplicated digits. They were corrected before
the mathematical freeze, without changing tuples, source contracts or
mathematical results. A malformed line break in the dependency prose
was also corrected before freezing. The final literal-table checker
was then run once, with the actual record retained as listed above.

The final frozen bytes remain unmodified after their hash was sent to
the root for independent review. Later requested revisions, if any,
must receive a new frozen object and hash; the present object and run
records should remain archived.
