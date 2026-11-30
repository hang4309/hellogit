# Independent fresh-context verification of the Q v=4 closure

## Verdict and role boundary

**Approve the new mathematical proof chain on its stated domains, relative to the accepted fixed inputs at Git HEAD `064d7b7d2f1e389a07e329b8e4357ba1e5895bed`.** The three final publication files are bound to the independently verified drafts by the exact hashes below. Their changes do not alter the mathematics.

I acted only as the independent Verifier. I did not author the three proofs, read their authors' check scripts, read sibling Reviewer output, modify the repository, or perform any external-service publication or messaging action. I read the adversarial-spec-verification skill once and preserved the role separation. All work here is in a distinct scratch directory.

Severity findings:

- **P0: none.** No claimed new theorem, complete child list, reply legality, or parameter domain was contradicted.
- **P1: none.** No omitted case, circular dependency, missing positive-value witness, or domain bypass was found.
- **P2: no outstanding issue.** The H/K draft's source-reference parameter letter `t=0` differs from the fixed theorem's `q=0`; the explicitly displayed family was already unambiguous. The final note corrects that editorial notation. No mathematical claim changed.

The approved conclusions are `G(3,0,c,3)=2` for even `c>=2`, `G(3,0,d,2,1)=2` for odd `d>=3`, the short R-prefixed E and J theorems on even `c>=4` and odd `d>=5`, `G(R meld(d,1^4))=2` for odd `d>=5`, `G(A meld(c,2,1))=2` for even `c>=4`, `G(X_d(4,4))=2` for odd `d>=5`, and `G(X_c(5,4))!=2` for even `c>=4`.

This does not establish the four-left-one v=4 value at d=3, any n=6 or general even-n R/A strip, general Q exclusion, exact Q=3, or the staircase conjecture.

## Frozen inputs and publication binding

All three draft hashes were recomputed **before reading their contents**. The repository initially had the stated HEAD and an empty `git status --short`. Every listed source-manifest hash was recomputed and matched. The independently written checker then read old sources through `git show FIXED_HEAD:path`, so its result does not depend on later working-tree edits to the old v=4 status.

| Proof | Independently verified draft SHA-256 | Approved final SHA-256 |
|---|---|---|
| hk | `95c478316907b8741ecbb61469797549ae59ab86b692cec53825460513e2e668` | `0dfd7590f0311656dbbdbfd155fad7b82177a350ecc77bfb89e5489b4599de91` |
| r | `1556ace9bedab473081f2ef410f73a6212d313eeb8baae8567f1a65eb34dbb67` | `61a4b86341226b55961f5a11fa519b7424577c3a3bfcd22c3ea6f988b6b91e6d` |
| a | `f8b90736bddb6166ecb902eab143c5a909135f4bec3d53a4d41165275c833f43` | `bf7aaba74a44c1c72601e6da75cb69e1a5e104e6b4bb405aee1f93d31ea922d6` |

I generated and inspected the actual draft-to-final diffs. They change author/status and provenance wording, relative links and source hashes, display-math delimiters, and the single `t=0` to `q=0` reference notation. An additional text check confirms that all 4 H/K, 15 R, and 18 A displayed mathematical bodies are byte-identical before and after publication conversion. The earlier R/A publication candidates were superseded; only the final hashes in this table are approved.

The mathematical execution was **not rerun** for those metadata and delimiter changes. `verify_q_v4.py` remains exactly the executed script. `verify_q_v4_published.py` is a small adapter that checks that script's hash, adds precisely the approved final proof hashes to its input whitelist, and forwards the same arguments to the same mathematical code. The adapter does not replace or alter any proof obligation.

## Independent mechanical method

The checker is a newly written standard-library Python program. It does not invoke any author checker, old test, old certificate, or CI job. It has no recursive SG evaluator, game-tree traversal, or numerical parameter grid.

Every variable increment is represented exactly as an affine expression `a*h+b`, with `h>=0`. Positivity, zero coordinates, parity, lower bounds, and equalities are checked algebraically. The K proof is split into the explicit c=2 base and c=4+2h induction step, with the reply parameter c-2 in the proved domain and a strict rank decrease of 2. The generator lists one step only from explicitly named new parent families. It also checks that distinct symbolic children do not accidentally coincide at any nonnegative integral h.

Public proof rows were independently transcribed and compared to the generated complete child set. Each claimed reply applies one specified legal decrement, adjacent merge, or final deletion; no search over descendants is used. Its target must match an explicit theorem schema, including the exact parameter domain. A complete mex contract requires actual lower-value witnesses and exclusion of the claimed value from every child.

For P assertions, the only code read from an old checker is the fixed 17-state DFA constant declaration, under its pinned source hash. It is parsed as data and never imported or executed. Variable E runs use the least finite-state fixed point of an arbitrary `EE` block, not a list of selected lengths. The R terminal-two prefix argument also checks the closure of an arbitrary `(EN)^t` block, covering every t>=0. The protected-ends lemma is independently checked on the complete reachable product of DFA state and word-length parity: `{(2,0),(8,0),(4,1),(5,1)}`. Its final NN transition accepts exactly the even parity class.

There are 16 complete new-family certificates, 70 specified legal-reply checks, and 67 symbolic DFA assertion calls. Some expressions recur where different certificates use them; these totals do not claim 70 or 67 distinct mathematical formulae. They count proof obligations, not sampled parameter values.

| Certificate | Exact symbolic domain | Legal operation classes | Distinct children | Derived value |
|---|---|---:|---:|---:|
| V | c=2+2h, h>=0 | 7 | 6 | 1 |
| T_fixed | fixed symbolic base | 6 | 4 | 1 |
| L_fixed | fixed symbolic base | 5 | 4 | 3 |
| B_fixed | fixed symbolic base | 6 | 4 | 2 |
| K_base | c=2 | 7 | 6 | 2 |
| K_step | c=4+2h, h>=0 | 7 | 6 | 2 |
| HN | d=3+2h; whole word ends exactly NN | 8 | 6 | 1 |
| H | d=3+2h, h>=0; K minimum c=2 included | 9 | 8 | 2 |
| R_T1 | d=5+2h, t=1 | 10 | 10 | 1 |
| R_T2 | d=5+2h, t=2 | 12 | 12 | 1 |
| R_J | d=5+2h, h>=0; final decrement is NNN | 11 | 10 | 2 |
| R_W | c=4+2h, h>=0; whole word ends exactly NN | 9 | 8 | 1 |
| R_E | c=4+2h, h>=0; H minimum d=3 included | 10 | 10 | 2 |
| R_X4 | d=5+2h, h>=0; exactly four right ones | 14 | 14 | 2 |
| A_W | c=4+2h, h>=0; exact NN suffix, finite R-then-A contraction | 13 | 12 | 1 |
| A_E | c=4+2h, h>=0; old X2 endpoint d=3 included | 14 | 14 | 2 |

The accepted old 18-child X_d(4,4) table is not regenerated. Its 15 established exclusions and its zero/one witnesses are imported exactly as authorized. Only its three remaining M12, M23, and M78 reply obligations are checked, followed by the one-step X_c(5,4) corollary.

## Critical mathematical checks

**The smallest parameters are covered.** K begins at c=2 through the independently classified fixed position `(3,0,0,3)`; its three short bases each have a complete one-step mex from fixed old values. H at d=3 calls K_2, U_4, the old W_3, the bare E_6, and the D terminal-two theorem at d=3, all within their exact stated domains. R E at c=4 calls H_3. A E at c=4 uses the separately accepted endpoint `X_3(4,2)=2`; it does not silently apply the old d>=5 theorem at d=3.

**NN and NNN are distinguished.** The H terminal-zero and R E terminal-zero witnesses end in exactly NN; the checker proves their complete immediate child sets P directly by the fixed DFA. It does not use the NNN-only positive-value corollary for them. The short R J final-decrement witness genuinely starts EEE, ends NNN, and has odd length. The A W proof uses the four complete suffix children plus eight finite-prefix replies to fixed or earlier W=1 targets. No general preservation of positive nimbers under OAE prefixes is assumed.

**The dependency order is acyclic.** Fixed inputs establish V and the short bases; those establish K, then H. Fixed inputs independently establish R T(1), then R T(2). Short R J/E use H/K and fixed contracted-prefix J/E/F/U values. R X4 uses those short J/E values and T(2). The R/A NN support is independent of R E and R X4. A E uses R E, its NN support, fixed even rows/F, and the accepted v=2 base. The three remaining replies then close A X4, and only afterward is the even-central corollary used. In particular, the bare E theorem used inside H is distinct from the new R E theorem.

**M78 uses a valid direct merge.** `(1^4,d,1,2,1)` merges d with its following 1 to reach A E_(d+1)(0), with even d+1>=6. It does not use the unproved A E_(d-1)(1) candidate. The two left-merge children each merge once to the now-proved R X4 target.

## Exact execution and observed output

The actual command was:

```sh
python /workspace/scratch/261f044369bd/q_v4_fresh_verifier_0jXSBg/verify_q_v4.py --repo /workspace/scratch/261f044369bd/open-math-research --proof-hk /workspace/scratch/261f044369bd/q_r_replacement_draft.md --proof-r /workspace/scratch/261f044369bd/r_strip_drafter_064d7b7/R_TARGET_PROOF_DRAFT.md --proof-a /workspace/scratch/261f044369bd/m78_reply_drafter/CRIM4_Q_FOUR_LEFT_V4_CLOSURE_DRAFT.md --out /workspace/scratch/261f044369bd/q_v4_fresh_verifier_0jXSBg/draft_run
```

The process exited with code 0. Its complete output was:

```text
Proof bytes: all three input SHA-256 values match their frozen independent-verification bindings
Fixed sources: 14 byte hashes match Git objects at 064d7b7d2f1e389a07e329b8e4357ba1e5895bed; no old program executed
DFA protected ends: complete reachable product states=[(2, 0), (4, 1), (5, 1), (8, 0)]; NN acceptance iff total length even; EE fixes 2,4,5,8
OAE prefixes bare/S/D/R/C/A: their DFA states synchronize to 2 after EE
R T-prefix children: d=5+2h, arbitrary (EN)^t; EE closure={8} before N, EN closure={5}, terminal EEN state={2}; all t>=0 covered
V: c=2+2h, h>=0; raw operations=7, distinct children=6, exact witnesses=[0, 2], every child avoids 1; value=1
T_fixed: fixed symbolic base; raw operations=6, distinct children=4, exact witnesses=[0, 2], every child avoids 1; value=1
L_fixed: fixed symbolic base; raw operations=5, distinct children=4, exact witnesses=[0, 1, 2], every child avoids 3; value=3
B_fixed: fixed symbolic base; raw operations=6, distinct children=4, exact witnesses=[0, 1, 3], every child avoids 2; value=2
K_base: c=2; raw operations=7, distinct children=6, exact witnesses=[0, 1], every child avoids 2; value=2
K_step: c=4+2h, h>=0; raw operations=7, distinct children=6, exact witnesses=[0, 1], every child avoids 2; value=2
K induction: c=2 base plus c=4+2h step covers all even c>=2, with rank decrease 2
HN: d=3+2h; whole word ends exactly NN; raw operations=8, distinct children=6, exact witnesses=[0], every child avoids 1; value=1
H: d=3+2h, h>=0; K minimum c=2 included; raw operations=9, distinct children=8, exact witnesses=[0, 1], every child avoids 2; value=2
R_L_lower2: d=5+2h; specified final deletion/decrement legally reach exact values 0 and 1; only lower bound >=2 used
R_T1: d=5+2h, t=1; raw operations=10, distinct children=10, exact witnesses=[0], every child avoids 1; value=1
R_T2: d=5+2h, t=2; raw operations=12, distinct children=12, exact witnesses=[0], every child avoids 1; value=1
R_J: d=5+2h, h>=0; final decrement is NNN; raw operations=11, distinct children=10, exact witnesses=[0, 1], every child avoids 2; value=2
R_W: c=4+2h, h>=0; whole word ends exactly NN; raw operations=9, distinct children=8, exact witnesses=[0], every child avoids 1; value=1
R_E: c=4+2h, h>=0; H minimum d=3 included; raw operations=10, distinct children=10, exact witnesses=[0, 1], every child avoids 2; value=2
R_X4: d=5+2h, h>=0; exactly four right ones; raw operations=14, distinct children=14, exact witnesses=[0, 1], every child avoids 2; value=2
W suffix: exactly four distinct children from five operations; all begin EE and end in accepting DFA states for bare/R/A
A_W: c=4+2h, h>=0; exact NN suffix, finite R-then-A contraction; raw operations=13, distinct children=12, exact witnesses=[0], every child avoids 1; value=1
A_E: c=4+2h, h>=0; old X2 endpoint d=3 included; raw operations=14, distinct children=14, exact witnesses=[0, 1], every child avoids 2; value=2
Accepted v4 ledger: imported 15 exclusions and 0/1 witnesses unchanged; checked only remaining M12/M23/M78 legal replies; X_d(4,4)=2 for d=5+2h
Corollary: X_c(5,4) -> X_(c+1)(4,4) by the one left-interface merge; c=4+2h implies c+1>=5 odd; parent !=2
Observed totals: 16 complete new-family certificates; 70 specified legal replies; 67 symbolic DFA identities; no sampled parameter grid
VERDICT: all stated new-family proof obligations verified, relative to the accepted fixed mathematical inputs; no P0/P1/P2 mathematical finding
```

For portable reproduction against published notes, keep both checker files together and pass actual paths:

```sh
python verify_q_v4_published.py \
  --repo /path/to/open-math-research \
  --proof-hk /path/to/research/CRIM4_Q_R_SHORT_REPLACEMENTS.md \
  --proof-r /path/to/research/CRIM4_Q_R_FOUR_RIGHT_ONES.md \
  --proof-a /path/to/research/CRIM4_Q_FOUR_LEFT_V4_CLOSURE.md \
  --out /path/to/new-output-directory
```

This portable publication command is provided for reproduction; it was not used to repeat the already completed mathematical execution. The original command and raw output above are the actual observed run.

## Artifacts and hashes

All paths in this table are relative to this report's directory. The JSON report contains every generated child, attached first operation, classification, exact witness, specified reply, DFA closure trace, and pinned source hash.

| Artifact | SHA-256 |
|---|---|
| verify_q_v4.py | `cb96e90c6798100cbac489867130540a31a7dc42a9af2359d2af44d0f9de83d0` |
| verify_q_v4_published.py | `2eda5e2ead47762b63fa133abd7e378182b660938c39132f985c93910b127514` |
| draft_run/observed_output.txt | `4f3e02d2ad6d0898084ebf59abb837dace2f2059095e5d9540dc03d2aed72064` |
| draft_run/verification_report.json | `d4e87d5dbd9b24dffdef694e6fac8292515c3f0dbf0c02e5ed8da7c76940ffbc` |
| publication_binding.json | `3f4b587ee0a8b872c2708367ab98d5e5fd99f29942721e14147f3b8c97fb4f4a` |
| hk_publication.diff | `82a2ffd0cfe4c7ed3fa8586014fc08e8c72a6f89d001ad40d1f606d22fd43d3a` |
| r_publication.diff | `4a2f77ded268031d839cbb4a9baaf3f2db3a099280dd8bbd1814a8864494ce70` |
| a_publication.diff | `eae25f3b187e3b89c7f703c4e539759b686164aaec58003f13b3de18d05568a3` |

## Evidence boundary

This is independent symbolic verification against the accepted old mathematical inputs, with manual reading of theorem statements and independent executable checks of the new argument. It is not a formal proof-assistant reconstruction of every old theorem or of the underlying automaton theorem. In particular, the preaccepted 15 exclusions and the old v=2 result remain explicit premises rather than being silently recertified. No conclusion in this report is based on an author's self-reported test result or on the final notes' use of the word “proved.”
