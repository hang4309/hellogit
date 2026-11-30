# Fresh Verifier report: first three frozen local O-D6 manuscripts

## Verdict and exact scope

**Accept the mathematical statements on their stated domains. No P0, P1 or P2 defect was found in these three frozen mathematical artifacts.** This is a fresh Verifier decision, independent of any Reviewer report, author exploration or author checker. It is conditional on the fixed repository's accepted game/DFA/old theorem inputs, as stipulated in the assignment. It does not recertify the entire prior theorem corpus or claim Lean formalization.

The first manuscript proves its local A=2, E=1, B=1 for odd d>=3, M=2 for all positive odd d, and K^(O6)!=2 for odd d>=3. The second proves its R=2, even A=1 including c=2, terminal-two L=1 and four-zero B=2, followed by Z!=2. The third proves J=2 and P!=2 for odd d>=3, using exactly the independently checked second manuscript's L=1 theorem.

None of these three manuscripts alone proves U^(O6)!=2, O=2, original D4, a new original-parent exclusion, general Q=3 or a staircase formula. The two-edge paths U->K->M, U->Z->B and U->P->J are not treated as U options. The O/U local-index distinctions are correct.

## Frozen inputs checked before reading

Repository HEAD and every imported working byte checked here equal commit `72d33fcc7e748547fafff40c010b604be76cd7a2`.

| Artifact | SHA-256 |
|---|---|
| CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md | 55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c |
| CRIM4_Q_O_D6_FOUR_ZERO_REPLY_OBSTRUCTION.md | dbdfed564be02cba2d3a76dbc65a400fb249ea1b4c5c0666a880e9924f87143d |
| CRIM4_Q_O_D6_MIDDLE_REPLY_OBSTRUCTION.md | d5e25e753119c84630d06659dd54864956c3b04bb4e6cb0d3647c9051f69ee88 |

All eight source hashes explicitly listed in the first two manuscripts match their claims and fixed commit. The extra O-reduction and main mathematical-ledger sources were also bound to fixed-commit bytes before inspection, solely to check scope and local row identification. Their complete hashes are retained in `observations.json`.

No Reviewer report or script, author exploratory conversation, author checker, old mathematical checker, SG evaluator, recursive game tree, parameter sweep or CI was read/executed. The AST parser reads only the two literal assignments `TRANSITIONS` and `ACCEPTING` from the old DFA file; no code from that file executes.

## Independent reconstruction and actual observations

`independent_verify.py` was written in this Verifier session from the public rules. It represents each coordinate as an exact affine pair, independently emits every decrement of a positive entry with leading-zero trimming, every adjacent merge and final deletion, then compares against the published tables. Deduplication uses the full resulting tuple. Different displayed rows are checked by solving simultaneous affine coordinate equalities over the whole parity domain. The DFA word decomposition is derived from the resulting tuple, rather than copied from the author's profile.

| Manuscript | Complete tables | Raw legal operations | Distinct rows | Exact row-pair comparisons | Variable profiles | Fixed words |
|---|---:|---:|---:|---:|---:|---:|
| Terminal | 6 | 63 | 44 | 166 | 43 | 1 |
| Four-zero | 4 | 42 | 28 | 86 | 28 | 0 |
| Middle | 2 | 26 | 18 | 73 | 18 | 0 |
| Total | 12 | 131 | 90 | 325 | 89 | 1 |

There were no missing or extra operation labels, no child-tuple mismatch, no unlisted duplicate group, and no additional collision in the stated unbounded domains. All published DFA-profile cells match independently derived prefix, seed, EE-transition and suffix calculations. Rejecting states are used only as nonzero diagnostics.

The independent program also validates 29 exact source/reply edges, 23 parameter-domain inclusions, the actual M1 conjugation and the only new induction. Counts above describe finite symbolic proof objects, not numeric game instances or sampled parameters. `run_first_three.json` records the command and exit code 0; raw stdout and empty stderr are retained. `observations.json` contains each tuple, grouping, collision equation and DFA orbit, so the result is not merely a printed PASS.

### Material endpoint observation: A(c)-D6

For the four-zero manuscript's A(c) central child `(1,0,0,0,0,c-1,2)`, the independently derived prefix is `ENNNNN`, prefix state 3 and suffix `NEEN`. At c=2, the exponent is 1, run state is 6, and suffix state is 5. Applying EE to run state 6 gives 11, so the c=2 seed is not an EE fixed point. At c=4, exponent 3 gives state 11, which is EE-fixed, and the suffix state is 12 for all even c>=4. The manuscript correctly separates the transient instead of asserting a false c=2 fixed point. Its positive exclusion uses the actual legal D7 reply to F4(1)=1, so no zero or positive claim depends on misreading the transient.

### Actual M1 base and strict induction

The first manuscript's M1 is `(1,2,0,0,0,1,1)`. Its word is `ENEENNNNENEN`; reversing and exchanging E,N gives `ENENEEEENNEN`, exactly `(1,1,4,0,1)`. A separate conjugate-partition calculation gives the same increments. The accepted S2 equation (3.1) applies at c=4,q=0, inside c>=4 even.

For d>=3 odd, the sole same-family reply is from `(1,2,0,0,0,d-1,1)` by its local D6 to M(d-2). The coordinate being decremented is at least 2. Rank `(d-1)/2` falls by exactly 1, and at d=3 the target is the proved literal M1. A uses d+1>=4; E includes every even d-1>=2; B is proved before M and does not depend on M. Thus neither a missing base nor circular dependence is present.

## Mathematical proof audit

### 1. Terminal candidate

A's entire option-value set is {0,1}, using the old J statement only at odd d>=3. All four E children are P uniformly, including its d-2=1 endpoint; hence E=1. B has P options, while its only other rows have literal replies to E=1 and Jold=1, so B=1. These supports are independent of M.

In M's complete table, zero occurs in D1/drop and one occurs in M12=B. All remaining options avoid two via a named old value-two target, A=2 or the strictly smaller M(d-2). Complete mex therefore yields M=2. The K local M23 edge is exactly M, retaining all three zeros; this proves K!=2. The complete U inventory is consistent with the stated residual candidate list. The fact that K has a value-two child does not assign a value to U.

Old contract domains were read in the fixed mathematical files: Jold and Lold cover every positive odd t; Kold and Dold require odd t>=3; odd F3 covers every positive odd t. Every use is inside its declared domain. The S2 base is the actual c=4,q=0 theorem application.

### 2. Four-zero candidate

R's zero children and two old-J one-valued rows give the exact set {0,1}, hence R=2. For even A(c), D1 is P, D6 has a legal value-one F4(c-1) reply, D7 equals F4(c)=2, the zero-merge child has a legal F3(c)=1 reply, and the two terminal hooks have value 3. This supplies zero and excludes one, including c=2.

For L, D1 supplies zero. Its D2, D6 and D7 rows reply respectively to F4(d)=1, A(d-1)=1 and Old N(d)=1; the other rows are exactly two. Thus L=1. For four-zero B, zero occurs in the stated P rows and one occurs in its zero-merge child L. Its other non-P rows reply to bare `(d,2)=2` or Old L at d/d+2. Thus B=2, and the actual Z M89 edge gives Z!=2. The secondary source `(2,0,0,0,d,1,1)` has the stated M67 edge to R, independently of U.

The old F4 theorem explicitly includes t=1; even F3 explicitly includes t=2; Old N and bare terminal-two/C-terminal-two calls occur only at odd d>=3. The hook calls use k=4 with positive even c or c+2. No positive formula with a c>=4 lower endpoint is silently applied at c=2.

### 3. Middle-decrement candidate

J's P rows include its even central predecessor at d-1=2. The M12/M23 child is exactly the companion's terminal-two L, not the old terminal row named L. The two terminal children have legal M12 replies to the old L at d or d+2, so avoid two. Zero and one occur and every J child avoids two; therefore J=2. P's exact local M89 edge reaches J, proving P!=2. Its ten-row diagnostic inventory is correct, with only drop accepting, and assigns no extra positive value from rejecting states.

The companion hash in the middle manuscript equals the frozen and independently checked second manuscript hash. Its required lemma is exactly `(1,1,0,0,0,d,2)=1` for odd d>=3. There is no use of U, P, J, or a pending terminal-zero theorem in that companion proof.

## Reproducibility and limitations

The retained script compares all public table/profile claims mechanically but does not compute SG values. Positive conclusions above are mathematical complete-option/mex arguments using the accepted source contracts and checked legal responses. They cover only the named families and their explicit consequences. The source rows remain distinguished by literal tuples and parity, so odd K's exclusion cannot be promoted to an even-K statement or an O/U equality.

One initial execution of the new verifier stopped on a parser bug: the expression `E_(d+2)` preceding a child tuple was misread as a one-coordinate tuple. The parser was corrected to require a comma in a tuple match. This was a Verifier implementation issue, not a manuscript finding; the full corrected execution is preserved in the named run files. No manuscript or repository source was edited.

The public author checker was not provided as a frozen hashed artifact and was not read or executed. The independently generated evidence supplies the verification result; no author self-test or acceptance statement was treated as evidence of correctness.
