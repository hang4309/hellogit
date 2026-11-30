"""Independent publication byte/path/hash validator. Never runs mathematical code.

Requires a parent-supplied final manifest digest. Preparation alone is not a
verdict. All outputs go outside the repository; repository operations are read-only.
"""
from pathlib import Path, PurePosixPath
import argparse
import hashlib
import json
import re
import subprocess
import sys

REPO=Path('/workspace/scratch/ed9e1de5dec9/open-math-research')
OUT=Path('/workspace/scratch/e844b1884790/q30_publication_verify')
BASE='629f24039300527772a9952a8ee9517f85623701'
BRANCH='crim4-staircase-sg-20261129'
AUDIT='audit/crim4_q_d4_o_and_routes'
NEW_BODIES={
 'research/CRIM4_Q_D4_O_TERMINAL_REPLY.md',
 'research/CRIM4_Q_D4_R_ONE_WITNESS_REDUCTION.md',
 'research/CRIM4_Q_D4_SEND_CONDITIONAL_REDUCTION.md',
 'research/CRIM4_Q_D4_O_TWO_REDUCTION.md',
 'research/CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md',
}
OLD_BODIES={
 'research/CRIM4_Q_ORIGINAL_D4_REDUCTION.md',
 'research/CRIM4_Q_SIX_LEFT_V2_INTERFACE_REDUCTION.md',
 'research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md',
 'research/CRIM4_Q_SIX_LEFT_M34_ODD_SUPPORT.md',
 'research/CRIM4_Q_SIX_LEFT_TWO_RIGHT_REDUCTION.md',
}
ENTRY_FILES={'HANDOFF.md','research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md','research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'}
REVIEW='audit/CRIM4_Q_D4_O_AND_ROUTES_REVIEW.md'

def sha(data): return hashlib.sha256(data).hexdigest()

class Validator:
    def __init__(self,run_dir):
        self.run_dir=run_dir
        self.rows=[]
        self.commands=[]
        self.headers={}
    def check(self,name,condition,**details):
        row={'check':name,'ok':bool(condition),**details}
        self.rows.append(row)
        print(json.dumps(row,ensure_ascii=False))
        return bool(condition)
    def git(self,*args):
        command=['git',*args]
        result=subprocess.run(command,cwd=REPO,capture_output=True)
        number=len(self.commands)+1
        prefix=self.run_dir/'commands'/f'{number:02d}'
        prefix.parent.mkdir(parents=True,exist_ok=True)
        prefix.with_suffix('.stdout').write_bytes(result.stdout)
        prefix.with_suffix('.stderr').write_bytes(result.stderr)
        row={'command':command,'cwd':str(REPO),'exit':result.returncode,'stdout_sha256':sha(result.stdout),'stderr_sha256':sha(result.stderr)}
        self.commands.append(row)
        self.check(f'git command {number} exited successfully',result.returncode==0,**row)
        if result.returncode:
            raise RuntimeError('Read-only git command failed: '+str(command))
        return result.stdout
    def old(self,path): return self.git('show',BASE+':'+path)
    def read(self,path): return (REPO/path).read_bytes()
    def body(self,data,marker,label):
        token=marker.encode()
        offset=data.find(token)
        self.check('body marker present: '+label,offset>=0,marker=marker,offset=offset)
        if offset<0: raise ValueError('Missing marker: '+label)
        return data[offset:],data[:offset]
    def finish(self):
        failures=[r for r in self.rows if not r['ok']]
        result={'scope':'publication bytes/paths/hashes/manifests/status only; no mathematical re-review or execution','base':BASE,'branch':BRANCH,'checks':self.rows,'commands':self.commands,'failed_checks':len(failures)}
        (self.run_dir/'checks.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
        (self.run_dir/'header_statuses.json').write_text(json.dumps(self.headers,ensure_ascii=False,indent=2)+'\n')
        print(json.dumps({'completed_checks':len(self.rows),'failed_checks':len(failures),'mathematical_programs_executed':0},ensure_ascii=False))
        return 1 if failures else 0

def parse_manifest(v,path,digest):
    data=path.read_bytes()
    if not v.check('final manifest exact handoff digest',sha(data)==digest,actual=sha(data),expected=digest,manifest=str(path)):
        raise ValueError('Manifest handoff hash mismatch; its entries were not read.')
    (v.run_dir/'PUBLICATION_INPUT_SHA256SUMS.txt').write_bytes(data)
    entries={}
    for lineno,line in enumerate(data.decode('utf-8').splitlines(),1):
        if not line.strip(): continue
        m=re.fullmatch(r'([0-9a-f]{64}) [ *](.+)',line)
        if not m: raise ValueError(f'Non-standard manifest row {lineno}')
        expected,rel=m.groups()
        parts=PurePosixPath(rel).parts
        safe=not PurePosixPath(rel).is_absolute() and '..' not in parts and '.' not in parts and '\x00' not in rel and '\\' not in rel and not rel.startswith('.git/')
        if not v.check('manifest path safe',safe,path=rel,line=lineno): raise ValueError('Unsafe path')
        if not v.check('manifest path unique',rel not in entries,path=rel): raise ValueError('Duplicate manifest entry')
        p=REPO/rel
        exists=p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(REPO.resolve())
        v.check('manifest regular file exists',exists,path=rel)
        if not exists: continue
        actual=sha(p.read_bytes())
        v.check('manifest file hash',actual==expected,path=rel,expected=expected,actual=actual)
        entries[rel]=expected
    v.check('final manifest expected 1227 records',len(entries)==1227,actual=len(entries),expected=1227)
    return entries

def binding_and_inventory_checks(v,entries):
    binding=json.loads(v.read(AUDIT+'/PUBLICATION_BINDING.json'))
    v.check('publication binding parent and branch',binding['expected_parent_commit']==BASE and binding['research_branch']==BRANCH)
    v.check('publication binding names exactly five manuscripts',{x['path'] for x in binding['new_mathematical_objects']}==NEW_BODIES)
    for item in binding['new_mathematical_objects']:
        frozen=v.read(item['frozen_path']); current=v.read(item['path'])
        fb,_=v.body(frozen,item['body_marker'],item['frozen_path'])
        cb,_=v.body(current,item['body_marker'],item['path'])
        v.check('publication binding exact frozen/current/body tuple',sha(frozen)==item['frozen_sha256'] and sha(current)==item['published_sha256'] and fb==cb and sha(cb)==item['body_sha256'],path=item['path'],frozen_sha256=sha(frozen),published_sha256=sha(current),body_sha256=sha(cb))
    for name,digest in binding['final_current_entry_hashes'].items():
        rel=AUDIT+'/integration/frozen/'+name
        v.check('publication binding exact final fragment',sha(v.read(rel))==digest,path=rel,expected=digest)
    nested=[p for p in entries if 'SHA256SUMS' in Path(p).name]
    covered={}
    total=0
    for inventory in nested:
        parent=(REPO/inventory).parent
        lines=v.read(inventory).decode('utf-8').splitlines()
        seen=set()
        for line_number,line in enumerate(lines,1):
            if not line.strip(): continue
            match=re.fullmatch(r'([0-9a-f]{64}) [ *](.+)',line)
            if not v.check('sealed inventory row standard',bool(match),inventory=inventory,line=line_number): continue
            digest,local=match.groups()
            p=parent/local
            safe=not PurePosixPath(local).is_absolute() and '..' not in PurePosixPath(local).parts and p.resolve().is_relative_to(parent.resolve())
            if not v.check('sealed inventory local path safe and unique',safe and local not in seen,inventory=inventory,path=local): continue
            seen.add(local)
            exists=p.is_file() and not p.is_symlink()
            actual=sha(p.read_bytes()) if exists else None
            rel=str(p.relative_to(REPO))
            ok=exists and actual==digest and entries.get(rel)==digest
            v.check('sealed inventory copy entry exact and top-manifest bound',ok,inventory=inventory,path=local,expected=digest,actual=actual)
            covered.setdefault(rel,set()).add(digest)
            total+=1
    v.check('all copied inventories inspected',bool(nested),inventories=len(nested),entries=total,distinct_bound_paths=len(covered))
    # Audit report declarations are matched to exact copied reports and their
    # sealed inventories. This does not regrade their mathematical judgments.
    audit=v.read(REVIEW).decode('utf-8')
    declarations=[]
    for line in audit.splitlines():
        if not re.match(r'\|\s*(Reviewer|Verifier|Fresh Verifier)\b',line): continue
        links=re.findall(r'\]\(([^)]+)\)',line)
        hashes=re.findall(r'\b[0-9a-f]{64}\b',line)
        if not links or not hashes: continue
        p=(REPO/REVIEW).parent/links[0]
        rel=str(p.resolve().relative_to(REPO.resolve()))
        expected=hashes[0]
        declarations.append(rel)
        v.check('declared independent report exact and seal-covered',entries.get(rel)==expected and expected in covered.get(rel,set()),path=rel,declared_sha256=expected)
    v.check('five mathematics pairs plus navigation pair declared',len(declarations)==12 and len(set(declarations))==12,reports=len(declarations),unique_reports=len(set(declarations)))
    v.check('binding does not predeclare remote publication','not yet' in binding.get('remote_publication','').lower(),record=binding.get('remote_publication'))

def private_mail_artifact_checks(v,entries):
    suspicious_paths=[]; raw_message_paths=[]; address_paths=[]
    address=re.compile(rb'(?<![A-Za-z0-9._%+-])[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}(?![A-Za-z0-9.-])')
    for rel in entries:
        p=PurePosixPath(rel)
        lower=rel.lower()
        if p.suffix.lower() in {'.eml','.mbox','.pst','.msg'} or any(x in lower for x in ('gmail_profile','gmail_message','outlook_message','private_mail','mailbox_dump')):
            suspicious_paths.append(rel)
        data=v.read(rel)
        # Count only concrete mail export/profile signatures, not mentions of a
        # zero-result sanitized status check. Do not print any possible address.
        raw=(b'"threadId"' in data and b'"labelIds"' in data) or (b'"emailAddress"' in data and b'"historyId"' in data)
        raw=raw or (re.search(rb'(?m)^Message-ID:',data) is not None and re.search(rb'(?m)^From:',data) is not None and re.search(rb'(?m)^To:',data) is not None)
        if raw: raw_message_paths.append(rel)
        if address.search(data): address_paths.append(rel)
    v.check('no mail export/profile artifact paths',not suspicious_paths,paths=suspicious_paths)
    v.check('no raw mail message/profile signatures',not raw_message_paths,paths=raw_message_paths)
    v.check('no email-address bytes in publication inputs',not address_paths,paths=address_paths)

def sections(data):
    matches=list(re.finditer(rb'(?m)^## ([0-9]+)\. [^\n]*\n',data))
    result={}
    for i,m in enumerate(matches):
        end=matches[i+1].start() if i+1<len(matches) else len(data)
        n=int(m.group(1))
        if n in result: raise ValueError('Duplicate Q section number')
        result[n]=data[m.start():end]
    return data[:matches[0].start()],result

def q_scope(v,scope,integration):
    rel='research/CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md'
    old=v.old(rel)
    current=v.read(rel)
    oldhead,os=sections(old)
    newhead,ns=sections(current)
    v.check('Q baseline/current numbered sections',set(os)==set(range(1,31)) and set(ns)==set(range(1,32)),old=list(os),current=list(ns))
    v.check('Q title unchanged',oldhead.splitlines()[0]==newhead.splitlines()[0])
    old_target=[x for x in oldhead.splitlines() if x.startswith(b'**Target:**')]
    new_target=[x for x in newhead.splitlines() if x.startswith(b'**Target:**')]
    v.check('Q header target line byte-identical',old_target==new_target and len(old_target)==1)
    for n in sorted(set(os)-{22,24,27,28,29,30}):
        v.check(f'Q old section {n} unchanged',os[n]==ns[n],old_sha256=sha(os[n]),current_sha256=sha(ns[n]))
    # Section 22: exactly the old M45 navigation paragraph, with no surrounding
    # mathematical body changed. The permitted replacement is a status window.
    start=b'The [interface reduction](CRIM4_Q_SIX_LEFT_V2_INTERFACE_REDUCTION.md)\n'
    end=b'### 22.4 '
    a=os[22].index(start); b=os[22].index(end,a)
    c=ns[22].index(start); d=ns[22].index(end,c)
    v.check('Q22 changed only the specified M45 navigation paragraph',os[22][:a]==ns[22][:c] and os[22][b:]==ns[22][d:])
    replacement=ns[22][c:d]
    v.check('Q22 qualified M45 tuple is the same literal tuple',b'L^{M45}_d=(1,1,1,2,1,d,1)' in replacement)
    for n,qualified in [(24,b'L^{M12}_d'),(27,b'L^{M34}_d')]:
        expected=os[n].replace(b'L_d',qualified)
        v.check(f'Q{n} exactly the scoped L rename',ns[n]==expected,replacements=os[n].count(b'L_d'),qualified=qualified.decode())
    # Strip only the three declared status/navigation edits in old Section 28.
    s=ns[28]
    h=s.index(b'\n\n')+2
    body_start=s.index(b'The [main D4 note]')
    inserted=s[h:body_start]
    v.check('Q28 leading insertion is a current-status note',inserted.startswith(b'**Current status (1 December 2026):**'))
    s=s[:h]+s[body_start:]
    note=b'**Historical conditional route, retired from current work after external #17; see Section 30.**\n\n'
    v.check('Q28 historical route note occurs once',s.count(note)==1)
    s=s.replace(note,b'')
    new=b'This is the historical Section 28 stopping point; current Q work is\ndirected by Section 30. The historical root-HANDOFF tail is unchanged.'
    previous=b'Continue only Q from these exact gaps. The actual root HANDOFF is\nupdated in the same publication; its historical tail is unchanged.'
    v.check('Q28 closing navigation replacement occurs once',s.count(new)==1)
    s=s.replace(new,previous)
    v.check('Q28 all retained mathematics byte-identical after status windows',s==os[28])
    # Section 29 similarly retains its complete mathematical text and only
    # changes the designated route-status/current-continuation prose.
    s=ns[29]
    heading=b'### 29.4 The alternative R=2 route has a smaller witness set\n\n'
    a=s.index(heading)+len(heading)
    b=s.index(b'Retain the notation of the complete R table',a)
    inserted=s[a:b]
    v.check('Q29.4 insertion is a current-status note',inserted.startswith(b'**Current status (1 December 2026):**'))
    s=s[:a]+s[b:]
    new=b'No R equality is claimed. The formal implication via H\'s final\ndeletion remains true, but R=2 is no longer an active proof route.'
    previous=b'No R equality is claimed. If established separately, R=2 would\nstill close H\'s no-two obligation by H\'s actual final deletion.'
    v.check('Q29.4 route-status replacement occurs once',s.count(new)==1)
    s=s.replace(new,previous)
    new=b'The current continuation is Section 30\'s direct H!=2 target.\nH=1 and R=2 are retired after the external finite report #17;\ntheir conditional equivalences remain diagnostic only. Do not retry\nA=1, Bgap!=1 or Cgap!=1 on this odd domain: each is rigorously refuted.\nSection 30 now proves the O terminal target\n(1,1,1,0,0,1,d,1,0)=1 for every odd d>=3.'
    previous=b'Continue Q from the direct H endpoint/O/R conditions or the precise\nR equivalence above, reusing the new short supports. Do not retry\nA=1, Bgap!=1 or Cgap!=1 on this odd domain: each is now refuted.\nThe O terminal candidate (1,1,1,0,0,1,d,1,0) remains unproved.'
    v.check('Q29.5 current-continuation replacement occurs once',s.count(new)==1)
    s=s.replace(new,previous)
    v.check('Q29 all retained mathematics byte-identical after status windows',s==os[29])
    frozen=v.read(AUDIT+'/integration/frozen/Q30.md')
    v.check('new Q30 exact frozen integration bytes',ns[30]==frozen+b'\n\n',frozen_sha256=sha(frozen),current_sha256=sha(ns[30]),occurrences=current.count(frozen),explicit_section_separator='two LF bytes')
    expected=os[30].replace(b'## 30. Research hygiene\n',b'## 31. Research hygiene\n',1)
    v.check('old research hygiene only renumbered 30 to 31',ns[31]==expected)
    v.headers['Q current header']=newhead.decode('utf-8')

def body_checks(v,assembly,frontier):
    old_entries=[x for x in assembly['new_and_header_only_bodies'] if x['path'] in OLD_BODIES]
    new_entries=[x for x in assembly['new_and_header_only_bodies'] if x['path'] in NEW_BODIES]+frontier['new_bindings']
    v.check('scope binds exactly five new bodies',{x['path'] for x in new_entries}==NEW_BODIES,count=len(new_entries))
    v.check('scope binds exactly five old bodies',{x['path'] for x in old_entries}==OLD_BODIES,count=len(old_entries))
    for item in old_entries:
        rel=item['path']; old=v.old(rel); current=v.read(rel)
        if 'prior_sha256' in item:
            v.check('old full-file binding',sha(old)==item['prior_sha256'],path=rel,actual=sha(old),expected=item['prior_sha256'])
        oldbody,_=v.body(old,item['body_marker'],rel+' BASE')
        body,header=v.body(current,item['body_marker'],rel+' CURRENT')
        expected=item['preserved_body_sha256']
        v.check('old mathematical body unchanged',body==oldbody and sha(body)==expected,path=rel,base_body_sha256=sha(oldbody),current_body_sha256=sha(body),expected=expected)
        v.headers[rel]=header.decode('utf-8')
    for item in new_entries:
        rel=item['path']; frozen_rel=AUDIT+'/frozen/'+Path(rel).name
        frozen=v.read(frozen_rel); current=v.read(rel)
        v.check('frozen manuscript exact author handoff hash',sha(frozen)==item['frozen_sha256'],path=frozen_rel,actual=sha(frozen),expected=item['frozen_sha256'])
        fb,_=v.body(frozen,item['body_marker'],frozen_rel)
        cb,header=v.body(current,item['body_marker'],rel)
        v.check('published new mathematical body exact frozen bytes',cb==fb and sha(cb)==item['body_sha256'],path=rel,frozen_body_sha256=sha(fb),published_body_sha256=sha(cb),expected=item['body_sha256'])
        if 'published_sha256' in item:
            v.check('declared published full-file hash',sha(current)==item['published_sha256'],path=rel,actual=sha(current),expected=item['published_sha256'])
        h=header.decode('utf-8')
        v.headers[rel]=h
        v.check('published new header records completed independent review','independently reviewed' in h.lower(),path=rel)
        v.check('no active pending marker in new publication header',not any(x in h.lower() for x in ['awaiting independent','pending independent','not independently certified']),path=rel)
    for item in frontier['new_bindings']:
        state=item.get('final_status',frontier.get('final_status',''))
        v.check('frontier final status explicitly accepted',bool(state) and 'accept' in str(state).lower() and 'pending' not in str(state).lower(),path=item['path'],final_status=state,initial_status=item.get('status_at_initial_assembly'))

def integration_checks(v,assembly,meta,entries):
    v.check('assembly parent commit fixed',assembly['parent_commit']==BASE)
    for item in meta['files']:
        name=Path(item['file']).name
        if name in {'HANDOFF_CURRENT.md','PLAN_CURRENT.md','Q30.md'}:
            rel=AUDIT+'/integration/frozen/'+name
            data=v.read(rel)
            v.check('frozen current-entry draft binding',sha(data)==item['sha256'] and len(data)==item['bytes'],path=rel,actual_sha256=sha(data),expected_sha256=item['sha256'],actual_bytes=len(data),expected_bytes=item['bytes'])
        else:
            found=[rel for rel,digest in entries.items() if Path(rel).name==name and digest==item['sha256']]
            v.check('external issue snapshot archived with exact bound bytes',bool(found),source=item['file'],matches=found,expected=item['sha256'])
    state=meta['external_status']
    found=[rel for rel,digest in entries.items() if Path(rel).name==Path(state['file']).name and digest==state['sha256']]
    v.check('external status snapshot archived with exact bound bytes',bool(found),matches=found,expected=state['sha256'])
    old=v.old('HANDOFF.md'); current=v.read('HANDOFF.md')
    size=assembly['handoff_tail_bytes']; digest=assembly['handoff_tail_sha256']
    frozen=v.read(AUDIT+'/integration/frozen/HANDOFF_CURRENT.md')
    v.check('HANDOFF required historical tail identity',size==17004 and digest=='a1fb38f4b519294662cc9fe6f68913616560211a24ce8fe3960247b454304b45' and sha(old[-size:])==digest and current==frozen+old[-size:],history_bytes=size,base_history_sha256=sha(old[-size:]),current_history_sha256=sha(current[-size:]))
    rel='research/CRIM4_POSITIVE_NIMBER_PROOF_PLAN.md'
    old=v.old(rel); current=v.read(rel); frozen=v.read(AUDIT+'/integration/frozen/PLAN_CURRENT.md')
    prefix_len=len(current)-len(frozen)
    v.check('plan old prefix exact and new suffix exact',prefix_len>=0 and current==old[:prefix_len]+frozen and sha(old[:prefix_len])==assembly['plan_preserved_prefix_sha256'],prefix_bytes=prefix_len,actual_prefix_sha256=sha(old[:prefix_len]),expected_prefix_sha256=assembly['plan_preserved_prefix_sha256'])

def local_header_links(v):
    for rel,header in v.headers.items():
        if not rel.startswith('research/'): continue
        for link in re.findall(r'\]\(([^)]+)\)',header):
            target=link.split('#',1)[0]
            if not target or '://' in target or target.startswith('mailto:'): continue
            target_path=(REPO/rel).parent/target
            v.check('publication header local link resolves',target_path.resolve().is_relative_to(REPO.resolve()) and target_path.is_file(),source=rel,target=target)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--manifest',required=True)
    parser.add_argument('--manifest-sha256',required=True)
    parser.add_argument('--run-dir',required=True)
    args=parser.parse_args()
    run_dir=OUT/args.run_dir
    run_dir.mkdir(parents=True,exist_ok=False)
    v=Validator(run_dir)
    manifest=Path(args.manifest).resolve()
    entries=parse_manifest(v,manifest,args.manifest_sha256)
    v.check('HEAD equals frozen publication base',v.git('rev-parse','HEAD').decode().strip()==BASE)
    v.check('branch equals designated research branch',v.git('branch','--show-current').decode().strip()==BRANCH)
    staged=v.git('diff','--cached','--name-only','-z')
    v.check('index unstaged before root final staging',staged==b'',staged_paths=[s for s in staged.decode().split('\x00') if s])
    tracked={s for s in v.git('diff','--name-only','-z',BASE,'--').decode().split('\x00') if s}
    untracked={s for s in v.git('ls-files','--others','--exclude-standard','-z').decode().split('\x00') if s}
    changed=tracked|untracked
    allowed=lambda p:p in NEW_BODIES|OLD_BODIES|ENTRY_FILES|{REVIEW} or p.startswith(AUDIT+'/')
    v.check('all changed paths within explicit publication allowlist',all(allowed(p) for p in changed),outside=sorted(p for p in changed if not allowed(p)),tracked_count=len(tracked),untracked_count=len(untracked))
    excluded={str(manifest.relative_to(REPO))} if manifest.is_relative_to(REPO) else set()
    missing=changed-set(entries)-excluded
    v.check('final manifest covers every publication change except itself',not missing,missing=sorted(missing),manifest_entries=len(entries),changed_files=len(changed),manifest_self_exclusion=sorted(excluded),extra_bound_files=sorted(set(entries)-changed))
    v.check('no interpreter caches copied into publication scope',not any('__pycache__' in PurePosixPath(p).parts or p.endswith('.pyc') for p in changed|set(entries)),offenders=sorted(p for p in changed|set(entries) if '__pycache__' in PurePosixPath(p).parts or p.endswith('.pyc')))
    v.check('no publication deletion or symlink',all((REPO/p).is_file() and not (REPO/p).is_symlink() for p in changed),offenders=sorted(p for p in changed if not (REPO/p).is_file() or (REPO/p).is_symlink()))
    assembly=json.loads(v.read(AUDIT+'/ASSEMBLY_SCOPE.json'))
    frontier=json.loads(v.read(AUDIT+'/FRONTIER_ASSEMBLY_SCOPE.json'))
    integration=json.loads(v.read(AUDIT+'/integration/INTEGRATION_INPUTS.json'))
    for name in ('ASSEMBLY_SCOPE.json','FRONTIER_ASSEMBLY_SCOPE.json','integration/INTEGRATION_INPUTS.json'):
        dest=run_dir/'bound_metadata'/name
        dest.parent.mkdir(parents=True,exist_ok=True)
        dest.write_bytes(v.read(AUDIT+'/'+name))
    binding_and_inventory_checks(v,entries)
    private_mail_artifact_checks(v,entries)
    body_checks(v,assembly,frontier)
    integration_checks(v,assembly,integration,entries)
    q_scope(v,assembly,integration)
    local_header_links(v)
    # The manifest is rehashed after all read-only checks to detect concurrent
    # replacement. Each listed file is also rebound once, without any execution.
    v.check('manifest remained frozen during review',sha(manifest.read_bytes())==args.manifest_sha256)
    changed_during=[p for p,digest in entries.items() if not (REPO/p).is_file() or sha((REPO/p).read_bytes())!=digest]
    v.check('all manifest-bound bytes remained frozen during review',not changed_during,changed=changed_during)
    return v.finish()

if __name__=='__main__':
    sys.exit(main())
