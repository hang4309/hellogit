# O-M67 continuation: independent fixed-source contract review

## Scope and role

This is a preliminary independent source-contract inspection at
`40ef6b9aef3663d4e1efbb1dd70541d7291ef0de`.
It does not grade a new manuscript, propose a repair, or author a new
proof. No new author draft or checker has been read. The intended active
source is V(c)=(1,1,1,0,0,c,1,1), even c>=4, but no new claim
about it is accepted by this preliminary note.

The repository HEAD was observed to equal the pinned commit. Six relevant
fixed files were read through `git show <pin>:<path>` and compared with
working bytes; all were equal. Their exact identities and selected source
excerpts are in `fixed_source_identity.json` and
`fixed_source_excerpts.json`.

No source-contract defect was found. The restrictions below are material
and must be checked against any eventual frozen proof.

## Exact contracts

| Contract | Exact accepted statement | Domain boundary |
|---|---|---|
| Four Part I.7, C-prefix F | C=(1,1,0,0); G(C meld F_{c,1}(q))=2 | Even c>=4 and q>=0. Literal tuple `(1,1,0,0,c,1^q,0,1)`. No c=2 extension. |
| Four Part I.7, other restricted branch | G(C meld F_{d,2}(q))=2 | Odd d>=5, q>=0. This does not supply odd d=3. |
| Prior A3 even | G(1,0,0,0,c,1,0)=2 | Every even c>=2, including the actual c=2 boundary. Prior O-D6 first-decrement note Section 4, (11). |
| Prior T odd | G(1,1,0,0,0,d,1,0)=2 | Odd d>=3 only. Prior O-D6 first-decrement note Section 6, (12). No even-parameter T value is imported. |
| F3 | G(1,0,0,0,t,1)=2 for odd t and 1 for even t | All positive t, with actual F3(1)=2. U1 obstruction Section 4, (4). |
| F4 | G(1,0,0,0,0,t,1)=1 for odd t and 2 for even t | All positive t, with actual F4(1)=1. U1 obstruction Section 4, (5). |
| OAE Theorem 3 | G(mu meld (d,1^n,0))=1 for OAE mu | Odd d>=3 and odd n>=1. Applies to precisely this suffix, not arbitrary positive nimbers or arbitrary suffixes. |

The exact C-prefix F theorem is stated via its two restricted domains
in Four Part I's introduction and Section 7. Its proof uses the earlier
bare/S/D families and the C-prefix row/rectangle statements of Section 6,
then the q-1 induction. It does not assume the still-open S4-prefix F
theorem. The prefix C is fixed; its OAE property does not authorize a
general positive-value preservation rule.

The old A3 proof handles c=2 through its own exponent-one DFA seed and
uses F2(c)=2 on the positive-even domain. The old T odd proof has two
exact OAE suffix witnesses and replies to B(d), A3(d-1), R3(d+1),
and F3(d) within their stated ranges. It does not establish T at an
even parameter. The first-decrement source remains byte-identical to
its previously reviewed frozen manuscript, SHA-256
`c7e6df9c3f4b0cd2e80b2ffaea771cc7c443b62d37c3ff83205c4b7b66237055`.

## OAE definition and use boundary

OAE means every odd-indexed row length and every odd-indexed column
height is even, counting rows from the top and columns from the left.
For an eventual application, the literal prefix must be checked against
that definition or a valid sufficient theorem. A tile decomposition must
not be treated as an unproved converse. Meld is boundary-word
concatenation, which must match the actual target tuple.

Old Theorem 3 includes the empty OAE prefix but retains its odd spike,
odd positive tail-one count, and final-zero suffix conditions. Even
spike c is not itself a permitted direct parameter of this old theorem.

## Preliminary severity

- **P0: none found in the named fixed contracts.**
- **P1: none found in their source domains or dependency statements.**
- **P2: preserve the exact restrictions above.** A new frozen manuscript
  must still supply its complete successor lists, collision equations,
  DFA identities, actual replies and complete mex; this note certifies
  none of those unreceived claims.

No SG evaluator, recursive game tree, numeric parameter sweep, old
mathematical checker/certificate, or CI was run. Only fixed-source reads,
byte comparisons, hashing and excerpt extraction were executed.
