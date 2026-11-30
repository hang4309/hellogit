# Independent Reviewer verdict: the odd five-left I two-value reduction

**Verdict: APPROVE the exact lower bound, residual equivalences and conditional consequences. P0: none. P1: none. P2: author execution-history certification is excluded.**

Reviewed frozen manuscript: `CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md`, SHA-256:

`0073c2bfdf848d87b86acd8457d68aea7e986896b5a0dafd3dff3a3546402fd9`

The hash was matched before mathematical reading. All eleven source files were retrieved with `git show` at fixed accepted checkpoint `629f24039300527772a9952a8ee9517f85623701` and hash-checked before use. Working-tree source/navigation files were not used. Previously sealed O/R/S report directories were not changed.

I did not read the author's programs, actual outputs, manifest or any new Verifier verdict. No external finite SG report was fetched or used as a mathematical premise.

## 1. Exact accepted result

For every odd integer d>=3, let

\[
I_d=(1,1,1,1,1,d,1),\quad
U_d=(1,0,1,1,1,d,1),\quad
V_d=(2,1,1,1,d,1),\quad
W_d=(1,1,2,1,d,1).
\]

The unconditional result is

\[
\boxed{G(I_d)\ge2.}
\]

For odd d>=5, the accepted exact conditional reduction is

\[
G(I_d)=2\iff G(U_d)\ne2\ \land\ G(V_d)\ne2\ \land\ G(W_d)\ne2.
\]

At d=3 there is a genuinely different residual condition:

\[
G(I_3)=2\iff
G(U_3)\ne2\ \land\ G(V_3)\ne2\ \land\ G(W_3)\ne2\ \land\ G(K_*)\ne2,
\]

where the actual fixed tuple is

\[
K_*=(1,1,1,1,1,2,1).
\]

The corresponding negative forms are also correct: I!=2 exactly when at least one of the relevant residual children equals two. Under that condition the option set contains 0,1,2, so I>=3. No residual child is proved to equal two or avoid two.

This verdict does **not** prove I=2. It does not unconditionally prove L!=2 or R!=2, assign their exact values, close original D4 or any other parent row, or establish a general Q/staircase result.

## 2. Complete one-step table and exact DFA identities

The named parent I has seven positive coordinates, six adjacent pairs and a final deletion. I independently generated exactly those fourteen operations and compared every child with the frozen table, including D1's leading-zero trim. There are fourteen distinct child tuples for every odd d>=3.

All 91 distinct-row pairs were checked by exact tuple-length comparison and simultaneous affine coordinate equations. No equality is possible on the full odd d>=3 domain, including d=3. No finite parameter sample was used.

Only the literal TRANSITIONS assignment and the literal set argument of ACCEPTING were extracted by AST from the pinned old DFA source. No old module or function was executed. The data have 17 states, initial state 0, E/N columns and accepting states `{0,1,2,4,10,14,16}`.

For all fourteen children I independently reconstructed the canonical word `u E^(d+b) v` and checked every printed prefix, state and tail:

\[
q=\delta(0,u),\qquad r=\delta(q,E^{3+b}),\qquad
\delta(r,EE)=r,\qquad s=\delta(r,v).
\]

All fourteen profiles and EE fixed-point identities match. Since every allowed d is 3+2k, these identities establish the classifications on the unbounded domain. D1 and drop are exactly the two P rows, with final states 2 and 14. States 5 and 12 are not interpreted as positive nimbers.

## 3. All completed no-two rows have valid reasons

The table's proof partition is complete:

| I operation(s) | Exact reason the child avoids two |
|---|---|
| D1, drop | Exact zero by the complete-domain DFA identities |
| D3 | The tuple `(1,1,0,1,1,d,1)` has the accepted lower bound at least three |
| D5 | Exact old D6 short interface `(1,1,1,1,0,d,1)=1` |
| D7 | Exact old odd terminal-zero tuple `(1,1,1,1,1,d,0)=1` |
| M23 | Exact old M34 short interface `(1,2,1,1,d,1)=1` |
| D6, only for odd d>=5 | Exact even five-left interface `(1,1,1,1,1,d-1,1)=1` |
| D4, M45, M56, M67 | The four actual value-two replies below |
| D2, M12, M34 | U,V,W remain unresolved |
| D6 at d=3 | K_* remains unresolved |

The four reply identities were independently checked as single legal operations:

| I row | Displayed child | Local reply | Exact accepted value-two target |
|---|---|---|---|
| D4 | `(1,1,1,0,1,d,1)` | D1 and leading trim | SecondZero `(1,1,0,1,d,1)` |
| M45 | `(1,1,1,2,d,1)` | D1 and leading trim | LastLeftMerge `(1,1,2,d,1)` |
| M56 | `(1,1,1,1,d+1,1)` | drop | FourEvenRow `(1,1,1,1,d+1)` |
| M67 | `(1,1,1,1,1,d+1)` | D1 and leading trim | The same FourEvenRow |

Each source child has an option of value two and therefore cannot itself have value two. No exact value is inferred for those source children.

I read the actual positive source contracts and domains. SecondZero and the five-coordinate LastLeftMerge target both include odd d=3. The LastLeftMerge source's separate X_d(4,2) conclusion has a narrower domain, but that separate conclusion is not the theorem used here. The two short interfaces from old D6 and M34 are the exact different tuples listed above; their proofs do not assume a new I=2 theorem. FourEvenRow is valid for positive even c, and its call is c=d+1>=4.

## 4. The d=3 boundary is preserved

The even five-left theorem has domain even c>=4. Under d=5+2k, its required parameter c=d-1 equals 4+2k, so the D6 call is valid for every odd d>=5.

Under the full odd parametrization d=3+2k, however, c=d-1 equals 2+2k. At the endpoint d=3 it is c=2, outside that theorem. The actual D6 child is K_*, not the all-ones S7. I checked the fixed identity K_* D6 -> S7, but it gives no no-two certificate from the cited standalone S7 information.

The accepted short-base source explicitly proves only its fixed six-coordinate K=(2,1,1,1,1,1)=1 and hence S7!=1; it supplies no exact S7 value. That no-one statement cannot certify K_*!=2. The manuscript correctly leaves K_* unassigned and retains it in the d=3 residual conjunction. No finite SG certificate is imported to remove it.

All remaining positive imports include d=3; the FourEvenRow call is c=4 there. The complete DFA identities themselves cover the central d-1=2 coordinate. No induction or unproved smaller-parameter positive base is needed for this reduction.

## 5. Mex logic and the L/R conditional consequences

I D1 supplies an actual zero option for all odd d>=3. I D7 supplies the accepted value-one option `(1^5,d,0)`. Hence 0 and 1 are always present, proving the unconditional lower bound I>=2 independently of every residual condition.

Once 0 and 1 are present, the mex is two exactly when no option equals two. The complete table and the valid exclusions leave precisely U,V,W on odd d>=5, and additionally K_* at d=3. This establishes both directions of the main equivalences and their negative forms. It does not settle any member of those conjunctions.

For the distinctly named reported candidates

\[
L_d=(1,1,1,2,1,d,1),\qquad R_d=(1,1,1,0,1,1,d,1),
\]

I checked all three literal identities:

\[
L_d\xrightarrow{D4}I_d,\qquad
R_d\xrightarrow{M34}I_d,\qquad
R_d\xrightarrow{M45}I_d.
\]

They prove the one-way implication **if I_d=2, then L_d!=2 and R_d!=2**. The premise I>=2 is insufficient for that inference; the manuscript correctly requires the appropriate residual conjunction first. It does not claim R=1 or another exact value, and it does not claim an analytic counterexample to L=2/R=2 before closing the residuals.

Only I's full one-step table was expanded. No complete U,V,W,K_*,L or R table or recursive descendants were generated. The extra K_* to S7 check was a single named fixed identity used solely to verify the boundary warning.

## 6. Fixed inputs, execution and evidence

All eleven manuscript-appendix hashes match actual fixed-commit bytes. The complete records, exact `git show` arguments, returned source bytes and hashes are in [ACCEPTED_SOURCE_READS.json](ACCEPTED_SOURCE_READS.json) and the accepted input directory. The source contracts were read at their actual locations; working-tree headers were not treated as fixed inputs.

The new mathematical checker ran once, with actual exit 0 and empty stderr. The separate hash-first intake and fixed-source retrieval also exited 0. Every run retains source, exact command, stdout, stderr, exit status and hashes. No failed new review run occurred or was removed.

New checker source SHA-256:

`27f2cbb57d3ed16634aa5e5d23e36c55b8f59842a91ea4d8c70e956dea6e57ef`

Stdout SHA-256:

`3cf55fbab861b000f39063222eb4eaec3cd34d586628caeaad1f3c165bd0bd97`

Empty stderr SHA-256:

`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`

Detailed evidence: [EVIDENCE_I_TWO.json](EVIDENCE_I_TWO.json), SHA-256:

`7ccc7f234038aba2d65aa128eb50d9ead02bc05e9e896fef7c2ec3b43eabb9b9`

## 7. Severity and stopping point

**P0/P1:** no missing operation, hidden whole-domain collision, bad DFA profile, incorrect reply, conflated tuple, out-of-domain theorem use, unsupported removal of K_*, circular premise or invalid mex/conditional direction found.

**P2:** author execution-history and exploration claims are not independently certified. Actual author programs, outputs and manifest were excluded; their descriptions provide no verification credit. The accepted old mathematical sources remain fixed premises. Publication assembly, external finite-report reproducibility and later O=2 or navigation manuscripts are outside this verdict.

No SG evaluator, SG recursion, recursive game-tree expansion, parameter sampling/sweep, old mathematical program/test/certificate, CI request or repository modification was used. The frozen I manuscript needs no correction within its conditional scope. I=2 and its residual no-two obligations remain unproved.
