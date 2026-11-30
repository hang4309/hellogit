# Independent Verifier verdict: the bounded odd-I no-two reduction

## Verdict and exact accepted claims

**ACCEPT. P0: none. P1: none. P2: the three residual no-two conditions, plus the separate d=3 condition, remain explicitly unresolved.**

The verified target is `CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md`, SHA-256

`0073c2bfdf848d87b86acd8457d68aea7e986896b5a0dafd3dff3a3546402fd9`.

For `I_d=(1,1,1,1,1,d,1)`, the manuscript correctly proves the unconditional lower bound

\[
G(I_d)\ge2\qquad(d\ge3\text{ odd}).
\]

Its exact conditional reductions are also correct:

\[
G(I_d)=2\iff G(U_d)\ne2\land G(V_d)\ne2\land G(W_d)\ne2
\quad(d\ge5\text{ odd}),
\]

and

\[
G(I_3)=2\iff G(U_3)\ne2\land G(V_3)\ne2\land G(W_3)\ne2\land G(K_*)\ne2.
\]

Here `U_d=(1,0,1,1,1,d,1)`, `V_d=(2,1,1,1,d,1)`, `W_d=(1,1,2,1,d,1)`, and `K_*=(1,1,1,1,1,2,1)`.

The manuscript proves no residual inequality. It therefore does not establish I=2 or an unconditional exclusion of two for its L or R positions. The conditional consequences from a future I=2 theorem are valid.

## Independence and object binding

The target hash was checked before the text was displayed. This Verifier read only the frozen mathematical manuscript and relevant mathematical source blobs at accepted commit `629f24039300527772a9952a8ee9517f85623701`. No author program, author execution output, author manifest, alternative draft, or new Reviewer verdict was read. The reported external finite computations were not premises.

All verifier files are confined to `/workspace/scratch/e844b1884790/q30_iodd_two_fresh_verify`. O/R/S reports and seals were not modified. Their seal hashes were checked when this task began and their inventories are checked again when this report is sealed. They are administrative continuity records, not mathematical dependencies of the I proof.

Because the root agent was editing navigation, the working branch was not treated as the source authority. Every dependency was obtained by `git show` at the full fixed commit hash. This avoids incorporating any later navigation or manuscript changes.

The sole new complete option enumeration is I's table. Additional operations are precisely the four cited value-two replies, three L/R-to-I edges, and the fixed boundary identity K_* D6 -> S7. The last identity provides no SG value. There is no SG evaluator, recursive game-tree expansion, parameter sweep, old mathematics script/test/certificate execution, or CI run.

## Fixed contracts and actual theorem domains

All source-byte bindings in the manuscript were matched. The retained `input_provenance.json` gives every copied source and its full hash. The relevant contracts actually read are:

| Contract | Actual accepted statement and domain | New call |
|---|---|---|
| Game | `CRIM4_COMPOSITION_GAME.md`, Sections 1–2: positive decrement with leading-only zero trimming, adjacent merge, and final deletion | All operations retain internal and final zeros. |
| DFA | Literal transition tuple and accepting set from `crim4_family_automaton_check.py`; accepted initial state 0 and E/N columns | Only P/non-P classification through exact whole-domain identities. |
| Odd terminal zero | `CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md`, (1): `(1^5,d,0)=1`, odd d>=3 | I D7, including d=3. |
| Short A bound | `CRIM4_Q_D4_U2_OBSTRUCTION.md`, (1): `(1,1,0,1,1,d,1)>=3`, odd d>=3 | I D3; a lower bound excludes two. |
| SecondZero | `CRIM4_Q_SECOND_ZERO_LAST_REPLY.md`, (1), Section 4: `(1,1,0,1,d,1)=2`, odd d>=3 | Reply from I D4 at unchanged d. |
| D6 short interface | `CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md`, Section 5, (5): `(1,1,1,1,0,d,1)=1`, odd d>=3 | I D5, including d=3. |
| Even five-left | `CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md`, (1): `(1^5,c,1)=1`, even c>=4 | I D6 at c=d-1, only for odd d>=5. |
| M34 short interface | `CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md`, (1), Section 6: `(1,2,1,1,d,1)=1`, odd d>=3 | I M23, including d=3. |
| LastLeftMerge | `CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md`, (1): `(1,1,2,d,1)=2`, odd d>=3 | Reply from I M45 at unchanged d. |
| FourEvenRow | `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md`, Part II Statement: `(1^4,c)=2` for positive even c | Replies from I M56 and M67 at c=d+1>=4. |
| Boundary warning | `CRIM4_Q_SIX_LEFT_EVEN_BASE.md`, (1) and following explanation: `(2,1,1,1,1,1)=1`, hence S7!=1, with no exact S7 claim | Confirms that no K_* value follows from an exact S7 theorem in this standalone source. |

Two distinctions are material. First, LastLeftMerge's own short value-two theorem includes d=3; the separate later theorem for X_d(4,2) has the narrower odd d>=5 domain and is not used. Second, the two interface values imported from the D6 and M34 notes are their exact short tuples. Their actual source proofs precede their longer-parent conclusions and do not assume the new I=2 statement.

### Source SHA-256 bindings

| File | SHA-256 |
|---|---|
| `CRIM4_COMPOSITION_GAME.md` | `4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67` |
| `crim4_family_automaton_check.py` | `74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66` |
| `CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md` | `6c67668167c390e86075a00db03baf96cb8e2870e65e71e51b4d558eaa7f70b3` |
| `CRIM4_Q_D4_U2_OBSTRUCTION.md` | `20bdb1929bc5549322daddb0b50dd635f9146ad43932dc1d16a172a887979975` |
| `CRIM4_Q_SECOND_ZERO_LAST_REPLY.md` | `ddf2afbdeaa7e46d7b9857f3cd4090049257addda81679b63dd938c957a3b2bd` |
| `CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md` | `1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973` |
| `CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md` | `89f0e441bba2935dd9918ee396d9f893554895f968af07050fcbb0e32f3acc58` |
| `CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md` | `8f7bb04eebcf51448a11649c41a383479cd86728712e491ef99f0a8726316e28` |
| `CRIM4_Q_LAST_LEFT_MERGE_AND_BASE.md` | `4d5c87a883f4c8adb4708cb36489ce093af4ed2e83cbce2b89857a63be6db3d1` |
| `CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md` | `2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e` |
| `CRIM4_Q_SIX_LEFT_EVEN_BASE.md` | `ca28a7450f505eb3c8a013ab9dde8aee1384f908b1cfe5c778a541712fed6a26` |

## Independent table, collision, and DFA reconstruction

All seven coordinates of I are positive throughout odd d>=3. The independently generated operations are D1 through D7, M12 through M67, and drop: exactly 14 operations. Their generated compositions agree with the manuscript's 14 rows.

All 91 unordered pairs of rows were checked by exact simultaneous affine coordinate equations. Equal lengths are required first; rational solutions to the coordinate equalities are then intersected with odd integers d>=3. Every intersection is empty. Thus there are 14 different children on the full unbounded domain, including the least parameter.

The old DFA was read using `ast.parse` and `ast.literal_eval` on its literal data. It was not imported or executed. For each generated child, the canonical word was independently factored as `u E^(d+b) v`, and the verifier computed the prefix state, the least-domain seed state after `E^(3+b)`, the exact identity `delta(r,EE)=r`, and the suffix state. All 14 complete profiles match the manuscript. They establish the classification for every d=3+2m without a parameter sweep.

Only D1 and drop are P, ending in states 2 and 14 respectively. All other rows end in states 5 or 12. Those rejecting states are never interpreted as exact positive nimbers.

## Four literal no-two replies

| I row | Generated child | Single reply | Exact old value-two target |
|---|---|---|---|
| D4 | `(1,1,1,0,1,d,1)` | D1 and leading trim | `(1,1,0,1,d,1)` |
| M45 | `(1,1,1,2,d,1)` | D1 and leading trim | `(1,1,2,d,1)` |
| M56 | `(1,1,1,1,d+1,1)` | drop | `(1,1,1,1,d+1)` |
| M67 | `(1,1,1,1,1,d+1)` | D1 and leading trim | `(1,1,1,1,d+1)` |

Every index is local to its displayed child. All four edges are exact and legal. A value-two option excludes two from the source child; it does not assign another exact value. The two FourEvenRow calls use even c=d+1>=4. The other two retain the original odd d>=3.

## Mex logic and endpoint

I's D1 row has value zero. Its D7 row is the accepted odd terminal-zero position of value one. Thus I's actual option set contains zero and one for every odd d>=3, independently of all no-two conditions. This proves I>=2.

For odd d>=5, the known exclusions from two consist of the two zero rows, D3's accepted lower bound, D5/D6/D7/M23's exact value one, and the four checked reply exclusions. The only unhandled rows are precisely D2=U, M12=V, and M34=W. Therefore the complete mex is two exactly when all three avoid two.

At d=3 the D6 child is the actual fixed tuple K_* with sixth coordinate 2. The old even five-left theorem requires c>=4, so it is not applicable. The same proof then retains K_* as a fourth condition. All other positive theorem calls include their required endpoint.

The fixed K_* is distinct from I1=S7: K_* has a coordinate 2 whereas S7 has only ones. Its sixth decrement does reach S7, but the accepted standalone source only supplies S7!=1. This does not determine whether K_* is two. The manuscript's warning is correct and no finite S7 computation is imported.

Because zero and one are already present, negating each no-two conjunction correctly gives the corresponding statement that some retained residual has value two. In that conditional case the option set includes zero, one, and two, so I>=3. The proof assigns no value to U, V, W, or K_*.

## Conditional L/R consequence

The verifier independently checked exactly

\[
(1,1,1,2,1,d,1)\xrightarrow{D4}I_d,
\]

and

\[
(1,1,1,0,1,1,d,1)\xrightarrow{M34}I_d,
\qquad
(1,1,1,0,1,1,d,1)\xrightarrow{M45}I_d.
\]

The two R moves remove the isolated zero through its two adjacent merges. If I=2 is subsequently established at a parameter, these edges imply L!=2 and R!=2 at that parameter. They imply no converse and no exact L/R value. The complete tuples also distinguish this L from the shorter LastLeftMerge theorem's L and the longer original-M34 L; the proof does not conflate those names.

## Severity, scope, and records

- **P0: none.** The complete table, full-domain collision and DFA checks, source contracts, four no-two replies, 0/1 lower bound, endpoint treatment, and conditional incoming-edge consequences are valid.
- **P1: none.** No mathematical repair is required for the frozen text's scope.
- **P2: explicit limitations.** U/V/W remain unresolved, and K_* remains additionally unresolved at d=3. There is no unconditional I=2 theorem, no unconditional L/R!=2 result from this note, and no original-parent closure. The accepted DFA and old positive theorems remain input contracts; external finite reports and author execution histories were not independently certified here.

Runs 001–004 retain exact commands, executed source snapshots, stdout, stderr, actual exits, and SHA-256 records. All four runs exited 0; no failed run was hidden or relabeled. Detailed independent evidence is in `i_independent_evidence.json`, SHA-256

`28ab90a83cfeda79855eeeafd1d529bf125a6bcbcb5631c2bb0f1d2258a1111e`.

`I_SEAL.json` binds this report and `I_EVIDENCE_SHA256SUMS.txt`. Its administrative sealing execution is separately recorded and excluded from the inventory it creates to avoid a self-referential checksum.
