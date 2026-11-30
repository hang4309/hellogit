from pathlib import Path
import hashlib,json,os,shutil
ROOT=Path('/workspace/scratch/ed9e1de5dec9/q_d4_fresh_verification')
DEST=ROOT/'sealed_math'
assert not DEST.exists(),'Do not overwrite a seal.'
DEST.mkdir()
prior=json.loads((ROOT/'runs/run-005/independent_math_evidence.json').read_text())
main=json.loads((ROOT/'runs/run-010/main_math_evidence.json').read_text())
assert all(x['passed'] for x in prior['checks']) and len(prior['checks'])==1302
assert all(x['passed'] for x in main['checks']) and len(main['checks'])==1674
inputs={**prior['inputs'],**main['inputs']}
for label,item in inputs.items():
 p=Path(item['path']);data=p.read_bytes();assert hashlib.sha256(data).hexdigest()==item['sha256']
 target=DEST/'frozen_inputs'/p.name;target.parent.mkdir(exist_ok=True);target.write_bytes(data)
 item['sealed_path']=str(target.relative_to(DEST))
sources={**prior['sources'],**main['sources']}
for name in set(prior['sources'])&set(main['sources']):assert prior['sources'][name]==main['sources'][name]
manifest={'accepted_commit':'b7084d4cd0c3bdc12126109f3278a7b51a7d896c',
 'frozen_manuscripts':inputs,'accepted_sources':sources,
 'input_policy':'Only the four hash-verified current mathematical manuscripts and fixed-commit accepted source blobs. No current author scripts, author outputs/provenance, or reviewer artifacts read.'}
(DEST/'INPUT_BINDINGS.json').write_text(json.dumps(manifest,indent=2)+'\n')
(DEST/'companion_evidence.json').write_text(json.dumps(prior,indent=2)+'\n')
(DEST/'main_and_odd_evidence.json').write_text(json.dumps(main,indent=2)+'\n')
run_index=[]
for i in range(1,11):
 name=f'run-{i:03d}';src=ROOT/'runs'/name;target=DEST/'runs'/name
 shutil.copytree(src,target)
 status=json.loads((src/'status.json').read_text())
 assert hashlib.sha256((src/'executed_source.py').read_bytes()).hexdigest()==status['source_sha256']
 run_index.append({'run':name,'exit_status':status['exit_status'],'source_sha256':status['source_sha256'],
                   'source_original':status['source_original'],'stdout_bytes':(src/'stdout.txt').stat().st_size,
                   'stderr_bytes':(src/'stderr.txt').stat().st_size})
assert [(x['run'],x['exit_status']) for x in run_index if x['exit_status']] == [('run-002',1),('run-004',1)]
(DEST/'EXECUTION_INDEX.json').write_text(json.dumps(run_index,indent=2)+'\n')
shutil.copy2(ROOT/'bootstrap.json',DEST/'bootstrap.json')
shutil.copy2(Path(__file__),DEST/'seal_assembly_source.py')

report=r'''# Independent mathematical verification: original D4 support and reductions

## Judgment and exact binding

**ACCEPT for the precisely scoped mathematical statements listed below.**
There are **0 P0 findings and 0 P1 findings** in the four bound frozen
manuscripts. One P2 scope limitation is recorded: historical claims about the
authors' execution practices were not independently attested because those
scripts, outputs, and provenance were explicitly outside this verifier's input
scope. This acceptance concerns the mathematics and this verifier's own
preserved computations.

This was a fresh-context **Verifier** pass, separate from both authors and
mathematical reviewers. No current author scripts, output, provenance, or
reviewer files were read. The accepted source commit was fixed at
`b7084d4cd0c3bdc12126109f3278a7b51a7d896c` throughout. Input hashes were checked
before manuscript contents were processed. Exact accepted source bytes were
obtained with `git show` at that commit and checked against the manuscripts'
declared SHA-256 values. This report is a combined judgment, not a claim that
one manuscript proves the others without their stated dependencies.

| Frozen manuscript | SHA-256 |
|---|---|
| CRIM4_Q_D4_TERMINAL_SUPPORTS.md | `77f95920555b5e28e3b6d96ff79df5062a8610664595d820c680720df5aca7df` |
| CRIM4_Q_D4_GAP_S_SUPPORT.md | `d07d2a06fa4c053b164677d5bb51c3ca5d9579a18d6ac504b446891f5f8b063c` |
| CRIM4_Q_ORIGINAL_D4_REDUCTION.md | `c0890f4f98208aaee82b2afd04bd9435401bd747928b0ea0aa153c17d5e7ed75` |
| CRIM4_Q_D4_ODD_GAP_REPLIES.md | `c59dc979f2eacfa1289d9c85786c37f0844f07bf2729b9bf4cb72930f754f51b` |

`INPUT_BINDINGS.json` lists the source hashes and copied manuscript paths.
`SHA256SUMS.txt` seals every file in this mathematical archive except the
checksum file itself. No mathematical statement is promoted beyond these
exact inputs or the explicit acceptance below.

## Independent method and measured results

The verifier wrote a new affine one-step engine from the composition move
definition. Coordinates are exact expressions a*p+b. It generates every
positive decrement, every adjacent merge, and final deletion, removing only
identically leading zero coordinates. All named theorem tables were rebuilt
before their printed rows and local labels were compared. Internal and final
zeros were retained. The specific replies were then performed literally on
their displayed children, with theorem-shape, parity, and lower-bound checks.

For every pair of different rows, the verifier solved **all coordinate
equations**, first requiring equal lengths. Constant contradictions,
incompatible rational roots, or a single candidate outside the integer,
parity, or lower-bound domain discharge the pair. This is not a test of selected
parameters. In particular T56 M56 versus M67 has the exact candidate d=0,
which fails both the odd condition and d>=3.

The fixed DFA source was never imported or executed. The only extracted data
were AST literals `TRANSITIONS` and the literal set argument of `ACCEPTING`.
For each variable word u E^(p+b) v, the verifier independently computed u, v,
the finite seed q and r at the domain minimum m, and **delta(r,EE)=r**. Since
p=m+2h with h>=0, this proves each state over its entire stated domain. Fixed
drop words were evaluated directly. Accepting states were used only for value
zero; rejecting states supplied no positive value.

| Manuscript / family | Raw operations | Distinct rows | P rows | N rows | Full affine pair comparisons |
|---|---:|---:|---:|---:|---:|
| Terminal V2 | 10 | 8 | 7 | 1 | 28 |
| Terminal F2 | 10 | 8 | 8 | 0 | 28 |
| Terminal T2 | 15 | 12 | 11 | 1 | 66 |
| Terminal T56 | 14 | 12 | 9 | 3 | 66 |
| Gap S, even c>=2 | 8 | 6 | 1 | 5 | 15 |
| Gap B, odd d>=3 | 12 | 10 | 2 | 8 | 45 |
| Main R | 15 | 14 | 8 | 6 | 91 |
| Main E, even c>=2 | 8 | 6 | 6 | 0 | 15 |
| Main Y | 9 | 8 | 5 | 3 | 28 |
| Main L, even c>=4 | 8 | 6 | 1 | 5 | 15 |
| Main A | 13 | 12 | 4 | 8 | 66 |
| Main H | 17 | 16 | 6 | 10 | 120 |
| Odd supplement J | 7 | 6 | 1 | 5 | 15 |
| Odd supplement W | 9 | 6 | 1 | 5 | 15 |
| **Sum of theorem-table inventories** | **155** | **130** | **70** | **60** | **613** |

The 130 figure counts table rows; it does not claim 130 globally different
positions across all families. Additional explicitly named exploratory
inventories were checked only as one-step bookkeeping, with no positive-value
promotion. In particular terminal T5 has four N rows, as stated. EX and K were
recorded on even c>=2 solely as symbolic inventories; the manuscripts do not
specify the historical exploration domain. The L P/N profile was also checked
at c=2 and c=4 to verify the stated EE relation, while its positive theorem
remains restricted to c>=4.

The companion pass completed **1,302 recorded assertions** in run-005. The
main and odd-supplement pass completed **1,674 recorded assertions** in run-010.
These are assertion counts, not a statistical success rate or independent
test-case denominator. Detailed observed tuples, equations, states, source
clauses, replies, and logical cases are in the two evidence JSON files.

## Accepted terminal-support mathematics

For every odd d>=3, the following four exact values are accepted:

- G(1,0,2,d,1,0)=1.
- G(3,0,2,d,1,0)=1.
- G(1,0,1,0,1,1,d,1,0)=1.
- G(1,1,1,0,2,d,1,0)=1.

All five non-P theorem-table rows have the printed single legal move to an
independently accepted or earlier proved value-one target. The other 35 rows
are P. Complete mex-one obligations therefore hold. The only positive old
lift is Old Theorem 3 with suffix (d,1,0) and one of the literal prefixes
(1,1) or (1,1,1,1). Their words are ENEN and ENENENEN, their top-to-bottom
rows and left-to-right columns are respectively (2,1) and (4,3,2,1), and every
odd-indexed entry is even. This geometry was recomputed from increments.

The local H D2 and M56 children really do reach T2 and T56 by decrementing
their final 1. These two H-row exclusions of value one are accepted. They
do not by themselves assign H a value or close original D4's exclusion of two.

## Accepted gap support and actual induction base

The accepted result is G(S_c)=1 for S_c=(1,0,0,2,c), all even c>=0.
The actual base is **(1,0,0,2,0)**, from the accepted fixed source; it is not
the drop tuple (1,0,0,2). The latter is a hook of value 3. At even c>=2,
the only induction call is from the D5 child through a further legal D5 to
S_(c-2). Its target is even and nonnegative and its rank c/2 falls by one.
At c=2 the literal target retains the final zero and equals S0.

The remaining rows use the accepted exact H_even=2, Y_even=1, and hook=3
contracts within their actual positive domains, plus a uniform P child.
No value at an unproved odd S parameter is used. The literal Z M56 edge to
S_(d+1), with even d+1>=4, proves Z_d=(1,0,0,2,d,1) is not one.

The ten-child B table is complete. With its two P rows and its three other
completed exclusions of one, its frozen five-condition iff is valid. The
source value K_d=(1,d,1)=1 and the odd H_(d+2)=1 reply were checked at their
actual parameters, with leading-zero normalization and local move indices.

## Accepted main manuscript

The three new exact positive families are:

- E_c=(2,0,2,c,0)=1 for every even c>=2. All six children are P, including
  the c=2 boundary with a central predecessor parameter 1.
- Y_d=(2,0,2,d,1)=1 for every odd d>=3. Its three N rows have literal replies
  to accepted OldB, the newly proved E_(d-1), and accepted Old22. At d=3 it
  uses E2, already covered by the exact all-P proof.
- L_c=(2,0,0,c,1)=1 for every even c>=4. Its zero drop and five exclusions
  of one use their true old values. In particular its central predecessor
  has old value 2 at odd c-1>=3; it is not P. The bound c>=4 is essential to
  the source call and is preserved.

The literal X M45 reply to L_(d+1) proves X_d=(2,0,0,1,d,1) is not one.
The separate Ezero first-decrement reply proves (2,0,0,c,0) is not one for
even c>=2. Neither exclusion is an exact-value assertion.

All imported supports were matched to exact accepted tuples and domains,
including the D8 family-B support at d=3, the specific P1 prefix theorem,
EvenV at d+1>=4, and FiveEven at d+1>=4. No theorem restricted to even c>=4
is used at c=2. For the H D3 terminal target, the exact prefix
(1,1,0,0,1,1) has word ENENNNENEN, rows (4,3,2,2,2,1), and columns
(6,5,2,1). These independently computed lists satisfy OAE. Only the exact
Old suffix (d,1,0), with n=1, is lifted.

### R: the complete conditional mex-two statement

The complete R table supplies eight zeros. A and T have actual SG-2 replies
to the accepted short B2 family, so **they avoid two and may still equal one**.
I has an accepted SG-1 reply and therefore avoids one. Thus the accepted iff is

G(R_d)=2 iff C_d,M_d,I_d,E_d all avoid 2 **and** at least one of
A_d,C_d,M_d,E_d,T_d equals 1.

The verifier checked this over all 216 admissible abstract memberships
{one,two,higher}, with A/T restricted to {one,higher} and I to {two,higher}.
These are finite propositional cases, not evaluated game positions. Both A
alone and T alone occur as valid one-witness cases. A case with every row
higher satisfies the four no-two conditions and fails the witness condition.
This independently rejects the two potentially damaging logical shortcuts.

H's final deletion is literally R. A future proof R=2 would therefore imply
H!=2. No converse, R value, or discharged original-D4 route is accepted here.

### A and H: exact conditional statements

The complete A table gives

G(A_d)=1 iff G(Bgap_d)!=1 and G(Cgap_d)!=1.

Its four P rows, five actual SG-1 replies, and exact SG-2 drop account for
every other child. Cgap's M12 child X is not one; its M34 child has exact
value two. The latter proves only Cgap!=2. Neither edge solves the missing
no-one obligation. If Bgap were one, A would have options 0,1,2 and hence
would be at least three; no such value of Bgap is proved.

The complete H table has six P rows, seven completed non-P exclusions of
one, and exactly the three unresolved rows S_d,O_d,R_d. Thus

G(H_d)=1 iff G(S_d)!=1, G(O_d)!=1, and G(R_d)!=1.

The endpoint moves S->A by drop and R->A by D1 are literal. Their useful
value-one reply interpretation remains conditional on A=1. O's terminal
candidate is the unproved T5 family; it was not silently promoted.

The two main-section U4/U5 replies are literal one-step moves to accepted
ThreeOdd and H_(d+2), so the frozen main B three-condition iff and its nested
A statement are accepted as an earlier valid stage.

## Accepted final odd supplement and latest breakpoint

For every odd d>=3, G(J_d)=1 for J_d=(1,0,2,d) and G(W_d)=1 for
W_d=(1,0,0,2,d,0). Each complete six-child table has one P row and five N
rows. J uses exact old values 2 or 3 and one literal move to even Y_(d-1)=1.
W uses J, accepted odd H, even S_(d-1), and the accepted odd rectangle value
3. All eight displayed reply identities were independently checked.

At d=3 the even calls are to parameter 2, inside the proved S domain. There
is no call to J1, no assumed odd S value, and no use of an even-c>=4 theorem
at parameter 2. The U3 M45 reply is exactly W. Together with the repeated
independent old U4/U5 replies, it proves that all three rows avoid one.

Write

U1(d)=(1,0,0,1,0,d,1),
U2(d)=(1,0,0,1,1,d-1,1),
Bgap_d=(1,0,0,1,1,d,1).

The latest accepted residual theorem is

**G(Bgap_d)=1 iff G(U1(d))!=1 and G(U2(d))!=1.**

Equivalently, Bgap avoids one iff at least one of U1,U2 equals one. Both
directions and the compatibility with the earlier five- and three-condition
iff stages were checked as finite Boolean identities. Combining with the
accepted A iff gives A=1 iff Cgap avoids one and at least one of U1,U2 equals
one. No side of these alternatives has been proved.

## Dependencies, refused promotions, and severity

The positive dependencies are acyclic. Terminal supports use only accepted
Old suffix contracts and their shorter supports. S uses accepted values and
its sole rank-decreasing even induction. Main E precedes Y; L is independent
of A/H/R and then excludes X from one. J uses only accepted old inputs; W
uses J and the independently verified S theorem; W then excludes U3 from
one. No later B, A, H, R, parent, or staircase value feeds any proof.

**P0: 0. P1: 0. P2: one explicit input-scope limitation**, the historical
author-execution attestation excluded above. The following promotions are
expressly refused by this judgment:

- Any unconditional value or no-one conclusion for Bgap, A, H, or R.
- R=2 or closure of the original D4 no-two obligation.
- Any original-parent SG value, general Q result, or staircase formula.
- L=1 at c=2, any even-B result, or positive values for exploratory families.
- Claims that a rejecting DFA state determines a positive nimber, or that an
  SG-2 reply excludes the value one.

The accepted original-parent open set remains D3,D4,D5,M23,M45 for odd d>=5.
At d=3, original D7 remains open as well. The present mathematics does not
remove any of those obligations.

## Complete execution record and seal boundary

Mathematical/read executions run-001 through run-010 are copied in full,
including the exact executed source, runner source, stdout, stderr, status,
and generated evidence where present. The two genuine preliminary failures
are retained, without replacement or deletion:

1. **run-002, exit 1:** a verifier read helper initially applied ast.literal_eval
   directly to ACCEPTING's frozenset constructor AST. The succeeding parser
   extracts only its literal set argument after a strict constructor-shape
   check. No repository Python was executed.
2. **run-004, exit 1:** the verifier's Markdown operation parser split the
   prose-bearing B D1 cell at its comma, then encountered a non-operation
   fragment. The next version extracts only explicit D/M/drop labels. The
   failed source and its traceback remain archived. This did not change any
   manuscript or expected mathematical output.

The successful mathematical runs are run-005 and run-010. Their source
SHA-256 values are respectively
`23729e142a55ef805a1fc86cff334db50455e769469d60a81eeb0f1bcb3f4cd2`
and
`7a738577481b31692ce8861de4e5154b86cccd9d7b1ef27187aedfc3dee9b6eb`.
All reads and computations used new scripts. There was no SG evaluator,
SG recursion, game-tree expansion, parameter sample/sweep, old-program,
test, certificate or CI execution. The only finite loops relevant to values
were logical membership cases and bounded DFA words proving EE identities.

`seal_assembly_source.py` records the packaging of the mathematical archive.
Its execution receipt and later seal/publication checks are preserved outside
this immutable math archive because they occur after the mathematical runs.
They do not reopen or extend this mathematical judgment. Any publication
comparison must separately bind bytes and permitted scope-only edits to
these four frozen inputs; it must not introduce new mathematics under this
seal.
'''
(DEST/'INDEPENDENT_MATHEMATICAL_VERDICT.md').write_text(report)
files=sorted(p for p in DEST.rglob('*') if p.is_file())
hashes={str(p.relative_to(DEST)):hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
checksum=''.join(d+'  '+p+'\n' for p,d in hashes.items())
(DEST/'SHA256SUMS.txt').write_text(checksum)
for path,digest in hashes.items():assert hashlib.sha256((DEST/path).read_bytes()).hexdigest()==digest
for p in DEST.rglob('*'):
 os.chmod(p,0o555 if p.is_dir() else 0o444)
os.chmod(DEST,0o555)
print('SEALED_MATHEMATICAL_FILES',len(hashes))
print('VERDICT_SHA256',hashlib.sha256((DEST/'INDEPENDENT_MATHEMATICAL_VERDICT.md').read_bytes()).hexdigest())
print('MANIFEST_SHA256',hashlib.sha256((DEST/'SHA256SUMS.txt').read_bytes()).hexdigest())
print('INPUT_BINDINGS_SHA256',hashlib.sha256((DEST/'INPUT_BINDINGS.json').read_bytes()).hexdigest())
print('SEALED_PATH',str(DEST))
