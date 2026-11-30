from pathlib import Path
import hashlib,json,shutil,subprocess
R=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
W=Path('/workspace/scratch/e844b1884790')
D=W/'q30_integration'
A=R/'audit/crim4_q_d4_o_and_routes'
HEAD='629f24039300527772a9952a8ee9517f85623701'
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip()==HEAD
assert not subprocess.check_output(['git','status','--porcelain'],cwd=R,text=True).strip()
A.mkdir(parents=True,exist_ok=False)
def h(b):return hashlib.sha256(b).hexdigest()
def put(path,text):
 p=R/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(text)
def old(path):return subprocess.check_output(['git','show',HEAD+':'+path],cwd=R)
contracts=[('o','q30_o_author','CRIM4_Q_D4_O_TERMINAL_REPLY.md','50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206'),('r','q30_r_author','CRIM4_Q_D4_R_ONE_WITNESS_REDUCTION.md','31fc70bcdf3715d59ae6064bca540094f108018d278af239318b38541548ef48'),('s','q30_send_author','CRIM4_Q_D4_SEND_CONDITIONAL_REDUCTION.md','b2761e65787497dd3c0c58d7995338abe0670c71c07603dee1ccb2622c86a2e5')]
records=[]
qanchor='CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md#30-o-has-a-proved-one-valued-reply-the-reported-false-routes-are-retired-1-december-2026'
for tag,dn,fn,sha in contracts:
 raw=(W/dn/'frozen'/fn).read_bytes();assert h(raw)==sha
 text=raw.decode();title=text.split('\n',1)[0]
 body=text[text.index('**Fixed accepted input:**'):]
 status='**Status:** independently reviewed and independently verified for the exact stated scope. See the [separate review record](../audit/CRIM4_Q_D4_O_AND_ROUTES_REVIEW.md) and [current Q Section 30]('+qanchor+'). The frozen mathematical body below is preserved. '
 if tag=='o':status+='The terminal target has value one and O avoids one for every odd d>=3; O=2 and original D4 remain unproved.'
 else:status+='The equivalences remain conditional and do not establish any unresolved witness or original D4. External issue [#17](https://github.com/hang4309/open-math-research/issues/17) reports finite counterexamples to the universal H=1/R=2 goals; those goals are retired from current navigation. Its SG numbers were not independently recomputed here.'
 published=title+'\n\n'+status+'\n\n'+body
 put('research/'+fn,published)
 (A/'frozen').mkdir(exist_ok=True);(A/'frozen'/fn).write_bytes(raw)
 records.append({'path':'research/'+fn,'frozen_sha256':sha,'body_marker':'**Fixed accepted input:**','body_sha256':h(body.encode()),'published_sha256':h(published.encode())})
for sub,src in [('author/o','q30_o_author'),('author/r','q30_r_author'),('author/s','q30_send_author'),('reviewer/o','q30_o_review'),('reviewer/r','q30_r_review'),('reviewer/s','q30_send_review'),('verifier','q30_o_fresh_verify')]:
 shutil.copytree(W/src,A/sub,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
shutil.copytree(D/'draft',A/'integration/frozen')
shutil.copy2(D/'PUBLIC_ISSUES_16_17.json',A/'PUBLIC_ISSUES_16_17.json')
shutil.copy2(W/'q30_external_refresh/status.json',A/'EXTERNAL_STATUS.json')
shutil.copy2(D/'INTEGRATION_INPUTS.json',A/'integration/INTEGRATION_INPUTS.json')
# Root handoff: replace current entry, preserve the historical marker and every tail byte.
p='HANDOFF.md';raw=old(p);marker=b'## \xe4\xbb\xa5\xe4\xb8\x8b\xe5\xae\x8c\xe6\x95\xb4\xe4\xbf\x9d\xe7\x95\x99\xe5\x8e\x9f\xe6\x9c\x89\xe6\x80\xbb\xe4\xba\xa4\xe6\x8e\xa5\xef\xbc\x88\xe5\x8e\x86\xe5\x8f\xb2\xe5\xbf\xab\xe7\x85\xa7\xef\xbc\x89'
tail=raw[raw.index(marker):]
assert len(tail)==17004 and h(tail)=='a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45'
(R/p).write_bytes((D/'draft/HANDOFF_CURRENT.md').read_bytes()+tail)
# The prior plan outside its last current-Q subsection is byte-preserved.
p='research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md';raw=old(p);m=b'### Current Q checkpoint:';prefix=raw[:raw.index(m)]
(R/p).write_bytes(prefix+(D/'draft/PLAN_CURRENT.md').read_bytes())
# Q master: only specified current navigation, scoped L names, and the new section change.
p='research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md';s=old(p).decode();start=s.index('## 1. Single-spike notation')
head='''# CRIM Q-family: symbolic response reduction

**Current checkpoint:** [Section 30](#30-o-has-a-proved-one-valued-reply-the-reported-false-routes-are-retired-1-december-2026)
proves the exact O terminal reply and O!=1 for every odd d>=3.
R and S have sharper conditional descriptions, with the R d=3
exception preserved. Original D4 remains open. External finite
reports in #16/#17 retire the universal H=1, R=2 and L^{M45}=2
goals from the current plan; their numbers were not independently
recomputed here. Accepted conditional identities remain valid.

**Target:** prove `G(Q(a,b))=3` for `a,b>=0`, `a+b` odd, `a+b>=5`, where `Q(a,b)=(1^a,4,1^b)`.

**Status:** continue only Q. For X_d(6,2), odd d>=5, thirteen
no-two exclusions remain closed and D3,D4,D5,M23,M45 remain open;
at d=3 original D7 additionally remains open. No original-parent
obligation is removed by this update. Bgap=Cgap=1 and A>=3
remain proved. Sections 1-29 retain historical mathematics with
explicit superseding status notes and three qualified L symbols.
Accepted original M34, D6, D8, M12 and D7 within its domain are
not tasks to redo. No exact original H/R/parent or general Q value
is inferred from the new conditional reductions or external reports.

'''
s=head+s[start:]
oldpara='''The [interface reduction](CRIM4_Q_SIX_LEFT_V2_INTERFACE_REDUCTION.md)
records a possible final-deletion reply for M45, to
L_d=(1,1,1,2,1,d,1). Its complete fourteen-child table has six P rows,
one row with actual 0/1/2 witnesses, and one row with a fixed SG-2
reply. Six exclusions of 2 and a value-one witness are still required
before assigning G(L_d)=2. In particular this note does not close M45.'''
newpara='''The [interface reduction](CRIM4_Q_SIX_LEFT_V2_INTERFACE_REDUCTION.md)
records the historical terminal-deletion candidate
$L^{M45}_d=(1,1,1,2,1,d,1)$ for original M45.
**Current status (1 December 2026):** external issue
[#16](https://github.com/hang4309/open-math-research/issues/16)
reports G(L^{M45}_d)=5 at d=3,5,7,9. These finite values were not
independently recomputed here. The universal target L^{M45}=2 is
retired from current work; do not try to complete its old six
no-two conditions as a route to M45. Its complete conditional
table remains a valid historical object and does not close M45.
This L^{M45} differs from the proved L^{M12} and L^{M34} below.'''
assert oldpara in s;s=s.replace(oldpara,newpara,1)
for a,b,name in [('## 24.','## 25.','L^{M12}_d'),('## 27.','## 28.','L^{M34}_d')]:
 i=s.index(a);j=s.index(b,i);s=s[:i]+s[i:j].replace('L_d',name)+s[j:]
m='## 28. Original D4: complete reductions and two short-gap conditions (30 November 2026)\n\n'
note='''**Current status (1 December 2026):** the condition H=1 is retained
as an exact diagnostic equivalence, not a current universal target.
External [#17](https://github.com/hang4309/open-math-research/issues/17)
reports H=3 for odd d=3..13 and R=1 for odd d=3..15; these SG values
were not independently recomputed here. Both H=1 and R=2 are retired
from current navigation. Section 30 proves the previously open O
terminal target equals one; A>=3 was already proved in Section 29.
Historical unresolved wording below describes the earlier checkpoint.

'''
assert m in s;s=s.replace(m,m+note,1)
m='### 28.4 The separate R=2 route retains its one-witness condition\n\n'
s=s.replace(m,m+'**Historical conditional route, retired from current work after external #17; see Section 30.**\n\n',1)
s=s.replace('Continue only Q from these exact gaps. The actual root HANDOFF is\nupdated in the same publication; its historical tail is unchanged.','This is the historical Section 28 stopping point; current Q work is\ndirected by Section 30. The historical root-HANDOFF tail is unchanged.',1)
m='### 29.4 The alternative R=2 route has a smaller witness set\n\n'
s=s.replace(m,m+'''**Current status (1 December 2026):** the equation below remains
correct, but R=2 is retired as a universal goal. External #17 reports
R=1 for odd d=3..15; its finite SG numbers were not independently
recomputed here. Section 30 records the later exact conditional
sharpening and the direct H!=2 target.

''',1)
s=s.replace('No R equality is claimed. If established separately, R=2 would\nstill close H\'s no-two obligation by H\'s actual final deletion.','No R equality is claimed. The formal implication via H\'s final\ndeletion remains true, but R=2 is no longer an active proof route.',1)
oldnext='''Continue Q from the direct H endpoint/O/R conditions or the precise
R equivalence above, reusing the new short supports. Do not retry
A=1, Bgap!=1 or Cgap!=1 on this odd domain: each is now refuted.
The O terminal candidate (1,1,1,0,0,1,d,1,0) remains unproved.'''
newnext='''The current continuation is Section 30's direct H!=2 target.
H=1 and R=2 are retired after the external finite report #17;
their conditional equivalences remain diagnostic only. Do not retry
A=1, Bgap!=1 or Cgap!=1 on this odd domain: each is rigorously refuted.
Section 30 now proves the O terminal target
(1,1,1,0,0,1,d,1,0)=1 for every odd d>=3.'''
assert oldnext in s;s=s.replace(oldnext,newnext,1)
m='## 30. Research hygiene';assert s.count(m)==1
s=s.replace(m,(D/'draft/Q30.md').read_text()+'\n\n## 31. Research hygiene',1)
put(p,s)
# Published old mathematical bodies are frozen; only headers may change.
headers={
'research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md':('**Fixed accepted input:**',"**Status:** independently reviewed for the exact supports and conditional equivalences; the mathematical body below is frozen. Current results and scope are in [Q Section 30]("+qanchor+"). Bgap=Cgap=1 and A>=3 supersede the historical short-gap unknowns; the O terminal target now has value one. External [#17](https://github.com/hang4309/open-math-research/issues/17) reports finite counterexamples to the universal H=1 and R=2 goals, which are retired from current navigation. These SG values were not independently recomputed here. The conditional formulas remain valid diagnostic identities; original D4 remains open. See the [original review](../audit/CRIM4_Q_D4_REDUCTION_REVIEW.md) and [new review](../audit/CRIM4_Q_D4_O_AND_ROUTES_REVIEW.md)."),
'research/CRIM4_Q_SIX_LEFT_V2_INTERFACE_REDUCTION.md':('**Fixed repository input:**',"**Status:** the accepted auxiliary results and complete conditional table remain unchanged below. The local L_d means L^{M45}_d=(1,1,1,2,1,d,1), not either proved M12/M34 family. External [#16](https://github.com/hang4309/open-math-research/issues/16) reports G(L_d)=5 at d=3,5,7,9; these finite SG values were not independently recomputed here. The universal L_d=2 terminal-reply goal is retired, and its old unresolved no-two conditions are not a current work plan. Original M45 remains open. See [Q Section 30]("+qanchor+") and the [original review](../audit/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REVIEW.md). The frozen mathematical body is preserved."),
'research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md':('**Fixed accepted-source checkpoint:**',"**Current status:** this note's local L_d is L^{M12}_d=(2,1^4,d,1,1), distinct from L^{M45} and L^{M34}. The accepted [odd support](CRIM4_Q_SIX_LEFT_M12_ODD_SUPPORT.md) proves G(2,1^4,d)=1 for odd d>=3; its actual terminal reply and the frozen equivalence below give G(L^{M12}_d)=1. The older I_d=1 proposal was refuted. The [original review](../audit/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REVIEW.md) remains valid in its stated scope; the parent X_d(6,2)=2 is unproved. Frozen mathematical body preserved; current navigation is [Q Section 30]("+qanchor+")."),
'research/CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md':('**Fixed accepted input:**',"**Status:** independently reviewed and verified for the stated scope; see the [M34 review](../audit/CRIM4_Q_M34_REVIEW.md). This note's local L_d is L^{M34}_d=(1,1,2,1,1,d,1,1), distinct from L^{M12} and L^{M45}; its proved value remains one for every odd d>=3. Only this navigation header changes. The frozen mathematical body and its historical authorship wording remain preserved. Current work is [Q Section 30]("+qanchor+").")}
for path,(m,nheader) in headers.items():
 raw=old(path).decode();body=raw[raw.index(m):];title=raw.split('\n',1)[0]
 put(path,title+'\n\n'+nheader+'\n\n'+body)
 records.append({'path':path,'prior_sha256':h(raw.encode()),'body_marker':m,'preserved_body_sha256':h(body.encode())})
p='research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md';raw=old(p).decode();m='**Status:**';body=raw[raw.index(m):]
ledger='''# Q: the exact eighteen-child reduction for X_d(6,2)

**Current update:** this is the preserved original-parent ledger.
[Q Section 30]('''+qanchor+''') proves the O-terminal value one and O!=1,
and records conditional R/S reductions and external route corrections.
Original D4 remains open. The universal H=1/R=2/M45-L=2 goals are
retired following explicitly external finite reports; accepted conditional
identities remain intact. Accepted M34, D6, D8 and M12 cover every
odd d>=3, and D7 covers odd d>=5. There remain thirteen closed
exclusions and five open for odd d>=5: D3,D4,D5,M23,M45.
At d=3 original D7 additionally remains open, giving twelve closed
and six open. No original-parent obligation was removed. The original
proof body below is preserved.

'''
put(p,ledger+body)
records.append({'path':p,'body_marker':m,'preserved_body_sha256':h(body.encode())})
(A/'ASSEMBLY_SCOPE.json').write_text(json.dumps({'parent_commit':HEAD,'new_and_header_only_bodies':records,'handoff_tail_bytes':len(tail),'handoff_tail_sha256':h(tail),'plan_preserved_prefix_sha256':h(prefix),'q_master_edits':['current header','22.3 external status and L^{M45}','24 scoped L^{M12} rename','27 scoped L^{M34} rename','28 superseding status and historical navigation','29.4/29.5 route status','new Section30','research hygiene renumbered31'],'excluded_copy_patterns':['__pycache__','*.pyc']},indent=2)+'\n')
(D/'initial_assembly_result.json').write_text(json.dumps({'result':'assembled for independent integration and byte review; not yet published','new_body_bindings':len(contracts),'header_only_old_files':len(headers)+1,'audit_dir':str(A)},indent=2)+'\n')
print((D/'initial_assembly_result.json').read_text())
