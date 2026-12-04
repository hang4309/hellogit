#!/usr/bin/env python3
"""Independently inspect downloaded R55 CI bytes against a specified Git commit.

No downloaded code is executed. Only the original independently frozen axiom
checker is rerun against downloaded raw compiler output. Config comparisons use
git show COMMIT:PATH, never the evolving working tree.
"""
from pathlib import Path
import argparse
import collections
import datetime
import hashlib
import json
import re
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[4]
FORMAL=ROOT/'audit/narayanan01/round55/formal_contract'
MODULES=['Narayanan50CoupledRestoration','Narayanan51ShiftedRoot','Narayanan52MixedProfiles','Narayanan53CoreC4','Narayanan54SharedCoreC4','Narayanan55TwoShort','IndependentDefinitions','FrozenContract']
CASES=[('check_double_ordinary.py','double_ordinary_control_results.json'),('check_short_core_cases.py','short_core_cases_results.json'),('check_double_channel.py','double_channel_control_results.json'),('check_long_symbols.py','long_symbol_results.json')]
def sha(b):return hashlib.sha256(b).hexdigest()
def file_sha(p):return sha(p.read_bytes())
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
    fresh=args.artifact_root/'narayanan-r55-fresh'
    controls=args.artifact_root/'narayanan-r55-controls'
    rows=[];git_reads=[]
    report={'started_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'target_commit':args.commit,'assertions':rows,'git_reads':git_reads,'passed':False}
    def check(name,ok,observed):
        rows.append({'name':name,'passed':bool(ok),'observed':observed})
        if not ok:raise AssertionError(name)
    def blob(path):
        argv=['git','show',args.commit+':'+path]
        p=subprocess.run(argv,cwd=ROOT,capture_output=True)
        git_reads.append({'argv':argv,'cwd':str(ROOT),'returncode':p.returncode,'stdout_sha256':sha(p.stdout),'stderr_sha256':sha(p.stderr)})
        if p.returncode:raise ValueError('Missing target commit file: '+path)
        return p.stdout
    try:
        check('downloaded_zip_digest_matches_github',file_sha(args.archive)==args.archive_sha256,{'actual':file_sha(args.archive),'expected':args.archive_sha256,'bytes':args.archive.stat().st_size})
        check('original_freeze_receipt_intact',file_sha(FORMAL/'freeze_receipt.json')=='5c45ef4d6f2cbf303ed5b2cb4186aed345d366ac1652507898e735b1b9245a73',file_sha(FORMAL/'freeze_receipt.json'))
        receipt=json.loads((fresh/'receipt.json').read_text())
        check('reported_success',receipt['passed'] is True,receipt['passed'])
        check('exact_target_head_stable',receipt['git_head_before']==args.commit==receipt['git_head_after'] and receipt['git_head_stable_during_run'] is True,{'before':receipt['git_head_before'],'after':receipt['git_head_after'],'stable':receipt['git_head_stable_during_run']})
        check('fresh_eight_module_inventory',receipt['expected_modules']==MODULES and receipt['actual_source_compile_count']==8 and receipt['expected_source_compile_count']==8 and receipt['project_objects_initially_empty'] is True and receipt['exact_eight_objects_present'] is True,{'modules':receipt['expected_modules'],'actual_compile_count':receipt['actual_source_compile_count'],'initial_empty':receipt['project_objects_initially_empty'],'exact_objects':receipt['exact_eight_objects_present']})
        check('all_sources_and_frozen_inputs_stable',receipt['source_inputs_unchanged_during_run'] is True and receipt['frozen_inputs_unchanged_after'] is True,{'sources':receipt['source_inputs_unchanged_during_run'],'frozen_inputs':receipt['frozen_inputs_unchanged_after']})
        snapshot_rows=[]
        for relative,digest in receipt['snapshot_sha256'].items():
            actual=file_sha(fresh/'sources'/relative)
            snapshot_rows.append({'path':relative,'expected':digest,'actual':actual})
            check('snapshot_hash_'+relative,actual==digest,actual)
        report['source_snapshots']=snapshot_rows
        source_rows=[]
        for module in MODULES:
            row=receipt['source_head_attribution'][module]
            data=blob(row['path']);snap=(fresh/'sources'/(module+'.lean')).read_bytes()
            expected=sha(data)
            ok=data==snap and row['head_blob_present'] is True and row['matches_HEAD'] is True and row['head_blob_sha256']==row['working_tree_sha256']==expected==receipt['source_sha256_before'][module]==receipt['source_sha256_after'][module]
            check('source_matches_exact_commit_'+module,ok,{'commit_blob_sha256':expected,'artifact_source_sha256':sha(snap),'matches_HEAD_flag':row['matches_HEAD']})
            source_rows.append({'module':module,'path':row['path'],'sha256':expected})
        report['verified_source_commit_comparison']=source_rows
        for name in ['lakefile.lean','lake-manifest.json','lean-toolchain']:
            expected=blob(name);actual=(fresh/'sources'/name).read_bytes()
            check('config_matches_exact_commit_'+name,expected==actual,{'commit_sha256':sha(expected),'artifact_sha256':sha(actual)})
        for relative,record in receipt['frozen_input_hashes'].items():
            expected=sha(blob(relative))
            check('frozen_input_at_exact_commit_'+relative,record['expected']==record['actual']==expected,expected)
        command_files=sorted(fresh.glob('*.command.json'))
        parsed_commands=[]
        for path in command_files:
            cmd=json.loads(path.read_text());stem=path.name[:-len('.command.json')]
            stdout=fresh/(stem+'.stdout.txt');stderr=fresh/(stem+'.stderr.txt')
            check('raw_command_integrity_'+stem,file_sha(stdout)==cmd['stdout_sha256'] and file_sha(stderr)==cmd['stderr_sha256'] and cmd['returncode']==0,{'returncode':cmd['returncode'],'stdout_sha256':file_sha(stdout),'stderr_sha256':file_sha(stderr)})
            parsed_commands.append(cmd)
        norm=lambda x:json.dumps(x,sort_keys=True)
        check('all_receipt_commands_have_raw_files',collections.Counter(map(norm,parsed_commands))==collections.Counter(map(norm,receipt['commands'])),{'receipt_commands':len(receipt['commands']),'raw_command_files':len(parsed_commands)})
        compiles=[c for c in parsed_commands if '-o' in c['argv']]
        check('eight_real_compiler_invocations',len(compiles)==8 and {Path(c['argv'][-1]).stem for c in compiles}==set(MODULES) and all(c['returncode']==0 for c in compiles),[{'source':c['argv'][-1],'returncode':c['returncode']} for c in compiles])
        packages=json.loads(blob('lake-manifest.json'))['packages']
        dependency_rows=receipt['dependency_inventory']
        pins={p['name']:p['rev'] for p in packages}
        check('nine_dependency_revisions',len(pins)==len(dependency_rows)==9 and {x['name'] for x in dependency_rows}==set(pins) and all(x['expected_revision']==x['actual_revision']==pins[x['name']] and x['matches'] is True and not x['unexpected_project_objects'] for x in dependency_rows),dependency_rows)
        search_paths=receipt['LEAN_PATH'].split(':')
        check('project_build_cache_excluded',all(x not in search_paths for x in receipt['excluded_project_build_paths']) and search_paths[0]=='/tmp/narayanan-r55-fresh/objects' and not receipt['unexpected_project_objects_in_core'],{'search_paths':search_paths,'excluded':receipt['excluded_project_build_paths']})
        expected_defs=json.loads(blob('audit/narayanan01/round55/formal_contract/expected_declarations.json'))
        check('exact_contract_inventory',len(expected_defs['rfl_equalities'])==19 and len(expected_defs['full_typed_wrappers'])==9 and len(expected_defs['all_declarations'])==75 and len(expected_defs['expected_definition_body_prints'])==38,{'rfl':len(expected_defs['rfl_equalities']),'wrappers':len(expected_defs['full_typed_wrappers']),'types_axioms':len(expected_defs['all_declarations']),'definition_bodies':len(expected_defs['expected_definition_body_prints'])})
        argv=[sys.executable,str(FORMAL/'check_axioms.py'),'--stdout',str(fresh/'08_FrozenContract.stdout.txt'),'--command',str(fresh/'08_FrozenContract.command.json'),'--output',str(out/'independent_axiom_recheck.json')]
        p=subprocess.run(argv,cwd=ROOT,capture_output=True)
        (out/'axiom_recheck.stdout.txt').write_bytes(p.stdout);(out/'axiom_recheck.stderr.txt').write_bytes(p.stderr)
        save(out/'axiom_recheck.command.json',{'argv':argv,'cwd':str(ROOT),'returncode':p.returncode,'stdout_sha256':sha(p.stdout),'stderr_sha256':sha(p.stderr)})
        audit=json.loads((out/'independent_axiom_recheck.json').read_text())
        check('raw_remote_axiom_output_rechecked',p.returncode==0 and audit['passed'] is True and audit['actual_closure_count']==75,audit)
        control_receipt=json.loads((controls/'receipt.json').read_text())
        check('controls_exact_head_and_runner',control_receipt['passed'] is True and control_receipt['git_head']==args.commit and control_receipt['sympy_version']=='1.14.0' and control_receipt['runner_sha256']==sha(blob('audit/narayanan01/round55/reproduce_controls.py')),{'head':control_receipt['git_head'],'sympy':control_receipt['sympy_version'],'runner_sha256':control_receipt['runner_sha256']})
        controls_rows=[]
        for script,result in CASES:
            rec=next(x for x in control_receipt['records'] if x['script']==script)
            source=blob('audit/narayanan01/round55/independent_math_review/'+script)
            expected=blob('audit/narayanan01/round55/independent_math_review/'+result)
            produced=(controls/'fixture'/result).read_bytes()
            stdout=(controls/(script+'.stdout.txt')).read_bytes();stderr=(controls/(script+'.stderr.txt')).read_bytes()
            cmd=json.loads((controls/(script+'.command.json')).read_text())
            ok=source==(controls/'fixture'/script).read_bytes() and json.loads(expected)==json.loads(produced)==json.loads(stdout) and sha(produced)==rec['result_sha256'] and sha(stdout)==rec['stdout_sha256'] and sha(stderr)==rec['stderr_sha256'] and rec['returncode']==0 and cmd==rec and control_receipt['input_hashes'][script]==sha(source) and control_receipt['input_hashes'][result]==sha(expected)
            row={'script':script,'returncode':rec['returncode'],'source_sha256':sha(source),'result_sha256':sha(produced),'canonical_result_sha256':sha(expected),'exact_result_bytes_match':produced==expected,'complete_json_and_stdout_match':json.loads(expected)==json.loads(produced)==json.loads(stdout)}
            check('independent_control_'+script,ok,row);controls_rows.append(row)
        report['control_results']=controls_rows
        log=args.job_log.read_text()
        clean='\n'.join(re.sub(r'^\d{4}-\d{2}-\d{2}T\S+\s?','',line) for line in log.splitlines())
        lines=clean.splitlines();blocks=[]
        for i,line in enumerate(lines):
            if line.startswith('{'):
                try: obj,_=json.JSONDecoder().raw_decode('\n'.join(lines[i:]))
                except json.JSONDecodeError: continue
                if isinstance(obj,dict):blocks.append(obj)
        legacy=next(b for b in blocks if 'scanned_files' in b and 'reviewed_exception_lines' in b)
        exact=next(b for b in blocks if 'listed_baseline_detected' in b)
        selected=next(b for b in blocks if 'unresolved_prose' in b)
        check('legacy_lint_actual_log',not legacy['unresolved'] and not legacy['stale_exceptions'],legacy)
        check('issue_exact_gate_actual_log',exact['listed_baseline_detected']==53 and exact['additional_baseline_detected']==3 and not exact['unresolved'] and not exact['stale_exceptions'],{k:exact[k] for k in ['listed_baseline_detected','additional_baseline_detected','unresolved','stale_exceptions']})
        tests=[line for line in lines if line.startswith('test_') and line.endswith(' ... ok')]
        check('thirteen_actual_public_tests_in_log',len(tests)==13 and re.search(r'^Ran 13 tests in ',clean,re.M) is not None and re.search(r'^OK$',clean,re.M) is not None,tests)
        check('selected_prose_actual_log',not selected['unresolved_prose'] and not selected['broken_frozen_exceptions'],selected)
        report['lint_summary']={'legacy':legacy,'listed_baseline_detected':exact['listed_baseline_detected'],'additional_baseline_detected':exact['additional_baseline_detected'],'public_tests':len(tests),'selected_files':selected['file_sha256'],'selected_unresolved':selected['unresolved_prose'],'selected_review_candidates':selected['review_candidates'],'selected_broken_exceptions':selected['broken_frozen_exceptions']}
        check('no_r55_platform_error_annotation','##[error]' not in clean,{'has_error_annotation':'##[error]' in clean,'job_log_sha256':file_sha(args.job_log)})
        report['passed']=True
    except Exception as exc:
        report['exception']=repr(exc)
        raise
    finally:
        report['completed_utc']=datetime.datetime.now(datetime.timezone.utc).isoformat()
        report['assertion_count']=len(rows)
        save(out/'receipt.json',report)
    print(json.dumps({'passed':report['passed'],'assertions':len(rows),'commit':args.commit,'output':str(out)},indent=2))

if __name__=='__main__':main()
