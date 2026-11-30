# Independent review: the even central support and its actual base

**Decision: ACCEPT for the exact frozen statements and domains below.**

- Manuscript: `CRIM4_Q_O_D2_EVEN_CENTRAL_SUPPORT.md`.
- SHA-256 verified before reading: `4524fce4387efacec804437093eaf8b45012af2f8389ed60ebb807b3ed27c9be`.
- Accepted old-source pin: `ad41ccec394051a4014da064dd8f3180041d728f`.
- Findings: **P0: none; P1: none; P2: none**.
- Independent execution: `runs/central_001/execution.json`, exit 0.

## Mathematical decision

The proof establishes

\[
G(1,0,1,0,0,0,c,0,0)=1,\qquad
G(1,0,1,0,0,0,c,0,1)=2
\quad(c\ge2\text{ even}),
\]

and the single fixed value

\[
G(1,0,1,0,0,0,2)=2.
\]

The Z proof is a complete six-row mex argument with five zero rows
and one child having a direct value-one option. The actual S2 target
at c=2 is imported separately from the old three-zero manuscript;
its exact conjugation to `(3,0,4,0)` was verified independently.
The c>=4 S family is not extended down to two. The Z central
decrement's real minimum exponent is one, and its EE identity holds
at that seed.

The fixed E2 proof uses its own complete six-row table. Four rows
are zero, one has exact value one by the accepted even L theorem
at 2, and the central child has M12 to the accepted actual odd L1
of value two. The old odd L theorem explicitly includes 1. This
fixed proof does not invoke the old E-even family at its excluded
endpoint and does not depend on T2.

Both new fixed conjugate applications are literal word identities:

| New fixed target | Exact conjugate | Accepted parameter/value |
|---|---|---|
| `(1,0,0,0,0,0,2,0)` | `(2,0,6)` | D-row at 6, value two |
| `(1,0,1,0,0,0,1,0)` | `(2,4,2)` | Two-terminal-two at 4, value two |

Every displayed word equals the canonical word of its full tuple,
and reversal followed by E/N exchange gives the stated conjugate.
These are fixed identities and accepted theorem applications, not
numerical Grundy evaluations or parameterized zero-block symmetries.

## Genuine T2 base and strict induction

The complete eight-row T table specializes to eight distinct actual
children at c=2. Its drop is zero and D9 reaches the already proved
Z2=1. The six remaining rows have actual value-two replies using,
respectively, R3(2), the first fixed conjugate target, the second
fixed conjugate target, actual CF2, actual CF2, and new fixed E2.
Every certificate is available before T is invoked. No c>=4 theorem
or T0 assertion is used at this base.

For even c>=4, the only new-theorem recursion is the D7 child's
second D7 move to T at c-2>=2. Its decremented coordinate is
c-1>=3. The source rank `(c-2)/2` becomes `(c-4)/2`, a strict drop
of one, with the first step reaching the actual T2 base. The
remaining six nonzero rows use unconditional old or already proved
supports, split at c=2 exactly as stated. Thus every child avoids
two while zero and one occur, proving the full even T formula.

For the separate odd-d C source, its D6 and D7 children both have
the displayed single legal replies to T at d-1. This parameter is
even and at least two; d=3 reaches the actual T2. These establish
two child exclusions, without a C mex conclusion in this note.

## Independent proof-object accounting

| Table | Raw moves | Rows | Affine pairs | Fixed pairs | EE profiles | Fixed child words |
|---|---:|---:|---:|---:|---:|---:|
| Z, even c>=2 | 12 | 6 | 15 | 0 | 6 | 0 |
| Actual E2 | 10 | 6 | 0 | 15 | 0 | 6 |
| T, even c>=2 | 13 | 8 | 28 | 0 | 8 | 0 |
| Sum within tables | 35 | 20 | 43 | 15 | 14 | 6 |

All 43 affine pairs are solved over the entire even domain, all
15 fixed pairs are compared literally, and every actual DFA profile
or fixed word agrees with the frozen text. The T2 specialization
is a boundary proof using the same complete T table; it adds no
fourth table or fourth mex proof. H1/H2 are two new fixed conjugate
applications; the S2 conjugate is an old accepted input. All 14
specified support/context/application edges were checked.

## Evidence and scope

`runs/central_001/results/independent_observations.json` retains
the complete mathematical checks, exact old-source contracts and
byte hashes, fixed words and conjugates, true base, strict rank,
all domains, and literal edges. The run folder contains the
preexecution script, actual command, UTC timestamps, real exit code
and raw streams. Every old source is read with fixed-pin `git show`;
only literal old DFA data are parsed.

Author code/output and other-agent reports were not read. There was
no SG evaluator, recursive game tree, parameter sweep, old
checker/certificate or CI execution. This decision accepts the
mathematics and does not certify unseen author execution claims.
No C, A, O, original D4, original-parent, general-Q, or staircase
value is inferred from this support alone.
