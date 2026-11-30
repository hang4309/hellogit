# Independent Verifier verdict: O value-two residuals, revision 1

## Verdict and scope

**ACCEPT equations (1)–(9), their stated domains, and their conditional consequences. P0: none. P1: none. P2: the nine noncentral conditions remain unresolved, and no O_d=2 result for d>=3 or original-D4 closure follows.**

The only O2 draft read was revision 1:

`CRIM4_Q_D4_O_TWO_REDUCTION.md`

SHA-256 `7d143218eb5c3f2fd56990aa2af5cfcb38b758885d70f39b3345204433831ebe`.

The mathematical conclusions accepted are:

- `G(O_d)>=2` for every odd d>=3.
- The exact pointwise criterion: `O_d=2` if and only if the central C_d and the nine specified noncentral children all avoid two.
- The actual fixed value `G(O_1)=2`, and hence `G(C_3)!=2`.
- For d>=5, only the conditional implication `O_(d-2)=2 -> C_d!=2`.
- The global equivalence between `O_d=2 for all odd d>=3` and the nine noncentral inequalities holding over that entire domain.
- `G(K_1)!=2`, with neither an exact K1 value nor a value-two theorem for K_d at odd d>=3.
- The named K candidate edges and H->O edge, with their consequences kept conditional on unproved value-two targets.

These statements preserve the distinction between a pointwise criterion and a universal induction. The nine inequalities at one fixed d>=5 alone do not prove O_d=2.

## Role separation and permitted evidence

The I review was sealed before this revision was opened. The target hash and the accepted O-terminal input hash were checked before their text was displayed. The older O2 draft, author programs, author outputs/manifests, coauthor diagnostic, and new Reviewer verdict were not read. The B/W/K exploratory inventories were neither reconstructed nor graded.

The only newly enumerated game position family is O. The other mathematical checks are exact affine equalities, literal DFA identities, four core single edges, two fixed conjugations, the fixed K1 conjugate's single move, and two conditional K edges. The mathematical source contains no SG evaluator, SG recursion, recursive game tree, parameter sweep, old mathematics script/test/certificate execution, or CI call.

All new files lie under `/workspace/scratch/e844b1884790/q30_o_two_fresh_verify`. The O/R/S/I sealed files and inventories remain unchanged. Their seals are administrative continuity checks, not additional mathematical premises beyond the explicitly accepted O-terminal theorem.

## Accepted contracts and exact domains

Five old source files were retrieved by `git show` at commit `629f24039300527772a9952a8ee9517f85623701`. The separate O-terminal manuscript was read from the already sealed copy. All six mathematical input hashes match the draft's bindings:

| Input | SHA-256 | Actual use |
|---|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` | Positive decrement with leading-only trimming, adjacent merge, final deletion; retained internal/final zeros. |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` | Literal data only; initial state 0, E/N columns, accepting states `{0,1,2,4,10,14,16}` under the accepted P/N contract. |
| `CRIM4_Q_FOUR_LEFT_BASE_D3.md` | `d022cb39249eaa4eabd3fe6b9f61cad00b40f9397a0bc2be5121738e9cfcfefd` | Equation (1) explicitly proves `X_3(4,2)=2` and `X_d(4,2)=2` for all odd d>=3. Used at the unchanged d and at the true fixed endpoint t=3. |
| `CRIM4_Q_ORIGINAL_D4_REDUCTION.md` | `e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2` | Identifies H as original D4 and its D5 option as the exact O tuple. No H value imported. |
| `CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md` | `8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1` | Section 2.4: `G(1,1,c,2)=2` for odd c>=3; used only at c=3 in the K1 obstruction. |
| Accepted `CRIM4_Q_D4_O_TERMINAL_REPLY.md` | `50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206` | `T_d=(1,1,1,0,0,1,d,1,0)=1` for every odd d>=3. This theorem had already been independently verified and sealed. |

The Four-left endpoint note was read directly. It supplies a separate analytic d=3 argument and combines it with the older d>=5 theorem. The O2 manuscript therefore does not silently extend the narrower older theorem. Likewise, the S2 endpoint used in Section 8 is explicitly within that theorem's c>=3 domain.

## Independent O inventory and whole-domain classification

The program independently generates seven positive-coordinate decrements, eight adjacent merges, and final deletion: 16 raw operations. The only literal duplicate group is M34=M45=M56, leaving 14 distinct children. Every generated operation and tuple agrees with the manuscript.

All 91 unordered pairs of displayed rows were checked with exact affine coordinate equations and intersection with odd integers d>=3. None is equal on that domain. In particular, the potential M67/M78 equality has root d=0, outside the domain; the other reported variable alignments are inconsistent. No extra d=3 collision occurs.

For each of the 14 generated children, the verifier constructs the canonical word `u E^(d+b) v` and checks the prefix state, seed exponent `3+b`, seed state, exact `EE` fixed point, and suffix state. Every field agrees with the draft. The old DFA program is not run: only its literal AST data are extracted.

The two zero rows are D1, final state 14, and drop, final state 2. The other 12 rows end in rejecting states 5 or 12; these labels are never converted into positive nimbers. The positive T value comes from the accepted terminal theorem.

## Core replies and lower bound

The following four single edges were independently checked:

| Source | Move | Exact target | Meaning |
|---|---|---|---|
| `O_d=(1,1,1,0,0,1,d,1,1)` | D9 | `T_d=(1,1,1,0,0,1,d,1,0)` | Accepted SG-1 option for all odd d>=3. |
| `J^O_d=(1,1,1,0,1,d,1,1)` | M34 | `(1,1,1,1,d,1,1)=X_d(4,2)` | Accepted SG-2 option; proves J^O!=2, including d=3. |
| `C_d=(1,1,1,0,0,1,d-1,1,1)` | D7 | `O_(d-2)` | Legal throughout odd d>=3; value-two premise is conditional except when the target is the proved O1. |
| `H_d=(1,1,1,0,1,1,d,1,1)` | D5 | `O_d` | A future O_d=2 result would exclude two from H_d. |

The two-step path O->J^O->X is correctly used only to exclude two from the O child J^O. It is not treated as a direct O option of value two.

D1 or drop supplies zero and D9 supplies one, so the complete O option set contains zero and one independently of the ten no-two conditions. This proves the unconditional lower bound O>=2.

## Actual O1 base and induction

The verifier checked the fixed conjugation in two independent representations: reverse-and-exchange of the canonical boundary word, and direct transposition of the fixed partition's row/column lengths.

\[
O_1=(1,1,1,0,0,1,1,1,1)
\cong(1,1,1,1,3,1,1)=X_3(4,2).
\]

The original word is `ENENENNNENENENEN`; its reverse-and-exchange is `ENENENENEEENENEN`. The original top-to-bottom rows are `(7,6,5,4,3,3,3,2,1)` and the column heights are `(9,8,7,4,3,2,1)`, producing exactly the displayed conjugate increments. The accepted endpoint theorem gives this conjugate value two. Hence the actual O1 is two without any extrapolation or SG lookup.

The literal central edge has seventh coordinate d-1>=2 and reaches O_(d-2). At d=3 it reaches the proved O1, so C3!=2 is unconditional. At d>=5 its value-two target is still an induction premise, not an established conclusion of this note.

After the two zero rows, T=1, and J^O!=2 are removed, the complete O table leaves C plus the nine rows U2/U3/U6/U8/V12/V23/V67/V78/V89. This is the exact ten-condition pointwise criterion. At d=3 the proved C3 exclusion leaves nine unresolved conditions.

For the global reverse implication, assume all nine noncentral inequalities at every odd d>=3. Write d=2n+1 and induct from n=0, the actual O1=2 base. At each n>=1, the central edge invokes only the value at n-1. This excludes C_d from two, and the assumed nine inequalities close the remaining rows. Since zero and one are present, the complete mex is two. The forward implication follows because every named noncentral row is an actual option.

This proves an equivalence between two universal statements. It establishes neither statement by itself. It also cannot be weakened to nine assumptions at a single larger parameter without the missing predecessor premise. No recursive game evaluation was used to verify this logical induction.

## Section 8: the separate K1 obstruction

The fixed K1 conjugation was also checked by word reversal and direct row/column transposition:

\[
K_1=(1,1,1,0,0,1,1)
\cong(1,1,3,1,1)
\xrightarrow{M45}(1,1,3,2).
\]

The original word is `ENENENNNENEN`, and its conjugate word is `ENENEEENENEN`. The final target is exactly the S2 theorem's covered c=3 position, of value two. Therefore the conjugate cannot have value two, and conjugation gives K1!=2. No other value of K1 is inferred.

The two candidate edges are correct:

- V89(d) drops its final 2 to K_d.
- V78(d), a length-eight child, merges its seventh and eighth coordinates to K_(d+2).

Both would exclude two from their source rows if the relevant K target were independently proved to be two. Neither premise is available here. K1!=2 invalidates using K1 as the suggested value-two induction base, but it does not refute a separately based theorem at odd d>=3 and does not settle the central K3 child.

No B/W/K complete table or coauthor diagnostic is needed for these conclusions. Their exploratory counts, execution descriptions, and historical draft labels remain outside this verdict's evidence scope.

## Severity and retained evidence

- **P0: none.** No omitted operation, incorrect zero handling, extra collision, erroneous DFA identity, false conjugation, out-of-domain positive call, illegal edge, quantifier substitution, or circular induction assumption was found.
- **P1: none.** Revision 1 requires no correction for the accepted mathematical scope.
- **P2: explicit unresolved scope.** The nine noncentral conditions are unproved. The central condition is unconditionally settled only at d=3. No O_d=2 equality for d>=3, K-family equality, H exclusion, or original-parent closure is established. External finite reports and author execution-history claims are not independent mathematical evidence here.

Runs 001–004 retain exact commands, executed source snapshots, stdout, stderr, actual exits, and hashes. All exited 0. No failed run was hidden or relabeled. `o2_independent_evidence.json` has SHA-256

`53ce1f4943b0884f0560acba70d7773d390bc0b695d41bdbfe47263e7f1ade17`.

`O2_SEAL.json` binds this report and the evidence inventory. The administrative sealing execution is independently recorded and excluded from its own inventory to avoid checksum self-reference. The full earlier O/R/S/I inventories are rechecked before this seal is written.
