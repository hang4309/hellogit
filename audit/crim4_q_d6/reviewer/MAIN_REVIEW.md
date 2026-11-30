# Original D6 — sealed independent main mathematical review

## Verdict, severity and frozen scope

**APPROVE the mathematical statement `G(1^5,0,d,1,1)=1` for every odd d>=3**, together with the exact new support statements used to prove it. The previously sealed auxiliary approval is incorporated by hash, without rerunning its mathematics. No P0 or P1 defect was found. One nonblocking P2 provenance-label issue is recorded below for a separate explicit publication diff.

The reviewed main manuscript is `frozen/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md`, SHA-256 `3a7f326d3cedd8170b53ccaa446e6c7d57d04e6d6d439e574d577e3e9f2db3a4`. Its claimed hash was matched before reading. The auxiliary manuscript remains SHA-256 `45b163fbb4c7951a0822659eb09737f31e5b6044fcd5147b267747a67b3e21de`; its sealed independent review remains SHA-256 `926860962bc6db788e6c5138a42f1c7830adedd6a150e07873f6f38cd020e69c`.

All accepted sources were inspected at Git object `6eacee8f915d56d170e84354bb65e81f395f6e90`. The nine accepted-source hashes quoted by the main manuscript match that immutable object. This is a model-based mathematical review of a symbolic proof, not a Lean formalization.

## 1. Complete tables and exact parameter coverage

The reviewer's new program independently generated only the one-step operations of the nine explicitly named main parents. It then compared every manuscript row and operation grouping, solved every pair of distinct affine children for possible equality throughout odd d>=3, reconstructed every P/N identity, and checked every prescribed reply directly.

| Main family | Raw operations | Distinct children | P | N with actual SG-1 reply |
|---|---:|---:|---:|---:|
| B | 8 | 6 | 6 | 0 |
| Ev | 9 | 6 | 6 | 0 |
| Ej | 9 | 6 | 6 | 0 |
| Ep | 8 | 6 | 6 | 0 |
| Wv | 10 | 8 | 5 | 3 |
| Wj | 10 | 8 | 6 | 2 |
| Wp | 9 | 8 | 6 | 2 |
| A | 13 | 12 | 5 | 7 |
| H | 17 | 16 | 7 | 9 |
| Total | 93 | 76 | 53 | 23 |

The 330 pairwise affine comparisons produce no additional collision anywhere in the stated infinite domain. This includes d=3 as an exact domain boundary, not as a sampled test point. The sole H collision is M56=M67. A has the stated M45=M56 collision; all shorter tables' zero-related duplicate groups match exactly.

For all 76 rows, the checker constructs the fixed prefix u and tail v from the tuple and independently verifies every displayed q, seed exponent, seed state, EE fixed point, suffix and final state. There are 31 stated profiles. Since d=3+2k, the finite transition identities establish the classification for every k>=0. The smallest E exponent is genuinely 1. Rejecting states were never assigned exact positive values.

Every decrement is on a positive coordinate. Trimming affects only leading zeros after a leading decrement. Internal and terminal zeros are retained. Every adjacent merge and final deletion appears. No game-tree expansion or complete child-of-child list is constructed: each reply is applied individually as the one move prescribed by the proof.

## 2. The new even supports include c=2 without extending an old theorem

The new families are

- E^v_c=(2,0,1,0,c,0),
- E^j_c=(2,1,0,0,c,0),
- E^p_c=(3,1,0,c,0),

for even c>=2. The manuscript uses d=c+1, so its Ev/Ej/Ep tables with odd d>=3 cover exactly that entire even domain. Every child of each is P, and each parent has legal options. Their complete mex is therefore 1.

At c=2, a central decrement gives c-1=1, equivalently d-2=1. The relevant profile starts in state 5, reads one E to state 8, has delta(8,EE)=8, and ends with NN at accepting state 2. The first-E and final-N exceptions are explicitly present in the tables; no protected-ends claim silently discards them.

B_d=(2,0,1,d,0) is likewise an independently proved all-P table for odd d>=3. These four results supply Wv/Wj/Wp. The three W central-decrement replies reach the new E families at c=d-1>=2. Wv's additional reply uses B. Their other replies use exact old short values, with their original domains.

These new c>=2 statements do not alter the accepted general protected-even suffix theorem or the five-left even interface. The latter is used only at c=d+1>=4.

## 3. Exact accepted positive-value calls

The source shapes and domains were read directly, not inferred from an author's checker or from DFA rejection.

| Accepted contract | Exact use in the new proof | Domain check |
|---|---|---|
| Four II.4 (4.3), G(2,1,0,t)=1 | Wv drop and Wp drop replies | t=d>=3 odd |
| Four I.6 / II (0.1), G(1,1,0,0,t)=1 | Wj drop reply | t=d>=3, inside positive odd t |
| Three-left interface (1), odd branch | A D1 replies to (1,1,1,d,1) | d>=3, inside positive odd parameter |
| Five-left odd terminal zero §2 (3) | A D7 replies to (2,1,1,0,d,0) | d>=3 odd; final zero retained |
| Six-left even row §2 (2) | A M67 replies to (2,1,1,0,d+1) | c=d+1>=4 even, inside c>=0 |
| Four II exact row formula | A drop replies to (1^4,d) | d>=3, inside positive odd parameter |
| D8 support §5 family C | H D8 replies to (1^5,0,d,0,0) | d>=3 odd, including d=3 |
| Five-left even interface (1) | H M78 replies to (1^5,d+1,1) | c=d+1>=4 even, including c=4 |
| Sealed auxiliary T1--T4 | Four middle H replies | same odd d>=3 |
| Old Theorem 3 | H D5 replies to T5=(1^4,0,0,d,1,0) | exact OAE prefix; odd d>=3, n=1 |

For the last call, the prefix (1^4,0,0) has word ENENENENNN, row lengths (4,4,4,3,2,1), and column heights (6,5,4,3). All odd-indexed row lengths and column heights are even. Thus it is OAE. The suffix is exactly Y_d(1)=(d,1,0). This is the accepted specific suffix theorem; no unrestricted positive-value preservation is invoked.

## 4. A and the nine actual H replies

A_d=(1^4,0,d,1) is proved by its complete 12-child table: five P rows and seven rows with literal SG-1 replies. The W families occur only after their own proofs. All other positive replies are the exact accepted calls listed above. No A or H value is used upstream.

The final H table's seven P children are exactly D3, D7, D9, M23, M45, M56=M67, M89. The other nine rows have these independently checked one-move replies; indices are local to each displayed H child.

| H child | Reply | Target of accepted/proved SG 1 |
|---|---|---|
| D1 | drop | A_d=(1^4,0,d,1) |
| D2 | D9 | T1_d=(1,0,1,1,1,0,d,1,0) |
| D4 | D9 | T2_d=(1,1,1,0,1,0,d,1,0) |
| D5 | D9 | T5_d=(1^4,0,0,d,1,0), exact Old lift |
| D8 | D9 | accepted D8 C_d=(1^5,0,d,0,0) |
| M12 | D8 | T3_d=(2,1,1,1,0,d,1,0) |
| M34 | D8 | T4_d=(1,1,2,1,0,d,1,0) |
| M78 | M56 | FiveEven at c=d+1, namely (1^5,d+1,1) |
| drop | D1 and leading-zero trim | A_d=(1^4,0,d,1) |

In particular, the old zero in M78 disappears through the actual adjacent merge M56, not normalization. The two endpoint replies use the new A theorem. No assertion about the exact value of a shared child substitutes for a reply.

Each N child has an option of value one and therefore cannot have value one. The P children supply value zero. Exhaustiveness of the table then gives mex 1. The P/N automaton is used only for zero classification, never to supply a positive nimber.

## 5. Dependency order, endpoint and original-parent scope

The new main dependency order is accepted sources -> B/Ev/Ej/Ep -> Wv/Wj/Wp -> A -> H. The separately sealed auxiliary chain and the direct Old lift for T5 feed only into H. The proof has no new induction in d, no cycle through an unresolved original-parent row, and no use of the refuted I_d=1.

At d=3, every positive-value call is still in its exact domain. New even supports use c=2; the two old even row/interface calls use d+1=4; all old odd calls and auxiliary calls use d=3. H's central-decrement child has d-1=2 and is P by the independently checked profile; it needs no positive-value theorem.

One direct operation confirms that H is original D6 of X_d(6,2). Thus original D6 is excluded from value two for every odd d>=3. At odd d>=5 the inherited eleven closed original-parent exclusions become twelve, leaving exactly D3,D4,D5,M23,M34,M45. At d=3 the inherited ten become eleven, with D7 additionally open. These are bookkeeping consequences of this one closure, not proofs of the parent SG=2, general Q exclusion, exact Q=3, or the staircase conclusion.

The tuple (1^4,0,0,d,1,1) is a literal common child: original D5 reaches it by local D6, and original D6 reaches it by local D5. Its last decrement reaches T5, so its SG differs from 1. No exact positive value for that tuple is needed or certified.

## 6. P2 provenance-label issue, nonblocking

The frozen main introduction and §6 call that explicitly defined common child the 'old shared D5/D6 candidate'. The inherited scope established only a literal common-child identity; neither a historical source nor a precise user-intended candidate was identified. Consequently, the historical attribution is stronger than the recorded evidence. This does not affect any tuple, move, domain, dependency or mex inference.

Severity: **P2**, nonblocking documentation/provenance precision. The coordinator has agreed to preserve frozen bytes and clarify the introduction and §6 by an explicit publication-only diff, labeling the tuple as the literal common child and recording the two direct moves without identifying a historical/user-intended candidate. That publication diff has not yet been inspected by this reviewer. No mathematical redraft or rerun is required.

No additional formatting defect was identified in this mathematical review. Publication rendering and relative-link checks belong to the later publication-only phase.

## 7. Actual independent execution and separation

The reviewer independently wrote and executed `review_main.py`, using the unchanged reviewer-written symbolic core previously sealed with the auxiliary check. The main program imports the earlier auxiliary verdict and observations by their exact hashes and does not execute the auxiliary checker again. It only AST-reads DFA constants from the fixed Git object; it never imports or executes an older mathematical program.

The first main-checker execution exited 0, with empty stderr. Complete original source bytes, stdout, stderr, observations and execution metadata are retained in `runs/main_v1/`. There is no failed main-checker version. The earlier auxiliary checker also passed on its first execution. The unrelated preparation path-discovery assertion described in AUXILIARY_REVIEW.md remains disclosed; it did not execute mathematical checking or old code.

No separate author checker, author output file, provenance directory, or fresh-verifier report was read before sealing this judgment. The auxiliary manuscript's embedded author-run assertion was encountered and disclosed during its earlier review; it was not used as evidence. For the main manuscript, mathematical text and the accepted-source hash rows were read; Appendix B's author-run material was not used. This report does not claim that all manuscript author assertions were unseen.

No SG evaluator/recursion, game-tree expansion, parameter sampling/sweep, old test/certificate, or CI was run. Counts record the checked certificate's size; the infinite conclusion follows from exact symbolic moves, domain-valid positive inputs, finite transition identities and complete mex logic.

## 8. Main execution binding

- `review_main.py`: `e427e721363a0c50f25e3596947d7550506afc2e30c81480229f553cd3fb0032`.
- `review_symbolic_core.py`: `674ce63d0c364732392704318c3d3eb9fb3377a24d059f2db6287c24696811d0`.
- Raw stdout SHA-256: `dc8aeaba1395d3397dcb20278c7f46ab7b5438e331e79c5ab17df71b4bda5214`.
- Raw stderr SHA-256: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.
- Observation JSON SHA-256: `5d6e65443052e0a353438b03944b3b62f3fe444a35feaa496dc12025ac41c090`.
- Execution metadata SHA-256: `079e4fef5bf98d8d2b4a7f764405b210091197d6936eccbbeb4571fb691bfec2`.

The independent mathematical judgment is now sealed. Later publication verification must compare bytes, permitted diffs, links and scope only; it must not repeat the mathematical runs.
