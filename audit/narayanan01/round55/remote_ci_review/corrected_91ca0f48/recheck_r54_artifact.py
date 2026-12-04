#!/usr/bin/env python3
"""Read the corrected revision's real R54 artifact without changing old checks."""
from pathlib import Path
import argparse
import collections
import datetime
import hashlib
import json
import re
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[5]
FORMAL=ROOT/'audit/narayanan01/round54/formal_contract'
MODULES=['Narayanan50CoupledRestoration','Narayanan51ShiftedRoot','Narayanan52MixedProfiles','Narayanan53CoreC4','Narayanan54SharedCoreC4','IndependentDefinitions','FrozenContract']
def sha(b):return hashlib.sha256(b).hexdigest()
def fs(p):return sha(p.read_bytes())
def save(p,v):p.open('x').write(json.dumps(v,ensure_ascii=False,indent=2)+'\n')

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--commit',required=True)
    ap.add_argument('--artifact-root',type=Path,required=True)
    ap.add_argument('--archive',type=Path,required=True)
    ap.add_argument('--archive-sha256',required=True)
    ap.add_argument('--job-log',type=Path,required=True)
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    out=args.output.resolve();out.mkdir(parents=True,exist_ok=False)
    fresh=args.artifact_root/'narayanan-r54-fresh';controls=args.artifact_root/'narayanan-r54-controls'
    rows=[];git_reads=[]
    report={'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'target_commit':args.commit,'passed':False,'assertions':rows,'git_reads':git_reads}
    def check(name,ok,obs):
        rows.append({'name':name,'passed':bool(ok),'observed':obs})
        if not ok:raise AssertionError(name)
    def blob(path):
        argv=['git','show',args.commit+':'+path];p=subprocess.run(argv,cwd=ROOT,capture_output=True)
        git_reads.append({'argv':argv,'returncode':p.returncode,'stdout_sha256':sha(p.stdout),'stderr_sha256':sha(p.stderr)})
        if p.returncode:raise ValueError('Missing commit file '+path)
        return p.stdout
    try:
        check('archive_digest',fs(args.archive)==args.archive_sha256,{'actual':fs(args.archive),'expected':args.archive_sha256,'bytes':args.archive.stat().st_size})
        r=json.loads((fresh/'receipt.json').read_text())
        check('reported_success_and_exact_stable_head',r['passed'] is True and r['git_head']==args.commit==r['git_head_after'] and r['git_head_stable'] is True,{'passed':r['passed'],'head':r['git_head'],'head_after':r['git_head_after'],'stable':r['git_head_stable']})
        check('seven_actual_fresh_modules',r['project_objects_initially_empty'] is True and r['expected_project_modules']==MODULES and r['actual_source_compile_count']==r['successful_source_compile_count']==7 and r['exact_seven_objects_present'] is True,{'modules':r['expected_project_modules'],'actual_count':r['actual_source_compile_count'],'successful_count':r['successful_source_compile_count'],'initial_empty':r['project_objects_initially_empty'],'exact_objects':r['exact_seven_objects_present']})
        check('sources_and_freezes_stable',r['source_inputs_unchanged_during_run'] is True and r['frozen_inputs_unchanged_after'] is True,{'sources':r['source_inputs_unchanged_during_run'],'frozen':r['frozen_inputs_unchanged_after']})
        for path,digest in r['snapshot_sha256'].items():check('snapshot_'+path,fs(fresh/'sources'/path)==digest,fs(fresh/'sources'/path))
        sources=[]
        for relative,digest in r['input_sha256'].items():
            expected=blob(relative);snap=(fresh/'sources'/Path(relative).name).read_bytes()
            check('compiled_source_at_exact_commit_'+relative,expected==snap and sha(expected)==digest==r['original_source_sha256_after'][relative],{'commit_sha256':sha(expected),'snapshot_sha256':sha(snap)})
            sources.append({'path':relative,'sha256':sha(expected)})
        report['compiled_sources']=sources
        for relative,d in r['frozen_input_hashes'].items():
            expected=sha(blob(relative));check('frozen_input_'+relative,d['expected']==d['actual']==expected,expected)
        for name in ['lakefile.lean','lake-manifest.json','lean-toolchain']:
            check('config_at_exact_commit_'+name,blob(name)==(fresh/'sources'/name).read_bytes(),fs(fresh/'sources'/name))
        check('original_lakefile_freeze_restored',r['lakefile_sha256_at_freeze']==r['lakefile_sha256_at_execution']=='1c0fcb9e55a75661c6e4c51c7e1a884fbece7cf0a5f58848b8b2d9aa85ffd527',{'expected':r['lakefile_sha256_at_freeze'],'actual':r['lakefile_sha256_at_execution']})
        commands=[]
        for path in sorted(fresh.glob('*.command.json')):
            c=json.loads(path.read_text());stem=path.name[:-len('.command.json')]
            check('raw_command_'+stem,c['returncode']==0 and fs(fresh/(stem+'.stdout.txt'))==c['stdout_sha256'] and fs(fresh/(stem+'.stderr.txt'))==c['stderr_sha256'],{'returncode':c['returncode'],'stdout_sha256':c['stdout_sha256'],'stderr_sha256':c['stderr_sha256']})
            commands.append(c)
        norm=lambda x:json.dumps(x,sort_keys=True)
        check('every_receipt_record_has_raw_command',collections.Counter(map(norm,commands))==collections.Counter(map(norm,r['records'])),{'records':len(r['records']),'raw_commands':len(commands)})
        compiles=[c for c in commands if '-o' in c['argv']]
        check('seven_real_zero_exit_compiler_commands',len(compiles)==7 and {Path(c['argv'][-1]).stem for c in compiles}==set(MODULES) and all(c['returncode']==0 for c in compiles),[{'source':c['argv'][-1],'returncode':c['returncode']} for c in compiles])
        pins={p['name']:p['rev'] for p in json.loads(blob('lake-manifest.json'))['packages']}
        deps=r['dependency_inventory']
        check('all_nine_dependency_revisions',len(deps)==len(pins)==9 and {x['name'] for x in deps}==set(pins) and all(x['actual_revision']==x['expected_revision']==pins[x['name']] and x['matches'] is True and not x['unexpected_project_objects'] for x in deps),deps)
        check('old_project_objects_excluded',all(p not in r['LEAN_PATH'].split(':') for p in r['excluded_project_build_paths']) and not r['unexpected_project_objects_in_lean_library'],{'LEAN_PATH':r['LEAN_PATH'],'excluded':r['excluded_project_build_paths']})
        for name in ['check_axioms.py','expected_declarations.json']:
            check('unchanged_original_checker_'+name,blob('audit/narayanan01/round54/formal_contract/'+name)==(FORMAL/name).read_bytes(),fs(FORMAL/name))
        argv=[sys.executable,str(FORMAL/'check_axioms.py'),'--stdout',str(fresh/'07_contract.stdout.txt'),'--command',str(fresh/'07_contract.command.json'),'--output',str(out/'independent_axiom_recheck.json')]
        p=subprocess.run(argv,cwd=ROOT,capture_output=True)
        (out/'axiom_recheck.stdout.txt').write_bytes(p.stdout);(out/'axiom_recheck.stderr.txt').write_bytes(p.stderr)
        save(out/'axiom_recheck.command.json',{'argv':argv,'returncode':p.returncode,'stdout_sha256':sha(p.stdout),'stderr_sha256':sha(p.stderr)})
        audit=json.loads((out/'independent_axiom_recheck.json').read_text())
        check('actual_full_R54_axioms_rechecked',p.returncode==0 and audit['passed'] is True and audit['actual_closure_count']==60 and audit['expected_type_print_count']==60 and audit['expected_definition_body_print_count']==28,audit)
        cr=json.loads((controls/'receipt.json').read_text())
        check('four_control_driver_exact_commit',cr['passed'] is True and cr['git_head']==args.commit and cr['driver_sha256']==sha(blob('audit/narayanan01/round54/reproduce_controls.py')) and len(cr['records'])==4,{'head':cr['git_head'],'control_count':len(cr['records']),'driver_sha256':cr['driver_sha256']})
        for relative,d in cr['source_inputs'].items():
            actual=(controls/'fixture'/relative).read_bytes();canonical=blob(relative)
            check('control_source_'+relative,actual==canonical and sha(actual)==d['expected_sha256']==d['actual_sha256']==d['fixture_sha256'],sha(actual))
        control_rows=[]
        for rec in cr['records']:
            name=rec['name'];exp=cr['expected_outputs'][name]
            canonical=blob(exp['path']);expected=(controls/'expected'/(name+'.stdout.json')).read_bytes();actual=(controls/(name+'.stdout.json')).read_bytes();stderr=(controls/(name+'.stderr.txt')).read_bytes()
            cmd=json.loads((controls/(name+'.command.json')).read_text())
            ok=canonical==expected==actual and sha(actual)==rec['stdout_sha256']==rec['expected_stdout_sha256']==exp['sha256'] and not stderr and sha(stderr)==rec['stderr_sha256'] and rec['returncode']==0 and cmd==rec
            row={'name':name,'returncode':rec['returncode'],'actual_sha256':sha(actual),'canonical_sha256':sha(canonical),'complete_bytes_equal':canonical==expected==actual,'stderr_empty':not stderr}
            check('actual_control_'+name,ok,row);control_rows.append(row)
        report['control_results']=control_rows
        log=args.job_log.read_text();clean='\n'.join(re.sub(r'^\d{4}-\d{2}-\d{2}T\S+\s?','',x) for x in log.splitlines());lines=clean.splitlines();blocks=[]
        for i,line in enumerate(lines):
            if line.startswith('{'):
                try:d,_=json.JSONDecoder().raw_decode('\n'.join(lines[i:]))
                except json.JSONDecodeError:continue
                if isinstance(d,dict):blocks.append(d)
        lint=next(b for b in blocks if 'scanned_files' in b and 'reviewed_exception_lines' in b)
        check('actual_notation_lint_output',not lint['unresolved'] and not lint['stale_exceptions'],lint)
        check('no_platform_error_annotation','##[error]' not in clean,{'job_log_sha256':fs(args.job_log)})
        report['passed']=True
    except Exception as exc:
        report['exception']=repr(exc)
        raise
    finally:
        report['completed_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat();report['assertion_count']=len(rows);save(out/'receipt.json',report)
    print(json.dumps({'passed':report['passed'],'assertions':len(rows),'commit':args.commit,'output':str(out)},indent=2))

if __name__=='__main__':main()
