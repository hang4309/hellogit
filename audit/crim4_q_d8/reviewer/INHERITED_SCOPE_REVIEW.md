# D8 inherited-source and domain review

Reviewer role: independent reviewer, not author or implementer.

Fixed mathematical input: `b0d32b10887aee19d98c3dde1443591f208e63d5`.
The repository HEAD was read back at this hash and the working tree was clean.
Source bytes and SHA-256 digests are recorded in `baseline_sources.json`.

## Scope and conclusion

The requested next claim is `G(K_d)=1`, where
`K_d=(1^6,d,0,1)`, for odd `d>=5`, with `d=3` verified independently.
The accepted checkpoint does not already prove this claim. No inherited
mathematical blocker was found in the three specific accepted inputs needed
to begin this continuation. Their exact domains and logical force are below.

1. Central R2 Section 5 gives all 17 legal operations and 16 distinct
   children of K. The only duplicate is the pair M78/M89 beside the suffix
   zero. Seven distinct children are P: D3, D5, D9, M23, M45, M67 and
   M78=M89. Nine remain: D1, D2, D4, D6, D7, M12, M34, M56 and drop.
   This table gives P/N status only; rejecting DFA states do not give
   exact positive SG values.
2. The five-left odd terminal-zero theorem gives
   `G(1^5,d,0)=1` for every odd `d>=3`. Its proof has its own accepted
   odd induction base at d=1. It does not depend on the disproved
   candidate `G(1^5,d,1)=1`.
3. Central R2 Section 2.1 gives
   `G(mu meld (c,0,0))=1` for OAE mu and even `c>=4`.
   It applies to the six-step even staircase prefix and `c=d-1` when
   odd `d>=5`. It does not assert a general positive-SG preservation
   rule and it supplies no result at c=2.

## Endpoint and dependency obligations for the new proof

- K's D7 child can decrement its final 1 to `(1^6,d-1,0,0)`.
  The accepted protected-suffix theorem certifies that reply only for
  odd d>=5. At d=3 the needed `(1^6,2,0,0)` value is a separate
  mathematical obligation.
- Each of the remaining eight N-child rows needs a literal legal
  reply, with an independently established SG-1 target in its stated
  domain. A complete all-domain proof of any newly introduced supports
  must precede the K mex conclusion.
- A new support's P rows need an exact DFA consequence across the whole
  claimed parameter domain, not sampled values. Any induction needs a
  proved endpoint and a strictly decreasing measure.
- The original parent's D7 boundary issue at d=3 is distinct from the
  present D8 boundary issue. Proving D8 at d=3 alone must not close D7.

## Findings

No P0/P1 inherited defect was found in the scoped source statements.
The c=2 restriction is an explicit proof obligation, not an inherited
error. The historical root HANDOFF tail is outside new mathematical
scope and should retain its already published byte identity.

The parent handles live GitHub and authorized personal-notification
checks. This report makes no independent claim about external freshness.

## Execution limits

This preliminary review read the fixed source and domain statements,
the move definition, the accepted P/N transition data, and the prior
M12 scope record. No SG recursion, game-tree expansion, parameter sweep,
old checker/test/certificate or CI was run. No drafter scratch artifact
was opened. Frozen new proofs will receive a separate hash-bound review
and an actually executed narrow symbolic checker.
