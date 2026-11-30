# Independent Verifier verdict: the R one-witness reduction

## Verdict

**ACCEPT within the stated domains and conditional scope. P0: none. P1: none. P2: the explicit endpoint and unresolved-witness limitations remain.**

The frozen target is `CRIM4_Q_D4_R_ONE_WITNESS_REDUCTION.md`, SHA-256

`31fc70bcdf3715d59ae6064bca540094f108018d278af239318b38541548ef48`.

Its two new no-one assertions are correct:

\[
G(E^R_d)\ne1\quad(d\ge3\text{ odd}),\qquad
G(C^R_d)\ne1\quad(d\ge5\text{ odd}).
\]

The accepted complete R table then gives exactly

\[
G(R_d)\ne1\iff G(M^R_d)=1\ \text{or}\ G(T^R_d)=1
\quad(d\ge5\text{ odd}),
\]

and at the least parameter

\[
G(R_3)\ne1\iff G(C^R_3)=1\ \text{or}\ G(M^R_3)=1\ \text{or}\ G(T^R_3)=1.
\]

The four old no-two conditions remain necessary in the separate equivalence for R=2. The manuscript preserves all four. Its Section 5 substitutes the separately accepted O theorem only after that theorem's independent acceptance; this conditional integration is correct and acyclic.

These are exact reductions. No remaining one-witness is proved to exist; no exact value of R, H, S_end, M^R, T^R, or the exceptional C^R_3 is obtained.

## Ordered isolation and evidence policy

The O review was completed and sealed before this Verifier opened the R target. `stage_r_inputs.py` first checked the existing O seal, report, evidence inventory, and every file in that inventory, then read the R bytes for hashing, checked the required hash, and only then displayed the target. The R task uses its own `r_logic/` directory and run records. The O sealed files remain unchanged.

The prior O report hash is

`b4549165d1ec30add3a40a86d7530fe82596f24ac22a3b2fce9f6784f906449a`;

the O evidence-inventory hash is

`7e0b8b641577aa176361ce426311fefc3c19de641d68bb0d4317b989bfe6abde`;

the O seal hash is

`d7857c4f4f70b551b316e7d63e941f268a39d37163daf44fffcbb615a8dd1389`.

I did not read the R author's programs, exploratory tables, execution outputs, or a new Reviewer verdict. The old accepted R table and source theorems were read as input mathematics. I did not regenerate the R table or rerun its DFA classification. The only new mathematical execution checks two explicitly named affine edges, source-domain substitutions, and direct logical substitution in accepted formulas. No SG evaluation, recursion, game-tree expansion, parameter sweep, old mathematics program/test/certificate, or CI was used.

## Actual accepted source contracts

Every source below was retrieved with `git show` at accepted commit `629f24039300527772a9952a8ee9517f85623701`. The observed repository HEAD matched that commit when inputs were staged.

| Source | SHA-256 | Actual domain and use |
|---|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` | Positive decrement with leading-only trimming, adjacent merge, final deletion. |
| `CRIM4_Q_ORIGINAL_D4_REDUCTION.md` | `e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2` | Sections 2–3: 14 distinct R successors, eight zero rows, six named nonzero rows, old A/T no-two exclusions, and exact R=2 reduction for odd d>=3. Section 9 supplies the old H equivalence. |
| `CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md` | `89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58` | Equation (1): `G(1^5,c,1)=1`, even c>=4. Section 4.2 and equation (4): `G(1,1,1,0,1,c,0)=1`, under the same global even c>=4 domain. |
| `CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md` | `6c67668167c390e86075a00db03baf96cb8e2870e65e71e51b4d558eaa7f70b3` | Equation (2): `G(I_d)!=1` for odd d>=3, using its exact terminal-zero reply. |
| `CRIM4_Q_D4_U2_OBSTRUCTION.md` | `20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975` | Equation (1): `G(A_d)>=3` for odd d>=3, including d=3. |

The actual FiveEven text explicitly applies the parameter convention c>=4 to every statement in Sections 2–5. Its B support is therefore available at c=4; the main interface is unavailable from that theorem at c=2. There is no parity-only extension here.

The existing original-parent accounting was checked against `CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md`, SHA-256 `7ac305ab6e66b861e57751deb6058c0df5ac33e05a6d9e069082fbe5bc098e0e`: five open exclusions for odd d>=5 and six at d=3 with D7 additionally open. This R note establishes no missing witness, so it does not close an additional parent exclusion.

The Cgap source was also retained as a previously read alternative A>=3 source, but the R derivation below uses the directly stated U2 lower-bound contract. None of these accepted source proofs depends on the two new R assertions.

## Two independent edge and domain checks

### E row

The tuple has seven coordinates, and its seventh coordinate is exactly one:

\[
E^R_d=(1,1,1,0,1,d+1,1)
\xrightarrow{D7}
(1,1,1,0,1,d+1,0).
\]

The target is the accepted FiveEven B family with c=d+1. Writing d=3+2k, k>=0, gives c=4+2k. Thus the full odd d>=3 domain, including d=3, lies inside the exact source domain. The final zero is retained. A legal SG-1 option excludes one from E^R. It does not exclude two.

### C row

The third and fourth coordinates are 1 and 0:

\[
C^R_d=(1,1,1,0,1,1,d-1,1)
\xrightarrow{M34}
(1,1,1,1,1,d-1,1).
\]

The target is the accepted FiveEven interface with c=d-1. Writing d=5+2k gives c=4+2k, so the theorem applies throughout odd d>=5. At d=3 the same edge is legal but reaches c=2, outside the cited theorem. The manuscript correctly preserves C^R_3 as an unresolved one-witness and does not assign its target a positive value.

Both checks are literal affine tuple identities. No computed game values or sampled parameter values are used.

## Logical reduction independently checked

The accepted R table already supplies zero, for example its D2 option `(1,0,1,0,1,1,d,1)`. Therefore the mex definition gives:

- R=1 exactly when none of its options has value one;
- R!=1 exactly when at least one option has value one;
- R=2 exactly when an option has value one and no option has value two.

The zero premise is essential. It is present explicitly in both the source and the new manuscript.

The six nonzero rows are A, C^R, M^R, I, E^R, and T^R. Accepted A>=3 removes A as a one-witness. Accepted I!=1 removes I. The new E result removes E^R for every odd d>=3. The new C result removes C^R only for odd d>=5. Hence the remaining sets are exactly `{M^R,T^R}` for odd d>=5 and `{C^R_3,M^R_3,T^R_3}` at d=3.

For R=2, the old accepted A!=2 and T^R!=2 exclusions are retained. The independent no-two conjunction is still

\[
\mathcal N_d=(C^R_d\ne2)\land(M^R_d\ne2)\land(I_d\ne2)\land(E^R_d\ne2),
\]

where each displayed inequality refers to its Grundy value. All four atoms remain in the manuscript's definition and equations (4a)–(4b). The new no-one facts do not discharge any of them. In particular, I!=1 does not imply I!=2, and T^R's accepted value-two reply leaves T^R eligible as a value-one witness.

The new verifier script extracted the old witness list from the accepted formula, performed only these named set substitutions, and compared the resulting witness atoms and parameter domains with the manuscript's equations (2), (3), (4a), (4b), (5a), and (5b). They match exactly.

## Section 5 and absence of a circular assumption

The O target bound in Section 5 is the already independently sealed object with SHA-256 `50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206`. Its proof and this Verifier's acceptance were completed before the R target was opened. It does not depend on this R note.

Combining O!=1 with the accepted H equivalence gives `H=1 iff S_end!=1 and R!=1`. Substitution of the new R!=1 equivalences then produces exactly equations (5a) and (5b), with the extra C^R_3 alternative at the endpoint.

This is a criterion for H=1. It is not an equivalence for H!=2 and it establishes neither of its conjuncts. The independent sufficient route using H's drop to an SG-2 R remains subject to every condition in (4). There is no expansion into S_end's mathematics in this R verification.

## Severity and retained records

- **P0: none.** Both literal moves, their exact parameter domains, the R no-one equivalences, the retained no-two conjunction, and the O-dependent H substitution are valid under the accepted inputs.
- **P1: none.** No required repair to the frozen mathematical text was found.
- **P2: explicit limitations.** The c=2 endpoint is not covered by FiveEven; C^R_3 remains a candidate. Neither M^R nor T^R is proved to be one. No exact R/H value or original-D4 closure follows. Author execution-history claims were not independently audited because the author's programs and outputs were intentionally excluded.

Runs 001–004 record input binding, accepted-source reads, and the new two-edge/logical check with exact commands, executed source snapshots, stdout, stderr, real exit statuses, and file hashes. Every run exited 0; no failure was overwritten or relabeled. The mathematical evidence file `r_edges_and_logic_evidence.json` has SHA-256

`21630a6b5fb7055aa34143b864a50d0d799007403956fed84ea537237a4000f7`.

`R_SEAL.json` binds this report and `R_EVIDENCE_SHA256SUMS.txt`. The administrative sealing run is separately recorded and excluded from the manifest it writes to avoid self-reference. The sealing program also rechecks the complete prior O inventory to confirm that its seal remains intact.
