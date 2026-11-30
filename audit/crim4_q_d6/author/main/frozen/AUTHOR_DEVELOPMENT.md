# D6 author development record

This is provenance for drafting, not an independent review or a positive
Grundy-value certificate. The fixed accepted repository input was
`6eacee8f915d56d170e84354bb65e81f395f6e90`.

## Scope and execution

The author read accepted mathematical source text, constructed expressly
named complete one-step tables, and read the literal DFA transition tuple
through AST only. The initial `inspect_named_d6.py` was revised during
drafting to inspect the named H, A, A2, B, R, S, U, T5, L5 and H3 candidate
families. Those runs computed P/N transition identities only, with one
odd seed and an exact EE fixed point; they did not evaluate positive SG
values, sample parameters, or expand successor trees. The tool transcript
records those actual inspection outputs. This file does not manufacture
retrospective on-disk logs for the earlier revisions.

The final `check_d6_symbolic.py` is a separate author transcription check
for the nine complete tables actually used in the main proof. Its one
executed run completed with exit code 0 and empty stderr. The exact
command/output/exit record is `check_d6_symbolic_run1.log`; the full
affine/profile/reply ledger is `d6_symbolic_tables.json`. No failed final
checker run occurred. The checker never imported or executed the old DFA
program or any old test or certificate.

## Rejected reasoning candidates, resolved before freeze

1. **False OAE prefix `(2,1,1,0)`.** The drafting discussion briefly
   identified its word incorrectly as `EE | ENEN | NN`. Its actual word is
   `EENENENN`, so that identification was invalid. The auxiliary author
   caught the error before any proof was frozen. For the shared child
   `(1^4,0,d,1,0)`, the final auxiliary proof instead uses the literal M45
   merge removing its internal zero, reaching `(1^4,d,1,0)`. Its prefix S4
   is OAE with word `ENEN | ENEN`, and the suffix is exactly Y_d(1).
   This correction is reasoning provenance, not a claimed failed program
   run. The false prefix is absent from the frozen proof.

2. **Shorter A2 candidate `(1,1,0,d,1)`.** A P/N table was inspected while
   searching for a shorter support. The accepted Four Part III.2 terminal
   value, also cited in TerminalTwo Section 5 and ThreeLeft Section 6.2,
   gives `G(1,1,0,d,0)=1` on the required odd d>=3 domain. Thus A2 has a
   final-decrement option of value one and cannot itself have value one.
   A2 was not adopted as a premise. The final proof establishes A4 from
   three different W supports and exact old values.

3. **Unused terminal-zero R/S/U route.** The named candidates
   `(1,1,0,1,0,d,0)`, `(1,1,1,0,0,d,0)`, and `(1,2,1,0,d,0)` received
   complete one-step P/N inspection tables. No exact positive values were
   established or asserted for them. A possible common-child obstruction
   was considered only as a question. This route was abandoned when the
   simpler literal M12 replies to Wv, Wj and Wp were found. None of R/S/U
   or that possible obstruction enters the main proof. The auxiliary
   author also preserved their stopped named-table investigation separately.

4. **Previously proved OldT rediscovered while drafting.** A short
   complete mex for `(2,1,0,d)` was considered, then the exact accepted
   result was located in Four Part II Section 4 equation (4.3), for odd
   d>=3. The main proof cites that accepted theorem and does not count a
   duplicate proof as a new contribution.

5. **Old shared D5/D6 candidate.** No exact value was assumed for
   `(1^4,0,0,d,1,1)`. In the final proof it is merely H's local D5 child,
   which has a final-decrement reply to the exact old OAE suffix lift
   `(1^4,0,0,d,1,0)=1`. Thus only its exclusion from value one is used.

## Drafting collaboration and final dependency order

The support author supplied an independent drafting component proving
eight terminal-zero families without assuming A4 or H. The root author
suggested the all-P argument for `(2,0,1,d,0)`; the main author supplied its
full six-child table and exact all-domain DFA profiles in the frozen main
manuscript. These are authorship contributions, not independent review.

The main proof's new order is four all-P supports, three W supports,
A4, then H. The separate eight-support proof is mathematically independent
of that chain and supplies four H replies. Old D8C, the old five-left
even interface at d+1>=4, and the exact OAE suffix lift supply the other
specified H replies. No proof depends back on H or an unproved parent.

The main author's record and checker must remain separate from the
independent Reviewer and fresh-context Verifier evidence. No independent
acceptance is claimed in this development record.
