# Correction to the baseline audit's description of the current graph

This note corrects a scope-description error in `BASELINE_FORMAL_AUDIT.md`,
whose original bytes and SHA256 are preserved as historical audit evidence.
That report remains correct about the inspected baseline Lean types, its
actual compilation results, and the stopped ordinary-root eight-core
application. Its references equating the **current** requested R50+x graph
with a graph formed by deleting only `x7,x9` are inaccurate.

The resumed public specification has SHA256
`8e31cd0c226523ef7458d358eeaba61a7a6d676bb95b6f0ad68445255a0f5e1d`.
It identifies the current graph as the R50 graph extended/modified with a
twelfth core vertex x whose **core neighbourhood is exactly `{0,5,10}`**,
the universal ordinary clique, four C5 satellites, and the original K gate.

Three constructions must be distinguished:

| Construction | Identifying data | Status in this resumed audit |
|---|---|---|
| Current R50+x | x has exactly core neighbours `{0,5,10}` | The graph application specified by the current public contract |
| Stopped exploratory weak-x route | An ordinary x loses only edges `x7,x9` from the R50 carrier; the old eleven core vertices plus x form twelve exceptional vertices | Read-only historical exploration; not the current graph |
| Stopped ordinary-root main route | A new eight-core graph `{v,u,p,z1,z2,x,b1,b2}` and its `N≥32` parameterization | Read-only historical application of a different abstract interface |

In particular, “not the old eight-core graph” does not establish that the
current graph is the old two-edge-deletion graph. The current graph makes
x substantially weaker on the core. No claimed graph fact or control from
either stopped graph is transferred to it by this audit.

The new Lean contract is also limited to finite counting and scalar
inequalities. Its graph interpretation, exact legal I operations, physical
source/column identities, induced supports, and application of the original
K gate remain analytical obligations.

The frozen baseline report hash remains
`86a22cfb4e68defe333e9e34a5545f813fd6256488bcd440b3954920e2e57925`.
Read that report together with this explicit correction.
