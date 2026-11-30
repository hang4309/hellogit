#!/usr/bin/env python3
"""Unfinished W author inventory, not independent proof acceptance."""
import argparse
import ast
import hashlib
import itertools
import json
from pathlib import Path
import subprocess
from author_check import PIN,C,D,pos,show,children,collision

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--repo',type=Path,required=True)
    ap.add_argument('--output',type=Path,required=True);args=ap.parse_args()
    p='research/crim4_family_automaton_check.py'
    raw=subprocess.check_output(['git','show',PIN+':'+p],cwd=args.repo)
    assert raw==(args.repo/p).read_bytes()
    data={}
    for node in ast.parse(raw).body:
        if isinstance(node,ast.Assign):
            for target in node.targets:
                if isinstance(target,ast.Name) and target.id in ('TRANSITIONS','ACCEPTING'):
                    e=node.value
                    if isinstance(e,ast.Call):
                        assert isinstance(e.func,ast.Name) and e.func.id=='frozenset';e=e.args[0]
                    data[target.id]=ast.literal_eval(e)
    def walk(q,w):
        for x in w:q=data['TRANSITIONS'][q][int(x=='N')]
        return q
    def profile(c):
        ix=[i for i,(a,b) in enumerate(c) if a];assert len(ix)==1
        i=ix[0];a,b=c[i];assert a==1 and 3+b>=1
        u=''.join('E'*x[1]+'N' for x in c[:i]);v='N'+''.join('E'*x[1]+'N' for x in c[i+1:])
        q=walk(0,u);r=walk(q,'E'*(3+b));rr=walk(r,'EE');s=walk(r,v);assert rr==r
        return {'prefix':u,'q':q,'seed_exponent':3+b,'r':r,'EE_r':rr,'suffix':v,'state':s,'P':s in data['ACCEPTING']}
    families={
        'W':(pos(1,1,1,0,0,0,D,0,1),[14,5,5,5,5,5,12,12,5,2],14),
        'Qa':(pos(1,0,1,0,0,0,D,0),[2,2,2,9,2,8],11),
        'Qb':(pos(2,1,0,0,0,D,0),[9,2,2,2,2,8],10),
        'R':(pos(2,1,0,0,D,0,0),[2,2,2,2,2,2],10),
        'W00':(pos(1,1,1,0,0,0,D,0,0),[12,2,2,2,2,9,9,2],13),
    }
    result={'scope':'author-only unfinished W breakpoint; no SG evaluator or recursive expansion',
      'pin':PIN,'DFA_sha256':hashlib.sha256(raw).hexdigest(),'tables':{},'positive_boundary':
      'Only symbolic bookkeeping. W00=1 needs an independently accepted B3=(1,0^3,d,0,0)=1 companion. W=2 is not proved; central c=2 and merged-zero no-two remain.'}
    for name,(c,states,nraw) in families.items():
        rows=children(c);profiles=[]
        assert len(rows)==len(states) and sum(map(len,rows.values()))==nraw
        for (child,ops),s in zip(rows.items(),states):
            pr=profile(child);assert pr['state']==s
            profiles.append({'operations':ops,'child':show(child),**pr})
        pairs=[{'a':show(a),'b':show(b),**collision(a,b)} for a,b in itertools.combinations(rows,2)]
        result['tables'][name]={'source':show(c),'raw_operations':nraw,'distinct_children':len(rows),
           'profiles':profiles,'collision_pairs':pairs}
    result['counts']={'raw_operations':sum(t['raw_operations'] for t in result['tables'].values()),
      'distinct_children':sum(t['distinct_children'] for t in result['tables'].values()),
      'DFA_profiles':sum(len(t['profiles']) for t in result['tables'].values()),
      'collision_pairs':sum(len(t['collision_pairs']) for t in result['tables'].values())}
    args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'counts':result['counts'],'scope':result['scope'],'positive_boundary':result['positive_boundary']},ensure_ascii=False,indent=2))

if __name__=='__main__':main()
