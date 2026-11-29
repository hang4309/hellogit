# Q continuation: evidence, rejected gap, repaired proofs, and publication scope

**Date:** 30 November 2026 (UTC+8).
**Research branch:** crim4-staircase-sg-20261129.
**Mathematical input checkpoint:** 2bda03505c880ad7cfcc0e0cf4c1bf97a17bdfbc.

## 1. Repository, audit and personal-mail check

At the start of this continuation, [PR #5](https://github.com/hang4309/open-math-research/pull/5)
still had head 2bda035, was open, Draft and unmerged. Existing audit issues
were initially unchanged. The personal Gmail profile was verified before
read-only searches; no work mailbox or reauthorization flow was accessed.
The latest matching project notification remained the already investigated
historical failure [46286014849](https://github.com/hang4309/open-math-research/actions/runs/46286014849).
A repeat search before publication found no newer matching notification.

The prepublication issue check found the newly opened
[issue #15](https://github.com/hang4309/open-math-research/issues/15).
All three reported malformed backtick spans were present in the research
branch's historical HANDOFF segment. They were repaired in
[58c5a5c](https://github.com/hang4309/open-math-research/commit/58c5a5cbb7adf9173e71f47709b0449a51d23286),
together with the two preservation descriptions. The fixed history is
preserved except for those three formatting corrections; its source
commit link, mathematical content, commit identifiers and run identifiers
remain unchanged.

The corrected pre-update HANDOFF had 214 non-fenced backticks and no
odd-count line. Its exact published content was read back and matched.
The issue also asks for a main-branch edit; that part was not performed
because the user explicitly requires no main changes. The cross-branch
issue was not closed or commented on.

This continues the admitted Q research problem. No new global originality
claim, new source P/N theorem, other research module or main edit is made.

## 2. Version-locked mathematical outputs

| Proof note in research/ | SHA256 |
|---|---|
| [CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md](../research/CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md) | 39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126 |
| [CRIM4_Q_TERMINAL_TWO_SUPPORT.md](../research/CRIM4_Q_TERMINAL_TWO_SUPPORT.md) | 63231e2d79b2bf7d7cdca530aeb1258da2cb1a70dbe9171a16013dc53af98b2f |
| [CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md](../research/CRIM4_Q_FOUR_LEFT_ONES_TERMINAL_TWO.md) | 2da770257b61926ac3518d2f1a475204778395ef75dd502443b0885d4c69e33f |
| [CRIM4_Q_FIRST_LEFT_MERGE.md](../research/CRIM4_Q_FIRST_LEFT_MERGE.md) | 8b5e83a54f9a343a70f56cdedcabc22eb7d27a097023e1c886658c52ea764617 |
| [CRIM4_Q_LEFT_ZERO_BOUNDARY.md](../research/CRIM4_Q_LEFT_ZERO_BOUNDARY.md) | 1bbc1afc79d0ce1acc5e6e6691e2c081e5d17b44677a9890f1676b67018f14d6 |

The existing Old, S2, Four and Closure notes remain accepted inputs.
Their old proofs were not redone. New positive values come from complete
symbolic mex arguments, explicit replies and strictly decreasing
parameter inductions, not from SG enumeration.

## 3. Review roles and actual rejected findings

Drafting, first review and fresh verification were separate agent roles.
The fresh verifier did not read the first reviewer's reports. The final
reports are:

- [Interface/support/terminal independent review](CRIM4_Q_BOUNDARY_REPLIES_REVIEW.md).
- [First-left-merge and left-zero independent review](CRIM4_Q_LEFT_CHILDREN_REVIEW.md).

Both independently reviewed the actual theorem domains and fixed
boundary cases. Their acceptance is relative to the stated old inputs,
not a Lean proof or an independent reproof of the public P/N theorem.

### P0: an incorrect zero claim in the first left-merge draft

Rejected draft SHA256:
a892ac20db7d21f80c1aede816b42db5497f500ade66d0144454da622dc1afe2.

It claimed that J_d=(1,1,1,d,0,0), odd d>=3, was P and used that
claim in a complete-mex argument. The first reviewer checked the actual
DFA chain:
$$
3\xrightarrow{E^d}11\xrightarrow{N}14\xrightarrow{N}12
\xrightarrow{N}9.
$$
State 9 is rejecting. Therefore the draft's all-P justification failed.
No result was published using that argument.

The repair first proves
$$
G(L_d)=G(2,1,d,0,0)=1.
$$
All non-first-E moves of L_d give even-length protected P positions.
The first-E child is S2 meld (d,0,0), also P by the accepted OAE-prefix
zero preservation. J_d merges its first two 1s to L_d, so J_d is not 1.
This is the exact exclusion needed by the original mex.

The revised draft SHA256 was
ce8d9fd09bee0a8c955df988ad94bad1d79b96cb29be74f9d384373b39c380c0.
The first reviewer accepted the repair and its complete dependency chain.
The fresh verifier read only this revised draft, independently checked the
rejecting state and the SG-1 reply, then compared the locked publication
candidate. No P0/P1/P2 issue remained in that candidate.

### P2: raw move multiplicity in the terminal support note

The original support draft said that two zero-adjacent merges of
V_c=(1,0,0,c,1) give U_c. In fact the three edges (1,0), (0,0),
and (0,c) all give that same child. Both independent reviewers found
the wording error. The distinct option set and mex were already correct;
the publication wording now says three merges.

## 4. Reproducible checks and their limits

Run from the repository root:

    python audit/crim4_q_boundary_replies_symbolic_check.py --repo .
    python audit/crim4_q_left_children_symbolic_check.py --repo .

Both support an optional --output PATH for a full JSON record. They use
only the Python standard library and lock the publication input hashes.

| Repository checker | SHA256 | Actual check scope |
|---|---|---|
| [crim4_q_boundary_replies_symbolic_check.py](crim4_q_boundary_replies_symbolic_check.py) | e324d768b79d5f6503e26b931bd53a36f5e66f1d383f2257d84ff92e78a09803 | 17 complete option sets, 69 replies/witnesses, 2 conjugations, 16 uniform DFA identities, 4 fixed states and the three-merge multiplicity |
| [crim4_q_left_children_symbolic_check.py](crim4_q_left_children_symbolic_check.py) | 42ac098a068284199afc29cb69450f74776e357a15b9653a63ab0510dbdc7d94 | 5 complete option sets, 6 protected-family exception classifications, 43 replies, 22 uniform DFA identities, 8 prefix states, two explicit d=3 collision checks and the four-candidate partition |

The fresh verifier ran both scripts. The publisher also reproduced the
same assertion sets during publication preparation. The final whitespace
gate removed one extra terminal LF from each of the terminal-two and
first-left-merge notes. The verifier independently confirmed byte equality
after this newline-only normalization, checked that the script changes
were only updated hash constants, then ran both final repository scripts
once with the same assertion counts and no added checks. The hashes in
this record are the accepted final locks. The second script imports only
symbolic move/DFA primitives from the first; it does not rerun the first
script's checks. The checks contain no SG evaluator, recursive traversal
or parameter sweep. Counts can overlap and are not confidence scores.
The unbounded conclusions depend on the written proofs and review,
not on a finite test count.

Documentation checks covered input hashes, complete publication
differences, mathematical delimiters, local links and whitespace.
The updated Q summary, plan and handoff scope received a separate read
for overclaiming.

## 5. Exact accepted progress and retained unknowns

New interface values are
$$
G(1^3,c,1)=1\ (c\ge1\text{ odd}),\qquad
G(1^3,c,1)=2\ (c\ge2\text{ even}).
$$
This closes the missing X6(3,2) exclusion. The terminal and first-left
results are
$$
G(1,2,1,d,2)=2,\qquad G(2,1,1,d,1,1)=1
\quad(d\ge3\text{ odd}).
$$
Together they reduce the former eight unresolved children of X5(4,2)
to three internal left-zero children and the last left-merge child.
Ten of its fourteen distinct children now avoid 2; its existing zero
and one witnesses remain valid. The parent equality is equivalent
to all four remaining children avoiding 2, but those conditions are open.

The selected left-zero child is Z_d=(1^3,0,d,1,1). Its proposed
last-deletion reply K_d=(1^3,0,d,1) is proved at least 3, so it cannot
supply SG 2. The left-zero note proves an exact four-candidate description
of possible SG-2 replies, while retaining the separate alternative of
proving no child has SG 1. Neither route is completed.

The full u=4 X5 strip, larger-u X5 cases, general Q exclusion and exact
Q=3 are not claimed. New commits skip the existing finite-SG CI workflow;
there is no fresh CI or formal-kernel certification of these proofs.
PR #5 remains Draft and unmerged.
