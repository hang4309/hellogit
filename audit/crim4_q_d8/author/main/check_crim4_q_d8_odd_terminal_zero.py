#!/usr/bin/env python3
"""Finite symbolic certificates for named D8 terminal-zero supports.

Only one-step tables for the listed families, literal prescribed replies,
and DFA seed/EE identities are checked. No SG evaluator, SG recursion,
game-tree expansion, parameter sweep, old import, or old test execution.
"""
import argparse
import ast
import hashlib
import json
from pathlib import Path
import subprocess

COMMIT = 'b0d32b10887aee19d98c3dde1443591f208e63d5'
SOURCES = {
 'research/CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
 'research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md':'94e6abc2f8eb45f484538650b0eaca199c52bd30a403733b144112be6e479a8d',
 'research/CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md':'6c67668167c390e86075a00db03baf96cb8e2870e65e71e51b4d558eaa7f70b3',
 'research/CRIM4_Q_SIX_LEFT_V2_CENTRAL_REDUCTION_R2.md':'38c0d987aff092898520b51396e249a9350781ab3c3d5d10ca88ee59d6a7babc',
 'research/crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
}
D = (1, 0)  # An affine coordinate a*d+b. Integers are constant coordinates.

def aff(x):
    return x if isinstance(x, tuple) else (0, x)

def pack(x):
    return x[1] if x[0] == 0 else x

def plus(a, b):
    aa, ab = aff(a); ba, bb = aff(b)
    return pack((aa + ba, ab + bb))

def value(x, minimum):
    a, b = aff(x)
    return a * minimum + b

def clean(t):
    t = list(t)
    while t and t[0] == 0:
        t.pop(0)
    return tuple(t)

def format_tuple(t):
    def f(x):
        a, b = aff(x)
        if not a: return str(b)
        assert a == 1
        return 'd' if b == 0 else f'd{b:+d}'
    return '(' + ','.join(f(x) for x in t) + ')'

def literal_move(t, label, minimum):
    if label == 'drop':
        assert t
        return t[:-1]
    if label.startswith('D'):
        i = int(label[1:]) - 1
        assert 0 <= i < len(t) and value(t[i], minimum) > 0
        return clean(t[:i] + (plus(t[i], -1),) + t[i+1:])
    assert label.startswith('M') and len(label) == 3
    i, j = int(label[1])-1, int(label[2])-1
    assert j == i+1 and 0 <= i < j < len(t)
    return t[:i] + (plus(t[i], t[j]),) + t[j+1:]

def exact_equal_at_some_d(a, b, minimum):
    """Solve affine equality, rather than checking parameter samples."""
    if len(a) != len(b): return False
    required = None
    for x, y in zip(a, b):
        xa, xb = aff(x); ya, yb = aff(y)
        slope, rhs = xa-ya, yb-xb
        if slope == 0:
            if rhs != 0: return False
        else:
            if rhs % slope: return False
            candidate = rhs // slope
            if required is not None and required != candidate: return False
            required = candidate
    if required is None: return True
    return required >= minimum and required % 2 == 1

def one_step(t, minimum):
    labels = [f'D{i+1}' for i, x in enumerate(t) if value(x, minimum)>0]
    labels += [f'M{i+1}{i+2}' for i in range(len(t)-1)] + ['drop']
    groups = {}
    for label in labels:
        child = literal_move(t, label, minimum)
        groups.setdefault(child, []).append(label)
    children = list(groups)
    for i, a in enumerate(children):
        for b in children[i+1:]:
            assert not exact_equal_at_some_d(a,b,minimum), ('extra collision',a,b)
    return groups

# Definition, raw/distinct count, and terminal DFA states in legal-table order.
# Every positive family here has one stated parameter domain, without induction.
FAMILIES = {
 'J1':((2,1,D,0,0),3,(8,6),(2,2,2,2,2,2)),
 'J0':((2,D,0,0),3,(6,4),(9,2,2,2)),
 'J2':((2,1,1,D,0,0),3,(10,8),(9,2,2,2,2,2,2,2)),
 'R0':((1,0,D,0,0),3,(7,4),(2,2,9,2)),
 'R1':((1,0,1,1,D,0,0),3,(11,8),(2,2,2,2,9,2,2,2)),
 'R2':((1,1,1,0,D,0,0),3,(11,8),(12,2,2,2,2,9,9,2)),
 'R3':((1,1,2,D,0,0),3,(10,8),(12,2,9,2,2,9,2,2)),
 'H1':((2,0,1,1,0,D,0,0),3,(12,8),(2,2,2,2,2,2,2,2)),
 'H2':((2,1,2,0,D,0,0),3,(11,8),(2,2,2,2,2,2,2,2)),
 'H3':((2,0,1,2,D,0,0),3,(11,8),(2,2,2,2,2,2,2,2)),
 'H4':((2,1,3,D,0,0),3,(10,8),(2,2,2,2,2,2,2,2)),
 'A':((1,0,1,1,1,1,D,0,0),3,(15,12),(2,2,2,2,2,2,9,2,2,2,2,2)),
 'B':((1,1,1,0,1,1,D,0,0),3,(15,12),(12,2,2,2,2,2,2,9,9,2,2,2)),
 'C':((1,1,1,1,1,0,D,0,0),3,(15,12),(12,2,9,2,2,2,2,9,2,9,9,2)),
 'U':((1,1,2,1,1,D,0,0),3,(14,12),(12,2,9,2,2,2,2,9,2,2,2,2)),
 'V':((1,1,1,1,2,D,0,0),3,(14,12),(12,2,9,2,9,2,2,9,2,9,2,2)),
 'K':((1,1,1,1,1,1,D,0,1),5,(17,16),(12,8,14,8,14,8,8,2,8,14,8,14,8,14,2,5)),
}
EXTERNAL = {
 'J3':((2,1,1,1,D,0,0),3,'FirstMerge Section 3.1 equation (5), first equality'),
 'J4':((2,1,1,1,1,D,0,0),3,'FirstMerge Section 3.1 equation (5), second equality'),
 'Z':((1,1,1,1,1,D,0),3,'FiveLeftZero equation (1)'),
 'E':((1,1,1,1,1,1,(1,-1),0,0),5,'CentralR2 Section 2.1 equation (3), c=d-1>=4'),
}

# Each key is the first operation label in its duplicate group. A reply is
# checked by direct execution of that one literal operation, never by
# generating another layer of children. PROTECTED cites Old Corollary 1.1.
REPLIES = {
 'J0':{'D1':('M12','PROTECTED',((1,1),0,0))},
 'J2':{'D1':('M12','J1',None)},
 'R0':{'M12':('M12','PROTECTED',((1,1),0,0))},
 'R1':{'M12':('M12','J1',None)},
 'R2':{
   'D1':('D1','R0',None),
   'M23':('M12','PROTECTED',(3,0,D,0,0)),
   'M34':('M12','J1',None)},
 'R3':{
   'D1':('D1','J0',None),
   'D3':('M12','J1',None),
   'M23':('M12','PROTECTED',(4,D,0,0))},
 'A':{'M12':('M12','J3',None)},
 'B':{
   'D1':('D1','R1',None),
   'M23':('M12','PROTECTED',(3,0,1,1,D,0,0)),
   'M34':('M12','J3',None)},
 'C':{
   'D1':('D1','R2',None),
   'D3':('M12','H1',None),
   'M23':('M12','PROTECTED',(3,1,1,0,D,0,0)),
   'M45':('M12','H2',None),
   'M56':('M12','J3',None)},
 'U':{
   'D1':('D1','J2',None),
   'D3':('M12','J3',None),
   'M23':('M12','PROTECTED',(4,1,1,D,0,0))},
 'V':{
   'D1':('D1','R3',None),
   'D3':('M12','H3',None),
   'D5':('M12','J3',None),
   'M23':('M12','PROTECTED',(3,1,2,D,0,0)),
   'M45':('M12','H4',None)},
 'K':{
   'D1':('drop','Z',None),
   'D2':('D9','A',None),
   'D4':('D9','B',None),
   'D6':('D9','C',None),
   'D7':('D9','E',None),
   'M12':('D8','J4',None),
   'M34':('D8','U',None),
   'M56':('D8','V',None),
   'drop':('D1','Z',None)},
}

def protected(t, minimum):
    assert value(t[0],minimum)>=3 and t[-2:]==(0,0)
    a = sum(aff(x)[0] for x in t)
    b = sum(aff(x)[1] for x in t) + len(t)
    assert (a+b)%2==1  # d is odd; every suffix remains canonical.
    return f'{a}*d+{b}'

def check(repo):
    source_bytes={}
    for path, digest in SOURCES.items():
        blob=subprocess.run(['git','show',COMMIT+':'+path],cwd=repo,
                            check=True,capture_output=True).stdout
        assert hashlib.sha256(blob).hexdigest()==digest, path
        source_bytes[path]=blob
    tree=ast.parse(source_bytes['research/crim4_family_automaton_check.py'].decode())
    assignments={n.targets[0].id:n.value for n in tree.body if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name)}
    trans=ast.literal_eval(assignments['TRANSITIONS'])
    accepting=set(ast.literal_eval(assignments['ACCEPTING'].args[0]))
    assert accepting=={0,1,2,4,10,14,16}
    def run(state,word):
        for letter in word: state=trans[state][letter=='N']
        return state
    def profile(t,minimum):
        k=next(i for i,x in enumerate(t) if aff(x)[0])
        assert sum(bool(aff(x)[0]) for x in t)==1
        pre=''.join('E'*x+'N' for x in t[:k])
        post='N'+''.join('E'*x+'N' for x in t[k+1:])
        q=run(0,pre)
        a,b=aff(t[k]); assert a==1
        exponent=minimum+b
        assert exponent>=0
        r=run(q,'E'*exponent)
        assert run(r,'EE')==r
        return {'seed_d':minimum,'prefix_state':q,'seed_exponent':exponent,
                'after_seed':r,'EE_fixed':r,'tail_word':post,'terminal_state':run(r,post)}
    result={'accepted_commit':COMMIT,'scope':'odd d>=5 for K; odd d>=3 for sixteen supports',
            'method':'named symbolic one-step tables, direct replies, affine collision solving, DFA seeds and EE fixed points; no SG evaluation',
            'source_sha256':SOURCES,'families':[]}
    done=set()
    for name,(parent,minimum,counts,states) in FAMILIES.items():
        options=one_step(parent,minimum)
        assert (sum(map(len,options.values())),len(options))==counts
        assert len(states)==len(options)
        rows=[]; used=set(); pcount=0
        for (child,labels),expected in zip(options.items(),states):
            pr=profile(child,minimum)
            assert pr['terminal_state']==expected,(name,labels,pr,expected)
            row={'moves':labels,'child':format_tuple(child),'dfa':pr,'P':expected in accepting}
            if row['P']:
                pcount+=1
            else:
                key=labels[0]
                reply,source,target=REPLIES[name][key]; used.add(key)
                if source in FAMILIES:
                    assert source in done,(name,source,'cyclic or forward dependence')
                    target,target_min,*_=FAMILIES[source]
                    assert minimum>=target_min
                elif source in EXTERNAL:
                    target,target_min,_=EXTERNAL[source]
                    assert minimum>=target_min
                else:
                    assert source=='PROTECTED'
                    row['protected_length']=protected(target,minimum)
                assert literal_move(child,reply,minimum)==target,(name,labels,reply,source)
                row['reply']={'move':reply,'target':format_tuple(target),'source':source}
            rows.append(row)
        assert used==set(REPLIES.get(name,{})),(name,'unused reply')
        assert pcount>0
        if name=='K': assert (pcount,len(rows)-pcount)==(7,9)
        result['families'].append({'name':name,'parent':format_tuple(parent),'minimum_odd_d':minimum,
                                  'raw_operations':counts[0],'distinct_children':counts[1],
                                  'P_children':pcount,'nonP_replies':len(rows)-pcount,'rows':rows})
        done.add(name)
    result['totals']={'families':len(result['families']),
                      'raw_operations':sum(f['raw_operations'] for f in result['families']),
                      'distinct_children':sum(f['distinct_children'] for f in result['families']),
                      'literal_nonP_replies':sum(f['nonP_replies'] for f in result['families'])}
    result['status']='all stated symbolic obligations checked'
    return result

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo',type=Path,required=True)
    parser.add_argument('--output',type=Path)
    args=parser.parse_args()
    result=check(args.repo)
    if args.output: args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(result['status'])
    print(json.dumps(result['totals'],sort_keys=True))
    print('K: seven P children and nine literal replies; d>=5 only.')
    print('Sixteen support families: odd d>=3. No c=2 extension is used.')
