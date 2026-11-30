# Independent verification of the six-left-one even row

## Verdict and role

**Verified, with no P0 or P1 mathematical finding.** The two frozen proof
objects establish

\[
G(2,1,1,1,1,1)=1,
\qquad
G(X_c(6,0))=G(1,1,1,1,1,1,c)=1
\quad(c\ge2\text{ even}).
\]

This is a fresh-context independent Verifier result. I read neither the
authors' checker/results nor the separate Reviewer's report or outputs.
I independently read the relevant accepted source blobs at the fixed commit,
wrote `verify_even6.py`, and actually executed it. The exit code was zero;
`execution.txt` contains the command and observed output. The accepted source
proofs are inputs, rather than proofs repeated or programs re-executed here.
This report does not substitute for the separately assigned Reviewer role.

The new checker regenerates only the explicit, named immediate-move tables
and stated replies. It computes no SG value, recursively traverses no game
position, searches no game tree, samples no parameter, and executes no old
test, certificate or CI. It reads the old automaton Python file with AST
literal extraction only. Rejecting states are never interpreted as a
particular positive SG value.

## Frozen inputs and reproduction

The fixed accepted-source commit is
`9061df7a0679e423c644145caa33c061f113dff5`.
Both handoff hashes were computed and matched before reading the corresponding
draft content. The final execution checks them again.

| Object | SHA-256 |
|---|---|
| `CRIM4_Q_SIX_LEFT_EVEN_BASE.md` | `37ebf4e32869455f82d638b4f23b77bcfad1f6b6da03e464f503fce7e89b6725` |
| `CRIM4_Q_SIX_LEFT_EVEN_ROW.md` | `0f549e2229910f22a00287298286cddcde1d0e46dd41ff108fd0f2aa2f6505ba` |

`source_manifest.json` records the exact Git blob identifiers and SHA-256
hashes of nine accepted source files. These include the main draft's eight
listed sources and the accepted fourteen-child boundary ledger actually
used to assess the parent consequence. Each hash is independently recomputed
from `git show COMMIT:path`; the working tree is not the source authority.

The checker is portable and requires only Python's standard library, Git,
the pinned commit, the two exact draft files, and explicit path arguments:

```sh
python verify_even6.py \
  --repo /absolute/path/to/open-math-research \
  --base-draft /absolute/path/to/CRIM4_Q_SIX_LEFT_EVEN_BASE.md \
  --main-draft /absolute/path/to/CRIM4_Q_SIX_LEFT_EVEN_ROW.md \
  --out /absolute/path/to/verification-output
```

The script has no private `/tmp` prerequisite or implicit current-directory
dependency. A replay against publication copies with citation-only changes
must use the preserved original frozen drafts; publication differences are
to receive separate byte/diff binding and require no mathematical rerun.

## The independent base verification

The short helper positions have the claimed canonical word lengths:

| Helper | Position | Word length | Initial-E exception excluding value 1 |
|---|---|---:|---|
| E | (2,0,1,1,0) | 9 | (1,0,1,1,0) is P, DFA state 2 |
| C | (2,2,1,1,0) | 11 | Fixed H endpoint has value 2 |
| D | (2,1,1,2,0) | 11 | Fixed Interface §4.2 at c=2 has value at least 3 |
| A | (2,1,0,1,1,0) | 11 | (1,1,0,1,1,0) merges its first two ones to E |

For each named helper, the checker deletes every individual boundary letter,
classifies the two initial E letters and two final N letters as the two
exceptional types, and verifies that every other deletion retains initial
EE, final NN, even word length, and canonical form without trimming. Those
children are within the exact accepted protected-ends theorem. The final-N
child in each case is explicitly P, in state 2. The boundary-letter result
set equals the independently generated composition-operation result set.
Thus the classification is exhaustive, not merely a list of chosen replies.

The dependency order E,C,D then A is acyclic. These four SG-1 conclusions
use zero-present/one-absent mex; no even-six-left theorem is used.

At K=(2,1,1,1,1,1), the checker regenerates all six decrements, five
merges and final deletion, and verifies that they yield twelve distinct
children. The six zero rows are exactly D1,D2,D4,D6,M34,M56. Five further
rows have the claimed single final-coordinate decrement to value 1:

| K row | Literal reply | Established value source |
|---|---|---|
| D3 | A=(2,1,0,1,1,0) | New preceding helper |
| D5 | (2,1,1,1,0,0) | Conjugate to Old Y3(3) |
| M12 | (3,1,1,1,0) | Old Lemma 2 at d=n=3 |
| M23 | C=(2,2,1,1,0) | New preceding helper |
| M45 | D=(2,1,1,2,0) | New preceding helper |

The sixth nonzero row is the final-deletion position (2,1,1,1,1),
whose accepted Endpoint §4 lower bound is at least 3. The exact conjugacy
for D5 is mechanically checked by reversing the canonical word and swapping
E/N. Therefore every K child excludes 1, and zero occurs. This proves K=1.

The claimed base chain is literally
X2(6,0) -> S7 -> K, with final-coordinate decrement followed by merging
the first two ones. It shows S7 is not value 1. It does not assign S7 an
exact value and is not used to assume the main theorem.

## All-parameter move, state and reply verification

Every variable increment is represented as an exact affine expression in
c=2+2h, for an arbitrary integer h>=0. All operation identities are affine
equalities. Pairwise child collisions are decided by solving every
coordinate equality exactly over nonnegative integer h, using rational
arithmetic. No finite h-range is checked.

For DFA claims, the checker reads the constant prefix and initial E block,
then follows the deterministic transition on EE until the first repeated
state. The resulting transient and cycle cover every h>=0. The fixed
remaining suffix is applied to every state in that exact orbit. This is a
finite-state closure certificate, not parameter sampling. `result.json`
records the actual orbit, cycle entry, suffix and output states for each
symbolic child.

| Main-draft family | Raw operations | Distinct children | Only duplicate pair |
|---|---:|---:|---|
| V=(2,0,1,1,c) | 9 | 8 | M12=M23 |
| U=(2,1,1,0,c) | 9 | 8 | M34=M45 |
| R=(3,1,1,1,c) | 10 | 10 | None |
| W=(5,1,c) | 6 | 6 | None |
| S=(1,1,3,1,c) | 10 | 10 | None |
| T=(2,0,1,1,1,c) | 11 | 10 | M12=M23 |
| J=(2,1,1,0,1,c) | 11 | 10 | M34=M45 |
| X=(1,1,1,1,1,1,c) | 14 | 14 | None |

Every displayed zero-state assertion and each named positive reply agrees
with the independent computation. All claimed duplicates hold identically;
no other collision has a nonnegative integer solution, including at c=2.

### Exact c=0 bases and parameter domains

The V,U,R,W,S inductions start at c=0; the X induction starts at c=2.
These distinct lower bounds must not be conflated.

| Base/input | Exact accepted domain used |
|---|---|
| V0=(2,0,1,1,0) | New Base E, proved before V |
| U0=(2,1,1,0,0) | Exact conjugate (3,1,1,0), Four III.4 (4.1) at positive odd d=1 |
| R0=(3,1,1,1,0) | Old Lemma 2 at d=3,n=3 |
| W0=(5,1,0) | Old Lemma 2 at d=5,n=1 |
| S0=(1,1,3,1,0) | Old §3.3, Theorem 3: OAE prefix S2 and exactly Y3(1) |
| S's first child reply (3,1,c) | Four III.4, even c>=2 |
| T final-deletion child | Conjugate to (1,1,1,2,0), Interface §4.2 at even c=2 |
| J final-deletion child | Conjugate to H=(1,2,1,1,0), accepted Endpoint (1) |
| X's D1 reply | Fixed S5=1, Four II.1 |

S2's OAE property is checked from its row and column lists (2,1), with
the required odd-indexed entries even. Only the accepted specific
terminal-zero lift is applied; no arbitrary OAE positive-value preservation
is assumed. The U0 endpoint really lies in the source's positive odd domain
including 1. The fixed source dependency reading confirms that S5, H and
the Interface inputs do not use the present K or six-left-one theorem.

For V,U,R,W and S, the central-child reply is exactly a second decrement
of the last coordinate, reaching the same family at c-2. The resulting
parameter is even and at least zero; it equals the stated base at c=2.
All other children of V,U,R,W are P. S has seven P children and three
explicit value-1 replies. This closes the five inductions in their stated
order, with strict decrease by two.

T and J each have eight P children, a merge child replying to V_c or U_c,
and the fixed terminal exception above. Every child excludes 1. These are
direct complete mex arguments; neither T nor J needs induction or any
positive claim at odd parameter.

### The main mex and the c=2 exception

The eight P rows of X are D2,D4,D6,M12,M34,M56,M67 and final deletion.
The other six rows have these exact replies:

| Main row | Value-1 reply |
|---|---|
| D1 | Delete c to S5 |
| D3 | Merge first two ones to T_c |
| D5 | Merge first two ones to J_c |
| M23 | Merge initial 1+2 to R_c |
| M45 | Merge its third 1 with 2 to S_c |
| D7, c=2 | Merge the first two ones of S7 to K |
| D7, even c>=4 | Decrement c-1 to X_(c-2)(6,0) |

The independent exact DFA orbit for D7 starts after the S6 prefix in
state 10. After its initial E it is at 1; repeated EE reaches 4 and fixes 4.
The final N therefore produces state 3 at c=2 and state 8 for every later
even c. This actual degeneracy is retained, without assigning either state
a positive SG value.

The main c=2 argument uses only K and the already completed helper families.
For c>=4 the recursive target has even parameter at least 2. There is no
main-theorem call at c=0. Zero is present and every child excludes one at
each stage, so the mex is exactly 1 for every even c>=2.

The combined dependency graph has no cycle after separating the explicitly
decreasing self-inductions. In particular, V depends on New Base E; T
depends on V; J depends on U; S depends on W; X depends on K,R,S,T,J.
No main X conclusion or unresolved D3/B6 value is a helper premise.

The extra warning about L2 is also correct: decrementing the last 2 of
(1,1,0,0,1,1,2) reaches the conjugate of (1,1,1,3,1), whose SG is 1 by
Interface (1) at odd parameter 3. Thus the alternative helper cannot supply
an SG-1 reply at that boundary. This is ancillary; the proof uses T.

## Parent consequence and limits

The new c=4 instance supplies the actual value-1 child D7=X4(6,0) of
P=X5(6,0). It also settles D7's no-two condition. The accepted boundary
ledger is reused, rather than re-proved. Its other seven established
no-two rows remain established, and its seven previously open rows lose
exactly D7. Therefore the remaining set is exactly

\[
\{D4,D5,D6,M12,M23,M34\}.
\]

Since P already has the zero option S6, it now has values 0 and 1 among
its options and hence G(P)>=2. In combination with the fixed ledger, the
precise residual condition is that G(P)=2 if and only if all six remaining
children avoid 2. None of those six exclusions is proved by this work.
No exact parent value is certified.

More generally, for every odd d>=3, the last-coordinate decrement reaches
the proved X_(d-1)(6,0)=1 and final deletion reaches S6=0. Thus the stated
lower bound G(X_d(6,0))>=2 is valid; no exact odd-spike value follows.

The named V6 instance falls inside the now-proved even V family. The
accepted B6 conditional supplement then yields B6>=3. This is a downstream
consequence of the narrow helper proof, not an input to it. It settles
one of the older direct-D3 no-one conditions; the other five remain open.
General Q exclusion, exact Q=3 and the staircase conclusion remain open.

## Findings and publication boundary

- **P0:** none found. No asserted mathematical conclusion or complete-table
  claim failed the independent checks.
- **P1:** none found. All endpoints, reply domains, duplicate operations,
  induction measures and dependency boundaries close as written.
- **P2, citation precision:** the Base's input table groups conjugation with
  Composition §§1–2, which explicitly provide the encoding and moves. The
  reverse-and-swap statement is explicitly located in Old §3.2 and Endpoint
  §1. The main draft calls the lift “Old Theorem 3.3”; its precise locator is
  Old §3.3, **Theorem 3**. Both facts and their needed domains are present in
  already-listed accepted sources; these are locator corrections, not
  mathematical gaps.

The parent has retained both original drafts unchanged and will bind the
two citation-only changes separately. Status/navigation/HANDOFF changes
are outside this mathematical execution and must be separately tied by
exact hashes and diffs. No new mathematical execution is required merely
to check such publication changes.

## Evidence files

The compact bundle is this report, `verify_even6.py`, `result.json`,
`source_manifest.json`, `execution.txt`, and `SHA256SUMS.txt`. The result
records the actual full named tables, exact affine/DFA certificates,
replies, base domains, dependency order and limited consequences. The
checksum file binds the five substantive evidence files without attempting
to hash itself.
