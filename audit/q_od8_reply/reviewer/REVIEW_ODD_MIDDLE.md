# Independent review: odd middle support for O-D8

## Verdict and byte binding

**ACCEPT. P0: none. P1: none. P2: scope and endpoint guards below, already respected by the manuscript.** No repair text was supplied or applied.

Reviewed file: `CRIM4_Q_O_D8_ODD_MIDDLE_SUPPORT.md`.

SHA256: `c814b13cd399d19d1f3e060ef6b2e1f550eac75857be837801fab0d0b1e06405`.

Accepted old-source pin: `e223fab2ac62853f5fba48fcc040e4f5ea14294a`. The file was hash-checked before decoding its mathematical text. Old sources were obtained from the exact `research/` paths with `git show`, hash-checked, and compared with working bytes. No historical audit copy was substituted as a mathematical input.

The accepted claims are exactly

\[
G(2,1,0,0,d,0,0)=1,\qquad
G(2,1,0,0,d,0,1)=2\quad(d\ge3\text{ odd}),
\]

and the two stated replies from the specified E children. This note alone establishes no E value or O-D8 closure.

## Independent reconstruction

The Reviewer wrote `review_core.py`, `contracts.py`, and `review_initial_supports.py` from the game rules and frozen mathematical text. The checker does not import or execute author code, old checkers, or an SG evaluator. It generates exactly one layer of moves for each named source; no recursive traversal or parameter sweep exists.

For each generated move the complete affine tuple is compared with the frozen table, including every operation label and the complete partition into duplicate groups. Every pair of distinct displayed rows is then tested by solving all coordinate equations over the whole parameter domain. Every DFA profile is regenerated from the tuple and compared with the manuscript's actual prefix, prefix state, least exponent, seed state, EE image, suffix and final state. The transition and accepting literals are read by AST without importing the old module.

| Family | Raw operations | Different rows | All-domain row pairs | EE profiles | Complete mex |
|---|---:|---:|---:|---:|---:|
| T=(2,1,0,0,d,0,0) | 10 | 6 | 15 | 6 | 1 |
| F=(2,1,0,0,d,0,1) | 11 | 8 | 28 | 8 | 2 |

The exact T duplicate groups are M23=M34=M45 and M56=M67=drop. All six children have accepting final state 2, so the complete option-value set is {0}.

For F the groups are M23=M34=M45 and M56=M67. The first seven rows have DFA state 5, and drop has accepting state 2. Positive values and exclusions were therefore checked independently of DFA rejection. D7 is the just-proved T=1; M56/M67 is the old Wj=1. The other five rows have legal value-two replies, giving complete mex 2.

## Positive contracts, replies and actual endpoint

The following uses were checked as full tuples with exact parameter substitutions:

| Reply or exact row | Accepted contract |
|---|---|
| F D1 child, drop | Crect=(1,1,0,0,d,0)=2, Four Part I.6, odd d>=3 |
| F D2 child, drop | Kold=(2,0,0,0,d,0)=2, Cgap Section 4 (7), odd d>=3 |
| F D5 child, D1, d>=5 | CF=(1,1,0,0,d-1,0,1)=2, Four Part I.7; d-1 even >=4 |
| The same row at d=3 | The separate actual CF2=(1,1,0,0,2,0,1)=2, Closure Section 3.6 |
| F M12 child, M23 | Wold=(3,0,d,0,1)=2, Four Part I.4.3, odd d>=3 |
| F M23/M34/M45 child, M12 | The same Wold, unchanged odd parameter |
| F M56/M67 exact value | Wj=(2,1,0,0,d,1)=1, Six-D6 Section 4.2 (4), odd d>=3 |

The c>=4 CF theorem was not extended to 2. The actual d=3 central child and its D1 move to CF2 were checked as fixed tuples. No induction on T or F is used.

The two E-child replies were separately checked: `(2,1,0,0,1,d-1,0,1)` M56 reaches F_d, and `(2,1,0,0,d+1,0,1)` D1 reaches CF_(d+1), with least even parameter 4. The Reviewer additionally verified that these sources are E's D6 and M56 children. These are replies from E children, not direct value-two options of E.

## Actual execution and evidence

The shared independent run `commands/initial_supports_01/` reviewed this manuscript and the even-left manuscript together. It ran once, exited 0 and produced empty stderr.

- Actual UTC start: `2026-11-30T21:55:29.972543+00:00`.
- Actual UTC finish: `2026-11-30T21:55:30.055715+00:00`.
- Executing script SHA256: `233bde92d9e32d628363e37ae760adc2e5684814198bd1bd45f9718cf6c55270`.
- Shared core SHA256: `a648336fe901c0a9669670b3eb11c8e76c4c68bffb973b7a7613cabf1ac380dd`.
- Contract module SHA256: `f8cd2c1ee46a84e2010c59a54b5ede2102794ac73ec0b3a13f2b31c6457d8075`.

The exact pre-execution bytes of all three files and the runner, actual argv, UTCs, exit code and raw streams are retained. Detailed tuples, all pair equations, traces, replies, source substitutions and mex certificates are in `initial_supports/observations.json`. This observation record is generated Reviewer evidence, not an author assertion used as a premise.

P2 guards: local F/T names are scoped by their full tuples; CF2 is a fixed old base; rejecting DFA states do not identify positive nimbers; no O equality or parent closure is concluded here.
