# Frozen author handoff

Fixed accepted source commit: `afe4b9966ab4cc5b2ae1cc478ef231bd405a7205`.

The two frozen proof bodies are:

- `CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md`: the full odd terminal-zero
  theorem, its U-star support, and the direct I_d!=1 consequence.
- `terminal_support/CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md`: the separate
  M45 value-one reply proof, authored before the main Z argument.

Their author-freeze hashes remain unchanged from the handoff messages.
Any subsequent correction must create a new version and new binding.

`author_static_identities.py` records the finite-state and conjugation
calculation already executed during authorship. The matching tool-output
transcript is `author_static_identities.log`. It reads only the literal
DFA transition tuple at the fixed commit, never imports or runs the old
script, and contains no SG calculation, recursion, tree expansion, or
parameter sampling. Its seven fixed-point identities cover arbitrary
nonnegative h in d=3+2h; the last assertion is one literal conjugation.

These are author working materials, not independent review evidence.
The complete symbolic move lists, collision checks, source domains and
dependency arguments remain in the two proof bodies. Both proofs require
the separate Reviewer and fresh-context Verifier before promotion.

The terminal-support note retains its unused alternate-reply route.
The main note preserves the correct distinction between Z1 and I1 and
the now-refuted I_d=1 sufficient candidate. No new even-interface value
or future derived theorem is a premise of either author proof.
