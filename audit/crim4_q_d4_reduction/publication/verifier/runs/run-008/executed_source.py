"""New publication-only verifier: hashes, byte boundaries, archives and scope.

No mathematical checker, theorem helper, game evaluator or repository code is
executed. The only subprocesses are read-only git metadata/blob commands.
"""
from pathlib import Path
from urllib.parse import urlsplit,unquote
import atexit,hashlib,json,re,subprocess
ROOT=Path('/workspace/scratch/ed9e1de5dec9/q_d4_fresh_verification');BASE=ROOT.parent
REPO=BASE/'open-math-research';WORK=ROOT/'publication_work'
HEAD='b7084d4cd0c3bdc12126109f3278a7b51a7d896c'
CORE_REL='audit/crim4_q_d4_reduction/publication_core_manifest.json'
CORE_SHA='cd5debae91965ee486f6aef571bb33fc978e60192731b48f262246f7701a979b'
AUD=REPO/'audit/crim4_q_d4_reduction'
evidence={'phase':'publication only; no mathematical rerun','checks':[],'core':{},'preserved':{},
 'proofs':[],'archives':[],'history':{},'current_regions':{},'links':[],'findings':[]}
atexit.register(lambda:(WORK/'publication_evidence.json').write_text(json.dumps(evidence,indent=2,ensure_ascii=False)+'\n'))
def sha(b):return hashlib.sha256(b).hexdigest()
def check(name,ok,observed=None):
 evidence['checks'].append({'name':name,'passed':bool(ok),'observed':observed})
 if not ok:raise AssertionError((name,observed))
def git(*args):return subprocess.check_output(['git','-C',str(REPO),*args])
def old(rel):return git('show',HEAD+':'+rel)
raw=(REPO/CORE_REL).read_bytes();check('core manifest exact hash',sha(raw)==CORE_SHA,sha(raw));core=json.loads(raw)
check('fixed accepted input',core['fixed_input']==HEAD and git('rev-parse','HEAD').decode().strip()==HEAD)
paths=[x['path'] for x in core['files']]
check('unique safe core paths',len(set(paths))==len(paths) and all(not Path(p).is_absolute() and '..' not in Path(p).parts for p in paths))
for item in core['files']:
 p=REPO/item['path'];check('core regular file '+item['path'],p.is_file() and not p.is_symlink())
 b=p.read_bytes();check('core bytes '+item['path'],len(b)==item['bytes'] and sha(b)==item['sha256'],{'bytes':len(b),'sha256':sha(b)})
check('core exact totals',len(paths)==466 and sum(x['bytes'] for x in core['files'])==core['total_bytes']==5707813)
evidence['core']={'path':CORE_REL,'sha256':CORE_SHA,'files':len(paths),'bytes':core['total_bytes'],'fixed_head':HEAD}
expected_old={'HANDOFF.md','research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md','research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md','research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md'}
check('four allowed old files',set(core['modified_existing'])==expected_old)
check('core partition complete',set(paths)==set(core['new_paths'])|expected_old and not(set(core['new_paths'])&expected_old))
baseline=set(git('ls-tree','-r','--name-only',HEAD).decode().splitlines())
check('declared new paths really new',not(set(core['new_paths'])&baseline))
diff=[line.split('\t') for line in git('diff','--name-status',HEAD).decode().splitlines()]
modified={row[-1] for row in diff if row[0]!='A'}
added={row[-1] for row in diff if row[0]=='A'}
untracked=set(git('ls-files','--others','--exclude-standard').decode().splitlines())
check('actual existing changed set',modified==expected_old and all(row[0] in ('M','A') for row in diff),diff)
actual_changes=modified|added|untracked
required=set(paths)|{CORE_REL}
allowed_supplements=core['declared_post_core_supplement_paths']
check('supplement path declaration exact',allowed_supplements==[
 'audit/crim4_q_d4_reduction/publication/reviewer/',
 'audit/crim4_q_d4_reduction/publication/verifier/',
 'audit/crim4_q_d4_reduction/publication/root/',
 'audit/crim4_q_d4_reduction/publication_acceptance.json'])
def allowed_extra(rel):return any(rel.startswith(x) if x.endswith('/') else rel==x for x in allowed_supplements)
extras=actual_changes-required
check('all core paths actually changed/new',required<=actual_changes,sorted(required-actual_changes))
check('no undeclared change',all(allowed_extra(x) for x in extras),sorted(extras))
evidence['changed_set']={'modified_existing':sorted(modified),'core_new_count':len(core['new_paths']),
 'manifest_extra':CORE_REL,'allowed_post_core_extras_present':sorted(extras),'total_paths_observed':len(actual_changes)}

sealed=ROOT/'sealed_math'
check('own math seal unchanged',sha((sealed/'SHA256SUMS.txt').read_bytes())=='36968f351040c15a33526564519744046a3154b0a395b14fe3151df3ece74665')
check('own mathematical verdict unchanged',sha((sealed/'INDEPENDENT_MATHEMATICAL_VERDICT.md').read_bytes())=='2a10bc331c5e712703bc01b83f0e202501bd8d3deebfdf389a9cc651ea8fdd54')
math_inputs=json.loads((sealed/'INPUT_BINDINGS.json').read_text())['frozen_manuscripts']
expected_frozen={Path(x['path']).name:x['sha256'] for x in math_inputs.values()}
current_regions={}
for item in core['proof_body_bindings']:
 pub=(REPO/item['path']).read_bytes();frozen=(REPO/item['frozen_path']).read_bytes();name=Path(item['path']).name
 own=(sealed/'frozen_inputs'/name).read_bytes()
 check('frozen proof exact identity '+name,sha(frozen)==item['frozen_sha256']==expected_frozen[name] and frozen==own)
 marker=item['body_marker'].encode();check('one proof body marker '+name,pub.count(marker)==frozen.count(marker)==1)
 pbody=pub[pub.index(marker):];fbody=frozen[frozen.index(marker):]
 check('proof body byte identity '+name,pbody==fbody and len(pbody)==item['body_bytes'] and sha(pbody)==item['body_sha256'])
 check('published proof whole hash '+name,sha(pub)==item['published_sha256'])
 pp=pub[:pub.index(marker)];fp=frozen[:frozen.index(marker)]
 check('proof title unchanged '+name,pp.splitlines()[0]==fp.splitlines()[0])
 check('published header scoped '+name,b'Original D4 remains open.' in pp and b'current two-condition test' in pp and b'independently reviewed for the exact support and conditional scopes' in pp)
 evidence['proofs'].append({**item,'verified_from_own_seal':True})
 current_regions[item['path']]=pp.decode()
print('PROOF_BODY_IDENTITIES',len(evidence['proofs']))

# Preserve the semantically identified old regions byte for byte. For the
# independently compared equal regions, accept the manifest's inclusion or
# exclusion of the separator newline, and record the exact bound variant.
def preserve(name,oldbytes,newbytes,declared=None):
 check('preserved bytes '+name,oldbytes==newbytes,{'bytes':len(oldbytes),'sha256':sha(oldbytes)})
 bound=oldbytes
 if declared and sha(bound)!=declared:
  variants=[('leading separator newline omitted',oldbytes[1:])]
  matches=[(label,b) for label,b in variants if oldbytes.startswith(b'\n') and sha(b)==declared]
  check('preservation manifest '+name,len(matches)==1,{'declared':declared,'observed':sha(oldbytes)})
  variant,bound=matches[0]
 else:variant='exact identified region'
 if declared:check('preservation declared digest '+name,sha(bound)==declared)
 evidence['preserved'][name]={'full_region_bytes':len(oldbytes),'full_region_sha256':sha(oldbytes),'manifest_bound_bytes':len(bound),'manifest_bound_sha256':sha(bound),'variant':variant}

hp='HANDOFF.md';hold=old(hp);hnew=(REPO/hp).read_bytes();hm=core['preservation']['handoff_tail']['marker'].encode()
check('handoff unique history marker',hold.count(hm)==hnew.count(hm)==1)
ht_old=hold[hold.index(hm):];ht_new=hnew[hnew.index(hm):]
preserve('HANDOFF historical tail',ht_old,ht_new,core['preservation']['handoff_tail']['sha256'])
check('handoff history 17004 bytes',len(ht_old)==17004==core['preservation']['handoff_tail']['bytes'])
current_regions[hp]=hnew[:hnew.index(hm)].decode()
qp='research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md';qold=old(qp);qnew=(REPO/qp).read_bytes()
qstart=b'## 1. Single-spike notation and partition form'
qoldh=b'## 28. Research hygiene';qnewh=b'## 29. Research hygiene'
qadded=b'## 28. Original D4: complete reductions and two short-gap conditions (30 November 2026)'
preserve('Q Sections 1-27',qold[qold.index(qstart):qold.index(qoldh)],qnew[qnew.index(qstart):qnew.index(qadded)],core['preservation']['q_sections_1_27_sha256'])
preserve('Q hygiene body',qold[qold.index(qoldh)+len(qoldh):],qnew[qnew.index(qnewh)+len(qnewh):],core['preservation']['q_hygiene_body_sha256'])
current_regions[qp]=qnew[:qnew.index(qstart)].decode()+'\n'+qnew[qnew.index(qadded):qnew.index(qnewh)].decode()
plan='research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md';pold=old(plan);pnew=(REPO/plan).read_bytes();pm=b'### Current Q checkpoint:'
check('plan current block unique',pold.count(pm)==pnew.count(pm)==1)
preserve('Plan before current checkpoint',pold[:pold.index(pm)],pnew[:pnew.index(pm)],core['preservation']['plan_before_current_sha256'])
current_regions[plan]=pnew[pnew.index(pm):].decode()
parent='research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md';rold=old(parent);rnew=(REPO/parent).read_bytes();rm=b'**Status:**'
check('original-parent body marker unique',rold.count(rm)==rnew.count(rm)==1)
preserve('Original-parent body',rold[rold.index(rm):],rnew[rnew.index(rm):],core['preservation']['parent_ledger_body_sha256'])
current_regions[parent]=rnew[:rnew.index(rm)].decode()
review='audit/CRIM4_Q_D4_REDUCTION_REVIEW.md';current_regions[review]=(REPO/review).read_text()
check('publication body sidecar identical',json.loads((AUD/'publication_body_binding.json').read_text())=={'fixed_input':HEAD,'proofs':core['proof_body_bindings'],'preserved':core['preservation']})
print('OLD_REGIONS_PRESERVED',list(evidence['preserved']))

# Sealed role archives: every manifest entry and all copied files are checked.
def checksum_entries(path):
 out=[]
 for line in path.read_text().splitlines():
  if not line.strip():continue
  match=re.fullmatch(r'([0-9a-f]{64})\s+\*?(.+)',line)
  check('checksum syntax '+str(path.relative_to(REPO)),bool(match),line)
  digest,rel=match.groups();target=(path.parent/rel).resolve()
  check('checksum path confinement '+rel,target.is_relative_to(path.parent.resolve()))
  check('checksum entry '+str(path.relative_to(REPO))+' '+rel,target.is_file() and sha(target.read_bytes())==digest)
  out.append(rel)
 check('checksum unique entries '+str(path.relative_to(REPO)),len(out)==len(set(out)))
 return out
gate=json.loads((AUD/'accepted_reports.json').read_text())
check('accepted reports fixed head',gate['fixed_input']==HEAD)
for role in ('reviewer','verifier'):
 spec=gate[role];dest=AUD/role;manifest=dest/spec['manifest']
 check('role manifest expected hash '+role,sha(manifest.read_bytes())==spec['manifest_sha256'])
 entries=checksum_entries(manifest)
 actual={str(p.relative_to(dest)) for p in dest.rglob('*') if p.is_file()}
 extra={spec['manifest']}
 if spec.get('manifest_hash_file'):extra.add(spec['manifest_hash_file'])
 check('role manifest full copied set '+role,actual==set(entries)|extra,{'missing':sorted(set(entries)-actual),'unmanifested':sorted(actual-set(entries)-extra)})
 check('role sealed coverage count '+role,len(entries)==core['sealed_role_file_counts'][role],{'covered_entries':len(entries),'archive_file_count':len(actual)})
 origin=BASE/spec['directory']
 for rel in actual:check('role unchanged source copy '+role+' '+rel,(dest/rel).read_bytes()==(origin/rel).read_bytes())
 evidence['archives'].append({'role':role,'manifest':str(manifest.relative_to(REPO)),'sha256':sha(manifest.read_bytes()),'covered_files':len(entries),'archive_total_files':len(actual),'exact_origin_copy':True})
 for submanifest in dest.glob('*SHA256SUMS.txt'):
  if submanifest!=manifest:checksum_entries(submanifest)
 for hashfile in dest.glob('*SHA256SUMS.sha256.txt'):
  checksum_entries(hashfile)
for report in gate['reports']:
 p=AUD/report['archive_report'];b=p.read_bytes()
 check('reported judgment byte identity '+report['label'],sha(b)==report['sha256'] and b==(BASE/report['source']).read_bytes())

role_paths={'q_d4_author':'author/main','q_d4_gap_author':'author/even_gap',
 'q_d4_terminal_author':'author/terminal','q_d4_odd_gap_author':'author/odd_gap',
 'q_m45_author':'author/m45_exploration','q_continue_audit':'source_audit'}
readbacks=json.loads((AUD/'author_seal_readback.json').read_text())
for item in readbacks:
 dest=AUD/role_paths[item['directory']];mf=dest/item['manifest'];obj=json.loads(mf.read_text());entries=obj.get('files',obj.get('artifacts'))
 check('author manifest digest '+item['directory'],sha(mf.read_bytes())==item['manifest_sha256'])
 check('author manifest count '+item['directory'],len(entries)==item['checked_files'] and sum(x['bytes'] for x in entries)==item['checked_bytes'])
 allrels={x['path'] for x in entries};check('author manifest unique '+item['directory'],len(allrels)==len(entries))
 actual={str(p.relative_to(dest)) for p in dest.rglob('*') if p.is_file()}
 check('author complete archive '+item['directory'],actual==allrels|{item['manifest']},sorted(actual-(allrels|{item['manifest']})))
 for e in entries:
  target=(dest/e['path']).resolve();check('author confined path '+e['path'],target.is_relative_to(dest.resolve()))
  b=target.read_bytes();origin=BASE/item['directory']/e['path']
  check('author immutable copy '+item['directory']+' '+e['path'],len(b)==e['bytes'] and sha(b)==e['sha256'] and b==origin.read_bytes())
 evidence['archives'].append({'role':item['directory'],'archive_path':str(dest.relative_to(REPO)),'manifest_sha256':sha(mf.read_bytes()),'covered_files':len(entries),'archive_total_files':len(actual),'bytes':sum(e['bytes'] for e in entries),'exact_origin_copy':True})
print('ALL_ROLE_ARCHIVES_BOUND',len(evidence['archives']))

# All previously failed verifier executions remain present with the actual
# nonzero payload status, source and both streams; no old checker is rerun.
vfail=[]
for directory in sorted((AUD/'verifier/runs').iterdir()):
 status=json.loads((directory/'status.json').read_text())
 check('verifier archived executed source '+directory.name,sha((directory/'executed_source.py').read_bytes())==status['source_sha256'])
 check('verifier archived streams '+directory.name,(directory/'stdout.txt').is_file() and (directory/'stderr.txt').is_file())
 if status['exit_status']:
  check('verifier real failure traceback '+directory.name,bool((directory/'stderr.txt').read_text().strip()))
  vfail.append({'run':directory.name,'exit_status':status['exit_status'],'stderr_sha256':sha((directory/'stderr.txt').read_bytes())})
check('both archived verifier failures',[(x['run'],x['exit_status']) for x in vfail]==[('run-002',1),('run-004',1)])
evidence['history']['verifier_failures']=vfail
gaproot=AUD/'author/even_gap'
print('GAP_EXECUTION_PATHS',[str(p.relative_to(gaproot)) for p in gaproot.rglob('*') if p.is_file() and any(x in p.name.lower() for x in ['exit','stderr','receipt','status','ledger'])])
gap_failures=[]
for p in gaproot.rglob('*'):
 if not p.is_file():continue
 if p.name in ('exit_code.txt','exit_status.txt'):
  content=p.read_text().strip()
  if content.isdigit() and int(content)!=0:gap_failures.append({'path':str(p.relative_to(gaproot)),'exit_status':int(content)})
 elif p.name.endswith('.json') and (p.name=='run.json' or any(x in p.name.lower() for x in ('receipt','status','ledger'))):
  obj=json.loads(p.read_text())
  def collect(value):
   if isinstance(value,dict):
    for key in ('exit_code','exit_status','returncode','exit'):
     if key in value and isinstance(value[key],int) and value[key]!=0:gap_failures.append({'path':str(p.relative_to(gaproot)),'field':key,'exit_status':value[key]})
    for sub in value.values():collect(sub)
   elif isinstance(value,list):
    for sub in value:collect(sub)
  collect(obj)
check('gap author failure retained',bool(gap_failures),gap_failures)
gap_run_history=[]
for directory in sorted(gaproot.glob('run[0-9][0-9]')):
 status=json.loads((directory/'run.json').read_text())
 snapshots=list(directory.glob('*.py'))
 check('gap exact executed source '+directory.name,len(snapshots)==1 and sha(snapshots[0].read_bytes())==status['source_sha256'])
 gap_run_history.append({'run':directory.name,'exit_code':status['exit_code'],'source_sha256':status['source_sha256']})
check('gap actual four run sequence',[x['exit_code'] for x in gap_run_history]==[0,0,1,0],gap_run_history)
evidence['history']['gap_run_history']=gap_run_history
gap_stderr=[{'path':str(p.relative_to(gaproot)),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in gaproot.rglob('*') if p.is_file() and 'stderr' in p.name and p.stat().st_size]
check('gap nonempty failure stream retained',bool(gap_stderr),gap_stderr)
evidence['history']['gap_failures']=gap_failures;evidence['history']['gap_nonempty_stderr']=gap_stderr

# Root's two assembly receipts are checked as publication provenance only.
assembly=[]
for number,expected in [(1,1),(2,0)]:
 path=BASE/'q_d4_publication'/f'assembly_run_{number:03d}';status=json.loads((path/'status.json').read_text());source=(path/'executed_source.py').read_bytes()
 check('root assembly source hash '+str(number),sha(source)==status['source_sha256'])
 check('root assembly exact exit '+str(number),status['exit_code']==expected,status)
 check('root assembly actual streams '+str(number),(path/'stdout.txt').is_file() and (path/'stderr.txt').is_file())
 text=source.decode();stderr=(path/'stderr.txt').read_text()
 if number==1:
  check('root first failure exact input path',"HERE=Path(__file__).parent" in text and 'assembly_run_001/accepted_reports.json' in stderr and 'FileNotFoundError' in stderr)
  # Failure is at gate read before the write function is even defined/called.
  check('root first failure before repository write',text.index("gate=json.loads((HERE/'accepted_reports.json').read_text())")<text.index('def write('))
 else:check('root corrected explicit path',"HERE=BASE/'q_d4_publication'" in text and not stderr)
 assembly.append({'run':path.name,'exit_code':expected,'source_sha256':sha(source),
 'files':[{ 'path':str(p.relative_to(path)),'bytes':p.stat().st_size,'sha256':sha(p.read_bytes())} for p in sorted(path.iterdir()) if p.is_file()]})
evidence['history']['root_assembly']=assembly

# Current scope text is matched to the sealed conclusion, not mathematically
# re-proved. Historical frozen wording is excluded from these current checks.
qcur=current_regions[qp];hcur=current_regions[hp];pcur=current_regions[plan];rcur=current_regions[review]
def scope_clause(name,text,clauses):
 normalized=re.sub(r'\s+',' ',text)
 for clause in clauses:check('current scope '+name+' '+clause,clause in normalized,clause)
scope_clause('Q',qcur,['Original D4 is still open','two short-gap conditions','U_1(d)=(1,0,0,1,0,d,1)','U_2(d)=(1,0,0,1,1,d-1,1)',
 'at least one of U1,U2 has value one','thirteen closed exclusions and exactly five open','twelve closed and six open',
 'A and the drop child','value-two reply does not exclude one','Even c>=4 only'])
scope_clause('HANDOFF',hcur,['D4 排二尚未闭合','五项仍开放：D3、D4、D5、M23、M45','十二项闭合、六项开放',
 '必须证明 U1、U2 中至少一项等于 1','A=1 既未证明也未否定','偶 c>=4'])
scope_clause('plan',pcur,['Original D4 remains open','at least one','G(1,0,0,1,0,d,1)\\ne1','G(1,0,0,1,1,d-1,1)\\ne1','thirteen','five','twelve','six'])
scope_clause('review',rcur,['Original D4 is not closed','at least one of those two children equals one','These are table-row counts',
 'separate accepted S0 base','14 | 155 | 130 | 613','even c>=4'])
for rel,text in current_regions.items():
 check('no current overclaim '+rel,not re.search(r'(?:D4 (?:is now|has been) closed|proved (?:G\()?Bgap\)?\s*=\s*1|all eighteen.*closed)',text,re.I))
 evidence['current_regions'][rel]={'bytes':len(text.encode()),'sha256':sha(text.encode())}

# Current relative navigation only, allowing the one explicitly declared
# future acceptance file. No preserved historical link is silently repaired.
planned=set(core['planned_current_forward_links'])
check('planned forward target exact',planned=={'audit/crim4_q_d4_reduction/publication_acceptance.json'})
def anchors(path):
 seen={};out=set()
 for line in path.read_text().splitlines():
  match=re.match(r'^#{1,6}\s+(.+?)\s*#*$',line)
  if not match:continue
  title=match.group(1).lower();title=re.sub(r'[`*_~]','',title)
  title=re.sub(r'[^\w\- ]','',title,flags=re.UNICODE).replace(' ','-')
  n=seen.get(title,0);seen[title]=n+1;out.add(title if n==0 else f'{title}-{n}')
 return out
missing=[]
for rel,text in current_regions.items():
 # Add the published body of the four new proofs too: these relative source
 # links can be tested in their actual research/ location without historical
 # archive-relative false positives.
 if rel in {x['path'] for x in core['proof_body_bindings']}:text=(REPO/rel).read_text()
 for match in re.finditer(r'\[[^\]\n]+\]\(([^\s)]+)(?:\s+"[^"]*")?\)',text):
  target=match.group(1).strip('<>');parts=urlsplit(target)
  if parts.scheme or parts.netloc:continue
  path=(REPO/rel).parent/unquote(parts.path) if parts.path else REPO/rel
  path=path.resolve();check('current link path confinement '+rel+' '+target,path.is_relative_to(REPO.resolve()))
  normalized=str(path.relative_to(REPO));future=normalized in planned
  exists=path.is_file()
  anchor_ok=not parts.fragment or (exists and unquote(parts.fragment) in anchors(path))
  ok=(exists and anchor_ok) or (future and not parts.fragment)
  rec={'source':rel,'target':target,'resolved':normalized,'exists':exists,'anchor_ok':anchor_ok,'declared_future':future,'passed':ok}
  evidence['links'].append(rec)
  if not ok:missing.append(rec)
check('all current relative links valid or declared future',not missing,missing)
evidence['historical_navigation']={'HANDOFF_tail_untouched':True,'old_Q_sections_not_reinterpreted':True,
 'known_historical_missing_targets_not_current_link_failures':True}

# Final consistency snapshot: no core file changed while this read-only pass
# inspected archives. Supplements can be appended only under the declared set.
check('core manifest unchanged at finish',sha((REPO/CORE_REL).read_bytes())==CORE_SHA)
for item in core['files']:check('final core readback '+item['path'],sha((REPO/item['path']).read_bytes())==item['sha256'])
check('math seal remained unchanged',sha((sealed/'SHA256SUMS.txt').read_bytes())=='36968f351040c15a33526564519744046a3154b0a395b14fe3151df3ece74665')
evidence['findings']=[{'severity':'P0','count':0},{'severity':'P1','count':0},
 {'severity':'P2','scope':'disclosed inherited historical links','blocking':False},
 {'severity':'P2','scope':'publication_acceptance.json and permitted supplements are declared future artifacts; this pass cannot attest their future bytes','blocking':False}]
evidence['judgment']='ACCEPT the frozen publication core and scoped summaries; future supplements must preserve all core bytes and stay within the four declared paths.'
evidence['no_math_rerun']=True;evidence['repository_modified_by_verifier']=False
print('PUBLICATION_JUDGMENT',evidence['judgment'])
print('CHECKS',len(evidence['checks']),'ALL_PASSED',all(x['passed'] for x in evidence['checks']))
print('CURRENT_LINKS',len(evidence['links']),'DECLARED_FUTURE_LINK_OCCURRENCES',sum(x['declared_future'] for x in evidence['links']))
print('VERIFIER_FAILURES_PRESERVED',vfail)
print('GAP_FAILURES_PRESERVED',gap_failures)
print('ROOT_ASSEMBLY_EXITS',[x['exit_code'] for x in assembly])
