# Fresh-context Verifier — terminal M45 support

## Verdict

**ACCEPT in the manuscript's exact scope.** For every odd integer d >= 3,

- G(1,1,3,d,0) = 1;
- G(1,1,1,2,d,0) != 1, via the literal M34 reply to the first family.

This verdict assigns no exact value to the second family, no value to the
larger five-left terminal-zero family, and no value to an I-family or an even
interface. No P0, P1, or P2 defect was identified in this support manuscript.

## Frozen inputs and independence

The manuscript was hashed before reading its body:

`eed24c7f2ce4812103af46b92f90937056da87d7edac00edbf09e996f4ff7fdb`

Path: `/workspace/scratch/261f044369bd/even5_zero_author/terminal_support/CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md`.

The fixed accepted repository HEAD was independently confirmed as
`afe4b9966ab4cc5b2ae1cc478ef231bd405a7205`. All four stated accepted-source
hashes match. Only accepted Markdown sources and AST literals of the DFA were
used. The DFA Python module was neither imported nor executed. No author
checker, author JSON, author log, other reviewer's result, old test,
certificate, or CI run was read or used.

## Independent execution and mathematical coverage

`check_01_terminal_support.py`, using the newly written `symbolic_core.py`,
was actually executed once. Its actual return code is **0**. The unedited
combined output is `run_01_terminal_support.rawlog.txt`; the return code is
also stored in `run_01_terminal_support.exit.txt`. The execution record
contains the code hashes, raw-log hash, command, and UTC times. It records
**133 assertions and 0 failures**. No failed run has been discarded; there
was no failed execution for this stage.

The assertions are evidence of the following checks, not a substitute for
their mathematical scope:

1. The parameter is the affine form d = 3 + 2h, over all integer h >= 0.
   Positivity and domain endpoints are inequalities in h. The endpoint d=3
   is included by the intercept, without parameter sampling.
2. Both named bare parents (3,d,0) and (5,d,0) have exactly five legal
   operations and four distinct children. Their full symbolic tables match
   the manuscript. M23 and final deletion are the only duplicate operations.
3. Every pair of operation results is compared by solving its affine
   coordinate equations over h >= 0. There are no isolated or endpoint
   coincidences beyond the claimed duplicate.
4. The protected-end P hypotheses hold for all three zero-terminal children
   in each bare table: initial run at least 2, final NN, and even canonical
   length. Every bare child, including (a,d), was also checked directly by
   an exact finite EE transition orbit. The orbit for the manuscript's
   nontrivial (a,d) claim is the singleton state 5 before its last N, which
   goes to accepting state 2.
5. The R_d table contains all nine operations and exactly eight distinct
   children. The only duplicate is M45 = final deletion. All suffix P
   children have initial EE, and the S2 prefix reaches state 10, synchronized
   with the initial state after EE. Both the suffix and full P words were
   checked through exact finite orbits.
6. The four other R_d children have precisely the displayed single legal
   replies: the D1 and D2 children reach (3,d,0) by D1 with the required
   leading-zero trimming; M12 and M23 children reach (5,d,0) by M12.
7. The bare complete option sets are all P. R_d's complete option set has a
   P option, and every other option either is P or has a reply to a proved
   value-one position. Therefore the corresponding mex is 1. The final
   literal C_d -> R_d merge is legal at every allowed d.

The only positive-value dependencies are proved in order within this
support: the two bare mex arguments, then R_d, then the C_d exclusion. The
accepted sources supply move semantics, exact P classification, and the S2
P-preservation statement in its correct EE-initial domain. No positive-value
preservation for arbitrary OAE prefixes is assumed.

## Method limits honored

There was no SG-value function, SG recursion, recursive game tree,
parameter-value sweep, finite numerical extrapolation, or execution of old
code. Finite DFA state orbits are exhaustive finite-state proofs for all h;
they are not parameter samples. One-step constructions were restricted to
the manuscript's named new parent tables and literal replies.
