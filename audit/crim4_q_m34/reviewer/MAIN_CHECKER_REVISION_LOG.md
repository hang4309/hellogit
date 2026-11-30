# Main checker revisions and actual failed execution

The frozen mathematical manuscript is unchanged at SHA-256
`97e9566a142fbfbe0b6a63084ade6f4f23620addfff38b8cb3c9141b79632ff8`.
The previously sealed auxiliary review and its artifacts are unchanged.

## v1: actual exit 1, preserved in full

`runs/main_v1/source/` contains the exact source bytes frozen before the
first mathematical checker execution. Its actual command and timestamps,
stdout, stderr and return code are retained in that run directory.

The program completed H, J0, J, Eshort, B and F. In the P M12 row it
stopped at a strict assertion on the prose source-domain annotation:
the manuscript says `Bare at odd $d\ge3$`, whereas the reviewer's
comparison expected `Bare at odd d>=3`. The reviewed tuple, reply,
source theorem and domain were not changed by this failure. This is
an error in the reviewer's formatting normalizer, not a mathematical
counterexample or a rejected proof version.

## v2: sole source change before execution

The reviewer's `clean` helper now maps the manuscript's LaTeX `\ge`
to the equivalent ASCII `>=`, in addition to removing inline math/code
delimiters. Every mathematical check and every exact input remains the
same. The new checker bytes must be frozen in `runs/main_v2/source/`
before running, and all actual results must be retained there.

The v2 bytes were frozen before the actual execution. Its recorded
command returned exit code 0 with empty stderr. All nine complete
tables, the required literal P1 base, source-range calls, strict
induction replies, 351 collision decisions and finite DFA identities
completed. The actual observations are retained in
`runs/main_v2/observations.json`. No further checker revision or
mathematical execution was performed.
