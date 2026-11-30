# Independent review: actual R2 boundary and odd three-zero reply

## Verdict and dependencies

**ACCEPT. P0: none. P1: none. P2: boundary/profile counting and scope guards, already satisfied.** No proof repair was supplied.

Frozen manuscript: `CRIM4_Q_O_D8_THREE_ZERO_REPLY.md`, SHA256
`742657471d4409ef2ef7f6284030e8d9b20270d0cbbb51de87df48aa74e825bd`.

Fixed accepted source pin: `e223fab2ac62853f5fba48fcc040e4f5ea14294a`.
The sole new companion is the independently accepted even-left file with SHA256
`a9c49488915c42e3d66319e1fc3bff1be0420aa71d73347bc853daf48eb0cbb4`.
Both hashes were checked before reading their mathematical text.

The script's output explicitly states the companion dependency. That dependency is discharged by this Reviewer's separate successful `initial_supports_01` review. The combined verdict therefore accepts exactly

\[
G(2,0,0,0,2,0,1)=2,\qquad
G(3,0,0,0,d,0,1)=2\quad(d\ge3\text{ odd}).
\]

## Three actual conjugacies

The Reviewer independently generated both full canonical words, checked literal reverse-and-exchange, and separately computed the finite Ferrers transpose for each identity:

| Actual source | Source word | Actual conjugate | Conjugate word | Exact old input |
|---|---|---|---|---|
| (2,0,0,0,1,0) | EENNNNENN | (2,4,0) | EENEEEENN | Value 2, Four I.4.2, even parameter 4>=2 |
| (2,0,0,0,2) | EENNNNEEN | (1,0,4,0) | ENNEEEENN | Value 2, Four III.2, positive even parameter 4 |
| (2,0,0,0,2,0,0) | EENNNNEENNN | (3,0,4,0) | EEENNEEEENN | Value 1, Four I.4.1, even parameter 4>=2 |

None was inferred from a P/N result or from a putative extension of the new R-even theorem.

## Fixed and variable tables remain separate

| Table | Raw operations | Rows | Fixed pairs | Full-domain affine pairs | Fixed child words | EE profiles |
|---|---:|---:|---:|---:|---:|---:|
| Actual R2=(2,0,0,0,2,0,1) | 10 | 6 | 15 | 0 | 6 | 0 |
| V_d=(3,0,0,0,d,0,1), odd d>=3 | 10 | 6 | 0 | 15 | 0 | 6 |

All move groups and complete tuples were compared with the frozen text. Both tables have the zero-block group M12=M23=M34=M45 and M56=M67. There are no extra collisions. For the variable V table the sole consistent equality root for a different-row pair is d=0, outside the domain; all other pairs fail by length or coordinate contradiction.

The fixed R2 table's six full words are compared literally, with final states 5,5,5,5,5,2. These are six fixed computations, not six EE arguments. Its four exclusion replies use the actual conjugates above and the two separate accepted fixed bases: Closure 3.5 (3.1), `(1,0,0,0,2,0)=2`, and Closure 3.2, `(2,0,2,0,1)=2`. D7 is the actual conjugate S2=1 and drop is zero. All six certificates give mex 2.

For V, all six variable profiles use their actual minimum exponent, including exponent 2 for the central d-1 child. The same final-state sequence holds throughout odd d>=3 by EE fixed points, with no numerical parameter sweep.

The V central reply D1 reaches `(2,0,0,0,d-1,0,1)`. At d=3 the literal fixed target is the just-proved R2. At d>=5 the argument is even and at least 4, within the accepted companion range. There is no smaller-V premise or new induction.

The D7 child has word `EEE NNNN E^d NNN`, length d+10. Its canonical form, initial EEE, final NNN and odd length were checked algebraically, so Positive Corollary 1.1 gives exact value 1. The other value-one row uses the old Terminal Section 4 (4) theorem `(3,0,0,0,d,1)=1`, odd d>=3. The remaining replies use Kold and Wold at unchanged odd d>=3. The full six-row certificate list gives mex 2.

Nine manuscript proof/application replies were verified, together with two supplemental edges identifying the displayed E children. The two E-child applications exclude two but do not assign those children an exact value.

## Actual execution and severity notes

`commands/three_zero_01/` ran once, exit 0, empty stderr.

- UTC start: `2026-11-30T21:56:55.199686+00:00`.
- UTC finish: `2026-11-30T21:56:55.264157+00:00`.
- Script SHA256: `fd2ea321363f8491f71c65fe06c70e25396691e98206c2ee7d1a076a04abb17d`.
- Core and contracts are the same bytes used in `initial_supports_01`; exact pre-execution snapshots are retained for this run as well.

`three_zero/observations.json` contains all fixed words, all affine transition traces, all pair equations, both conjugacy computations, every reply, and the explicit endpoint split. Author code and output were not read. No forbidden computational method was used.

P2: six fixed words must not be reported as six parameterized identities; the three new fixed conjugacies must not be confused with the later supplemental check of the already-accepted O1; R2 and even R>=4 are separate premises; this manuscript alone gives no E/O equality or O-row closure.
