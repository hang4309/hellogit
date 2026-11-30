from pathlib import Path
import hashlib,json,shutil
W=Path('/workspace/scratch/e844b1884790');R=Path('/workspace/scratch/ed9e1de5dec9/open-math-research');A=R/'audit/crim4_q_d4_o_and_routes'
for dn,target,rn,rh,mn,mh in [
('q30_o_two_review','reviewer/o_two','REPORT_O_TWO.md','d3d41ce63162a45890936ba4d37f5f3538c45b79e44e0953189d1f23c822a4fc','SHA256SUMS.txt','67278e8628d73ac26d7f33e005fd7185dd80d51cd9c9f8a9667d21f246b1f9b9'),
('q30_o_two_fresh_verify','verifier_o_two','O2_VERIFIER_REPORT.md','e068b7a18079dae0b1ff94e00e8325beabd13e1aae7abd8ba55db074837550d0','O2_EVIDENCE_SHA256SUMS.txt','a2fb2c6b4dce4991e4c64aab234f085d5e7fb7a266d9236540da1f992b2073f3')]:
 p=W/dn;sha=lambda q:hashlib.sha256(q.read_bytes()).hexdigest();assert sha(p/rn)==rh and sha(p/mn)==mh
 for line in (p/mn).read_text().splitlines():
  h,f=line.split(maxsplit=1);assert sha(p/f.lstrip('*'))==h,f
 shutil.copytree(p,A/target,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
p=R/'research/CRIM4_Q_D4_O_TWO_REDUCTION.md';s=p.read_text();m='**Fixed repository input:**';body=s[s.index(m):]
assert hashlib.sha256(body.encode()).hexdigest()=='5382d685e24df57e078652e3cf97ae5a5827aa617f3e2c652bac5804c744a048'
header='**Status:** revision 1 independently reviewed and independently verified for O>=2, the actual O1=2 base, the precise pointwise/global residual equivalences, and the fixed K1!=2 obstruction. O=2 at any odd d>=3 and original D4 remain unproved. See the [review record](../audit/CRIM4_Q_D4_O_AND_ROUTES_REVIEW.md) and [current Q Section 30](CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#30-o-has-a-proved-one-valued-reply-the-reported-false-routes-are-retired-1-december-2026). Earlier draft 09704 and all real runs are retained as author history; exploratory B/W/K inventories are outside independent mathematical acceptance. The frozen mathematical body below is preserved.'
p.write_text(s.split('\n',1)[0]+'\n\n'+header+'\n\n'+body)
p=A/'FRONTIER_ASSEMBLY_SCOPE.json';d=json.loads(p.read_text())
for x in d['new_bindings']:
 x['status_at_initial_assembly']=x.pop('published_status')
 x['final_status']='accepted exact conditional scope after separate Reviewer and fresh Verifier; no target equality established'
p.write_text(json.dumps(d,indent=2)+'\n')
p=R/'audit/CRIM4_Q_D4_O_AND_ROUTES_REVIEW.md';s=p.read_text()
s=s.replace('Each frozen target was hash-matched before its independent reading.\nThe new research copies replace only the author-status header;\nevery byte from `**Fixed accepted input:**` onward is preserved.','Each frozen target was hash-matched before its independent reading.\nThe new research copies replace only the author-status header;\nevery byte from its fixed-input marker onward is preserved. Four\nnotes use `**Fixed accepted input:**`; the O value-two note uses\n`**Fixed repository input:**`.')
needle='| S endpoint reduction | `b2761e65787497dd3c0c58d7995338abe0670c71c07603dee1ccb2622c86a2e5` | [S](../research/CRIM4_Q_D4_SEND_CONDITIONAL_REDUCTION.md) |'
s=s.replace(needle,needle+'\n| I value-two residual | `0073c2bfdf848d87b86acd8457d68aea7e986896b5a0dafd3dff3a3546402fd9` | [I residual](../research/CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md) |\n| O value-two residual, revision 1 | `7d143218eb5c3f2fd56990aa2af5cfcb38b758885d70f39b3345204433831ebe` | [O residual](../research/CRIM4_Q_D4_O_TWO_REDUCTION.md) |',1)
s=s.replace('Each role sealed O first, then R, then S.','Each role sealed O first, then R, then S, then I, then the O\nvalue-two residual.')
needle='| Verifier, S | [S_VERIFIER_REPORT](crim4_q_d4_o_and_routes/verifier/s_logic/S_VERIFIER_REPORT.md) | `c9bd2a5be3a7ac2209b17cbd764698e9e5045481c06e7ab83d4f9541c4752d9c` |'
more='''
| Reviewer, I residual | [REPORT_I_TWO](crim4_q_d4_o_and_routes/reviewer/i_two/REPORT_I_TWO.md) | `20e85bdd6377e7b8d9e8c0dc9955d88521ded462bfa9793facf8c410a98589df` |
| Verifier, I residual | [I_VERIFIER_REPORT](crim4_q_d4_o_and_routes/verifier_i_two/I_VERIFIER_REPORT.md) | `46d1c50b755d10783eb6fb3c3d7d61aa3b1bdb6582b793f029c74b48fd461af7` |
| Reviewer, O residual revision 1 | [REPORT_O_TWO](crim4_q_d4_o_and_routes/reviewer/o_two/REPORT_O_TWO.md) | `d3d41ce63162a45890936ba4d37f5f3538c45b79e44e0953189d1f23c822a4fc` |
| Verifier, O residual revision 1 | [O2_VERIFIER_REPORT](crim4_q_d4_o_and_routes/verifier_o_two/O2_VERIFIER_REPORT.md) | `e068b7a18079dae0b1ff94e00e8325beabd13e1aae7abd8ba55db074837550d0` |'''
assert needle in s;s=s.replace(needle,needle+more,1);s=s.replace('All six accept their exact mathematical scopes','All ten accept their exact mathematical scopes',1)
s=s.replace('All three author directories retain their real sources and run','All five author directories retain their real sources and run',1)
s=s.replace('Neither was a suppressed mathematical test failure.','The absent repository AGENTS.md lookup is likewise a navigation\noutcome, not a mathematical input. Root observations are separately\nrecorded without claiming exact execution captures. None was a\nsuppressed mathematical test failure.\n\nThe O-residual Reviewer had a separate invalid-rg-pattern navigation\nerror, retained in its NAVIGATION_FAILURE.json. The following sed\nsucceeded, so the shell exit was 0; the rg subcommand exit was not\nseparately captured. That search is not labeled successful and no\nexit code is invented. The correct source contract was subsequently\nread at its fixed location. The new mathematical check itself ran\nonce with actual exit 0.',1)
s=s.replace('The latest authorized\nincremental repository-notification check was 2026-12-01 00:07:11\nUTC+8, from the prior 2026-11-30 23:07:38 checkpoint: zero new\nmatching emails and no next page. The public issue check separately\nfound the two new Q issues and no new comments.','At 2026-12-01 00:07:11 UTC+8 the incremental mail check found\nzero new matching emails and no next page; the separate public\nissue check found the two new Q issues. A final refresh at\n00:35:06 UTC+8, relative to 00:07:11, again found zero new mail,\nno next page, and no new or updated Q issue/comment. PR #5 remained\nOpen/Draft/unmerged; research head and main matched the stated refs.',1)
s=s.replace('See the sanitized [EXTERNAL_STATUS.json](crim4_q_d4_o_and_routes/EXTERNAL_STATUS.json).','See sanitized [initial status](crim4_q_d4_o_and_routes/EXTERNAL_STATUS.json)\nand [final status](crim4_q_d4_o_and_routes/FINAL_EXTERNAL_STATUS.json).',1)
s+=r'''

## 8. Bounded investigations preserve the next real obstacles

### Five-left I: three rows and a separate endpoint

The new I note uses I_d=(1^5,d,1), expands fourteen operations
with fourteen distinct children, and proves I>=2 from its actual
zero D1 and accepted one-valued D7 child. Independent checks cover
91 affine pairs, fourteen DFA identities, four single replies to
old value-two targets, and three conditional incoming L/R edges.

For odd d>=5 exactly D2, M12 and M34 retain no-two conditions,
with tuples U=(1,0,1,1,1,d,1), V=(2,1,1,1,d,1) and
W=(1,1,2,1,d,1). At d=3 the actual D6 tuple (1^5,2,1)
remains an additional condition. The even five-left theorem only
covers c>=4 and cannot remove c=2. This fixed tuple is not S7;
the cited standalone S7!=1 statement does not settle it.

Consequently the three-condition equivalence on odd d>=5 and the
four-condition equivalence at d=3 are accepted, but I=2 is not.
A future I=2 theorem would give L^{M45}!=2 via D4 and R!=2 via
M34/M45. No unconditional L/R refutation or exact R value is
claimed from the lower bound I>=2.

### O: ten pointwise conditions and nine universal conditions

The new O residual uses the already accepted terminal theorem.
Its sixteen operations give fourteen rows; only M34=M45=M56
coincide. Its two zero rows and T^O=1 give O>=2. The common
zero-merge child is named J^O=(1,1,1,0,1,d,1,1), distinct from
five-left I. Its actual M34 reply reaches X_d(4,2)=2, including d=3.
Each role independently rebuilt the table, 91 affine pairs, all
fourteen DFA identities and the stated literal edges.

The actual base is O1=(1,1,1,0,0,1,1,1,1), conjugate to the
accepted X3(4,2)=2. The central child C_d=(1,1,1,0,0,1,d-1,1,1)
can decrement to O_(d-2). Thus C3!=2 is unconditional. For a
larger isolated d, excluding C_d from two still requires the
predecessor's exact value two.

The general pointwise criterion therefore has ten no-two atoms:
C plus D2,D3,D6,D8,M12,M23,M67,M78,M89. At d=3 only the latter
nine remain. A strictly decreasing induction from O1 proves the
exact equivalence of the universal O=2 statement with those nine
noncentral exclusions holding for every odd d>=3. It proves
neither side, and does not replace the pointwise central atom
with a conclusion at an arbitrary larger d.

The shorter K=(1,1,1,0,0,1,d) has a different base. Its K1 is
conjugate to (1,1,3,1,1), whose M45 reaches the old value-two
(1,1,3,2). Thus K1!=2. This obstructs that proposed starting
point, not a hypothetical K=2 theorem restricted to odd d>=3.
Two displayed K candidate edges remain conditional.

Only revision 1, frozen at 7d1432..., was sent to either independent
role. The earlier author draft at 09704... and its actual seal run
remain in the author archive. Revision 1 qualifies J^O, clarifies
the d=3 count and scopes the unpromoted B/W/K explorations; it
reruns no mathematics. Those exploratory inventories and their
counts are not certified by either independent verdict. The fixed
K1 conjugation and one-edge obstruction are separately checked
mathematics, not consequences of an ungraded inventory.
'''
p.write_text(s)
for fn in ['ROOT_ADMIN_OBSERVATIONS.json','finalize_math_archives.py']:
 shutil.copy2(W/'q30_integration'/fn,A/'assembly'/fn)
print({'math_objects_with_two_sealed_verdicts':5,'o_published_header_updated':True,'review_directories_copied':2,'audit_document_bytes':p.stat().st_size})
