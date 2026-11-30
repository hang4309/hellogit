# Author provenance for the bounded I investigation

This is an author record, not an independent mathematical verdict.
The fixed accepted source commit is
`629f24039300527772a9952a8ee9517f85623701` in
`/workspace/scratch/ed9e1de5dec9/open-math-research`.
All new files are confined to
`/workspace/scratch/e844b1884790/q30_iodd_two_author`.
The repository and earlier frozen author directories were not edited.

## Result and limit

The manuscript establishes the lower bound `G(I_d)>=2` for odd
`d>=3`, and an exact conditional reduction of `G(I_d)=2` to three
specified child exclusions when `d>=5`. At `d=3`, a fourth exclusion
for the actual fixed child `(1,1,1,1,1,2,1)` remains. It does not
prove any of those exclusions, the proposed equality `I=2`, or a
counterexample to either reported candidate `L=2` or `R=2`.

The only expanded complete successor table is the new named family
`I_d=(1,1,1,1,1,d,1)`. There are 14 raw operations, 14 distinct
children, and 91 exact affine row-pair comparisons on odd `d>=3`.
These figures describe this table only; they are not audit counts.
The separate edge script checks four explicitly stated old-value
reply identities and three conditional `L/R -> I` identities.
It does not expand the successors of any residual child.

## Source and execution method

Accepted source bytes were acquired with explicit `git show` calls
against the fixed commit. Each local source copy has its own retained
command, stdout bytes, stderr, and exit record. The old DFA Python
file was read as text and parsed using `ast.literal_eval` on its
literal transition and accepting-state assignments. It was not
imported or executed. The new DFA calculation consists of exact
prefix states, the least-parameter seed, an `EE` fixed-point
identity, and a suffix state for each of the 14 named rows.
Rejecting states were not treated as positive nimbers.

No SG evaluator, recursive game tree, parameter sweep, old
mathematical script/test/certificate execution, or CI was used.
The external issue reports were motivation provided by the parent;
their asserted finite values are not mathematical premises here.
Source searches for a direct accepted boundary theorem did not
supply one, and the resulting `d=3` gap is retained explicitly.

Every command run through `record_run.py` has a retained command
array, stdout, stderr and actual child-process exit code. Executed
new Python file contents are also copied into their run directories.
For inline `python -c` reads, the exact source is part of the saved
command array. No failed run is discarded or renamed as a success.

## Actual run inventory

| Run | Purpose |
|---|---|
| `001-fixed-source-read` | Read initial accepted source blobs at the fixed commit |
| `002-exact-target-search` | Search source text for precise accepted tuple contracts |
| `003-one-complete-i-table` | Construct the complete I table, affine collision checks, and exact DFA identities |
| `004-additional-accepted-contracts` | Read further accepted support statements and exact parameter domains |
| `005-possible-old-two-replies-search` | Search source text for direct old value-two replies |
| `006-d3-boundary-source-search` | Check the limited accepted statements relevant to the actual boundary |
| `007-exact-two-reply-contracts` | Read the two direct positive-value reply contracts used in the manuscript |
| `008-seven-literal-edges` | Check the four exclusion edges and three conditional L/R-to-I identities |
| `009-inspect-freeze-input` | Read the actual edge-run result and the complete manuscript |
| `010-review-packaging-inputs` | Read the actual run statuses, I-table output, wrapper source, and copied-source names |
| `011-freeze-author-manuscript` | Bind source hashes and create the frozen author manuscript |

Runs 001 through 010 returned actual exit code 0. Run 011's result is
recorded by the same wrapper after packaging finishes; consult its
actual `status.json`, rather than interpreting this document as its
result. The manuscript remains subject to independent Reviewer and
fresh Verifier work.
