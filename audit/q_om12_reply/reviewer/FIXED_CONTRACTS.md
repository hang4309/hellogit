# O-M12 continuation: fixed accepted-source contract inspection

Fixed accepted input: `30f25b37b1f39a9080e8f2e5ce915bb01853c821`.
The actual repository HEAD was observed to equal this pin. All five
listed source files were retrieved with `git show` and compared with
working bytes; every comparison matched. This document records source
contracts only and accepts no new author manuscript.

| Contract | Literal statement and exact domain | Material boundary/dependency facts |
|---|---|---|
| Cgap | `G(1,1,0,0,1,d,1)=1` for odd d>=3; `CRIM4_Q_D4_CGAP_OBSTRUCTION.md` equation (1), full proof in §6 | The proof has an actual C1 conjugate `(1,1,1,3,1)` and strict d-2 induction. Its EvenL call is d+1>=4. Its companion and supports precede Cgap. The quoted (1) domain is odd d>=3; a use at 1 would require the explicit actual base, not a silent extension of (1). |
| Wj | `G(2,1,0,0,t,1)=1` for odd t>=3; `CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md` §4, (4), literal table §4.2 | It is distinct from Wv=(2,0,1,0,t,1) and Wp=(3,1,0,t,1). Its central child's D6 reply uses the proved even E^j at t-1>=2; its drop child D1 uses the old C-row. No Wj1 or even-Wj value is supplied by this contract. No induction on Wj, A or H is assumed. |
| Told | `G(1,1,0,0,0,d,1,0)=2` for odd d>=3; `CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md` §6, (12) | Exact terminal zero is retained. The proof uses double-zero supports, A3 even>=2, specific OAE suffix calls, R3 and F3. It does not assume T1 or any value of O. The three internal zeros matter. |
| Game | Positive coordinate decrement with leading-zero trim only; every adjacent merge; final-coordinate deletion | Internal and final zeros remain. All reply indices must be local to their displayed source. |
| DFA | Literal 17 states, start 0, E/N columns, accepting `{0,1,2,4,10,14,16}` | Parsed as inert AST data only. No old checker execution; rejecting states do not supply positive nimbers. |

The first three claims are accepted source contracts at the pin.
No source-domain concern was found in this inspection. Future new
manuscript calls still require independent tuple, parity and lower-bound
checks, including the actual odd d=3 endpoint.

`fixed_source_identity.json` records all five SHA-256 bindings and
byte comparisons. `fixed_source_excerpts.json` retains the exact
relevant mathematical source excerpts and literal DFA data.

Source SHA-256 values:

- Game: `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67`.
- DFA: `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66`.
- Cgap: `b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1`.
- Wj source: `1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973`.
- Told source: `c7e6df9c3f4b0cd2e80b2ffaea771cc7c443b62d37c3ff83205c4b7b66237055`.

The previous `reviewer_om67` package is left untouched. No new author
draft, author checker, or author observation file was read during this
source inspection. No SG evaluator, recursive tree, parameter sweep,
old mathematical program or CI was run.
