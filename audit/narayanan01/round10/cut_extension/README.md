# Round-10 cut-extension author scratch

Primary frozen author note:

`MIXED_FIBER_TOTAL_BUDGET.author.md`

Frozen SHA256:

`32296ac3214287e0f096e330fe75f03aa16dbbd3628e6ab7a805130334cbe128`

The first frozen version, SHA256 `1b070f65e63a631fc14972b5b198b34685d95789908f0fbf494d80c308e0493a`, is retained in `frozen-v1/`. Version 2 adds only the explicit convention that a fiber with no local P/B sources is omitted, avoiding division by an empty local target set. The mathematical nonempty-fiber statements and all formulas are unchanged.

The note proves an exact fixed-outside-occupation local criterion for K5 fibers, a sufficient total budget for arbitrary five-point supports, and a conditional partial-release formula using the entire current table. It does not prove the full permanent inequality or exhibit an ambient graph with a genuinely deficient B after every prior rule.

## Author diagnostic scope

`local_capacity_diagnostic.py` was executed once during exploration with:

    python /workspace/scratch/narayanan-round10-20261202/cut_extension/local_capacity_diagnostic.py

It builds exactly one fixed K5 local incidence graph: 24 P sources, 20 B sources, 45 targets. The author run checked the target inverse degrees, found 44-source matchings after deletion of each of the 45 target columns, and computed three artificial outside-capacity patterns with exact rational arithmetic. Those 45 finite checks are not the proof of the arbitrary-column theorem: the note proves the existence of each avoiding matching from the strict integer Hall surplus. No ambient graph or original-Gamma-qualified ancestor family is claimed by these capacity patterns.

The original tool run reported exit code 0 and these capacity values:

| Artificial pattern | Total outside occupation | Smallest P row | Smallest fixed B Lambda | B rows below one |
|---|---:|---:|---:|---:|
| One D column occupied by one | 1 | 7/4 | 94/105 | 4 |
| One V column occupied by one | 1 | 13/8 | 1499/1560 | 8 |
| Three D columns of one B each occupied by 1/3 | 1 | 43/24 | 192/215 | 8 |

A subsequent read of the same fixed incidence data checked the overlap counts used to derive equation (10): the chosen B's other two D targets each have 4 of their 8 P predecessors incident with the distinguished D target; its twelve V targets each have 2 of their 4 P predecessors incident with that target. The analytic formula gives Lambda(1/3)=329/330. The fractional 1/3 single-column case is an algebraic specialization in the proof, not a claim that an ambient graph has been built.

No old test suite, graph-order sweep, Lean, Lake, or CI was run. No repository or remote file was written. The author diagnostic is not independent review and is not labeled PASS.

## First executable continuation

Compute each concrete candidate fiber's actual complete outside occupation H after original Gamma eligibility, all current unit normalizations, and all already applicable transfers. Remove the whole rows of all local P/B sources before measuring H. If H<=1, use the avoiding-target matching mixture. If H>1, seek genuine old-row release or genuine nonlocal modern output of at least H-1, and sum a shared ancestor's release only once. The note's equation (7) gives the explicit partial-release target. No family is called a remaining obstruction merely because its maximum z is large or one old row has eta=0.
