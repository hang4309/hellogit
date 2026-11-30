#!/usr/bin/env python3
"""Independent one-layer algebra only. No game-value evaluator or recursion."""
import ast
from collections import OrderedDict
from fractions import Fraction
import hashlib
from itertools import combinations
import json
from pathlib import Path
import re
import subprocess

PIN = 'e223fab2ac62853f5fba48fcc040e4f5ea14294a'
SOURCE_HASHES = {
 'CRIM4_COMPOSITION_GAME.md': '4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'crim4_family_automaton_check.py': '74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md': '2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 'CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md': 'ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9',
 'CRIM4_Q_D4_CGAP_OBSTRUCTION.md': 'b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1',
 'CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md': '1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973',
 'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md': '9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
 'CRIM4_Q_O_M67_EVEN_REPLY.md': '11c0e70a7e360f92a2c1b205c3940a149fb2dd3d3deb2c0a37fcf9dc248b3c64',
 'CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md': '55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c',
 'CRIM4_Q_O_EVEN_GAP_REPLY.md': 'c62f4451e8ac4c433fd30b945264b3b877ffc04c55fd32c23f17a481606dcd15',
}

def sha(data):
    return hashlib.sha256(data).hexdigest()

def verify_sources(repo, names):
    repo = Path(repo).resolve()
    def git(*args):
        return subprocess.check_output(['git', '-C', str(repo), *args])
    head = git('rev-parse', 'HEAD').decode().strip()
    assert head == PIN, ('source HEAD', head, PIN)
    verified, identities = {}, []
    for name in names:
        relative = 'research/' + name
        data = git('show', PIN + ':' + relative)
        assert sha(data) == SOURCE_HASHES[name], ('fixed source hash', name, sha(data))
        assert (repo / relative).read_bytes() == data, ('working source differs', relative)
        verified[name] = data
        identities.append({'path': relative, 'sha256': sha(data), 'bytes': len(data)})
    # Hash all inputs before decoding any mathematical source.
    return {k:v.decode() for k,v in verified.items()}, identities

def verify_manuscript(path, expected):
    data = Path(path).read_bytes()
    assert sha(data) == expected, ('frozen manuscript', str(path), sha(data), expected)
    return data.decode(), {'path': str(Path(path).resolve()), 'sha256': expected, 'bytes': len(data)}

# Every scalar is the exact affine pair (coefficient, constant), i.e. ax+b.
def scalar(text):
    text = re.sub(r'\s+', '', str(text))
    if re.fullmatch(r'-?\d+', text):
        return (0, int(text))
    match = re.fullmatch(r'[xcdt](?:([+-])(\d+))?', text)
    assert match, ('unsupported affine coordinate', text)
    offset = int(match.group(2) or 0) * (-1 if match.group(1) == '-' else 1)
    return (1, offset)

def position(text):
    if not isinstance(text, str):
        return tuple(text)
    match = re.search(r'\(([0-9xcdt,+\-\s]+)\)', text)
    assert match, ('no complete tuple', text)
    return tuple(scalar(x) for x in match.group(1).split(','))

def form(s, variable='x'):
    a,b = s
    if a == 0:
        return str(b)
    assert a == 1
    return variable + (f'+{b}' if b>0 else str(b) if b<0 else '')

def fmt(p, variable='x'):
    return '(' + ','.join(form(s, variable) for s in p) + ')'

def add(a,b):
    return (a[0]+b[0], a[1]+b[1])

def at(s,n):
    return s[0]*n+s[1]

def subst(p, argument):
    a,b = argument
    return tuple((s[0]*a, s[0]*b+s[1]) for s in p)

def concrete(p,n):
    return tuple((0,at(s,n)) for s in p)

def trim(p):
    p = list(p)
    while p and p[0] == (0,0):
        p.pop(0)
    return tuple(p)

def valid(p, minimum):
    assert p and p[0] != (0,0), ('noncanonical source', fmt(p))
    for a,b in p:
        assert a >= 0 and (a*minimum+b if minimum is not None else b) >= 0
        if minimum is None:
            assert a == 0, ('variable in fixed position', fmt(p))
        elif a:
            assert a*minimum+b > 0, ('boundary split needed', fmt(p), minimum)

def one_layer(p, minimum):
    valid(p, minimum)
    result = OrderedDict()
    for i,s in enumerate(p):
        if s != (0,0):
            assert (at(s,minimum) if minimum is not None else s[1]) > 0
            child = p[:i] + ((s[0],s[1]-1),) + p[i+1:]
            result['D'+str(i+1)] = trim(child)
    for i in range(len(p)-1):
        result['M'+str(i+1)+str(i+2)] = p[:i] + (add(p[i],p[i+1]),) + p[i+2:]
    result['drop'] = p[:-1]
    return result

def grouped(moves):
    result = OrderedDict()
    for op,child in moves.items():
        result.setdefault(child,[]).append(op)
    return result

def equality_analysis(p,q,minimum):
    if len(p) != len(q):
        return {'kind':'different_lengths','left_length':len(p),'right_length':len(q),'collision':False}
    equations = [(a[0]-b[0], a[1]-b[1]) for a,b in zip(p,q)]
    result = {'equations_ax_plus_b_equals_zero':equations}
    constant = next((i for i,(a,b) in enumerate(equations) if a==0 and b!=0),None)
    if constant is not None:
        return dict(result,kind='nonzero_constant',coordinate=constant+1,collision=False)
    candidates = [Fraction(-b,a) for a,b in equations if a]
    if not candidates:
        return dict(result,kind='identical',collision=True)
    if len(set(candidates)) > 1:
        return dict(result,kind='incompatible_affine_roots',candidates=[str(x) for x in candidates],collision=False)
    candidate = candidates[0]
    inside = (minimum is not None and candidate.denominator==1
              and candidate>=minimum and (candidate-minimum)%2==0)
    return dict(result,kind='single_candidate',candidate=str(candidate),collision=inside,
                minimum=minimum,step=2)

def section(text, heading):
    start = text.index(heading) + len(heading)
    tail = text[start:]
    end = re.search(r'\n#{1,6} ',tail)
    return tail[:end.start()] if end else tail

def markdown_rows(text):
    result = []
    for line in text.splitlines():
        if not line.startswith('|'):
            if result:
                break
            continue
        cells = [x.strip().replace('`','') for x in line.strip().strip('|').split('|')]
        if cells and re.fullmatch(r'(?:D\d+|M\d+|drop)(?:\s*,\s*(?:D\d+|M\d+|drop))*',cells[0]):
            result.append(cells)
    return result

def ops(cell):
    return tuple(x.strip() for x in cell.split(','))

def dfa_literals(source):
    nodes = {}
    for node in ast.parse(source).body:
        if isinstance(node,ast.Assign):
            for target in node.targets:
                if isinstance(target,ast.Name):
                    nodes[target.id] = node.value
    transitions = ast.literal_eval(nodes['TRANSITIONS'])
    accept_node = nodes['ACCEPTING']
    assert isinstance(accept_node,ast.Call) and isinstance(accept_node.func,ast.Name)
    assert accept_node.func.id == 'frozenset' and len(accept_node.args)==1 and not accept_node.keywords
    accepting = set(ast.literal_eval(accept_node.args[0]))
    assert len(transitions)==17 and all(len(row)==2 for row in transitions)
    assert accepting=={0,1,2,4,10,14,16}
    return tuple(tuple(row) for row in transitions), accepting

def walk(transitions,word,state=0):
    trace=[state]
    for letter in word:
        assert letter in 'EN'
        state=transitions[state][letter=='N']
        trace.append(state)
    return state,trace

def word(p):
    assert all(a==0 and b>=0 for a,b in p)
    return ''.join('E'*b+'N' for a,b in p)

def word_profile(p,minimum,transitions):
    varying=[i for i,(a,b) in enumerate(p) if a]
    if not varying:
        w=word(p)
        state,trace=walk(transitions,w)
        return {'kind':'fixed_word','word':w,'final':state,'trace':trace}
    assert len(varying)==1 and minimum is not None
    i=varying[0]
    assert p[i][0]==1
    u=word(p[:i]); v='N'+word(p[i+1:])
    seed=minimum+p[i][1]
    assert seed>=0
    q,ptrace=walk(transitions,u)
    r,seedtrace=walk(transitions,'E'*seed,q)
    ree,eetrace=walk(transitions,'EE',r)
    assert ree==r, ('not EE-fixed at actual seed',fmt(p),minimum,q,seed,r,ree)
    final,suffixtrace=walk(transitions,v,r)
    assert word(concrete(p,minimum))==u+'E'*seed+v
    return {'kind':'EE_profile','u':u,'q':q,'seed':seed,'r':r,'EE_r':ree,'v':v,
            'offset':p[i][1],'domain_minimum':minimum,'domain_step':2,'final':final,
            'prefix_trace':ptrace,'seed_trace':seedtrace,'EE_trace':eetrace,'suffix_trace':suffixtrace}

def check_table(label,parent,minimum,text,heading,transitions,expected_counts):
    moves=one_layer(parent,minimum)
    groups=grouped(moves)
    rows=markdown_rows(section(text,heading))
    assert len(rows)==len(groups), (label,'row count',len(rows),len(groups))
    claimed={}
    order=[]
    for row in rows:
        opgroup=ops(row[0]); child=position(row[1])
        assert child not in claimed,(label,'repeated displayed row',row)
        claimed[child]=set(opgroup); order.append(child)
        for op in opgroup:
            assert op in moves and moves[op]==child,(label,op,fmt(child),fmt(moves.get(op,())))
    assert {p:set(v) for p,v in groups.items()}==claimed,(label,'complete operation partition')
    pairs=[]
    for i,j in combinations(range(len(order)),2):
        result=equality_analysis(order[i],order[j],minimum)
        assert not result['collision'],(label,i,j,result)
        pairs.append({'rows':[i+1,j+1],**result})
    profiles=[word_profile(p,minimum,transitions) for p in order]
    assert (len(moves),len(order),len(pairs))==expected_counts,(label,'counts')
    result={'label':label,'parent':fmt(parent),'minimum':minimum,'step':2 if minimum is not None else None,
            'raw_operations':{op:fmt(p) for op,p in moves.items()},
            'rows':[{'operations':list(groups[p]),'tuple':fmt(p),'profile':profile}
                    for p,profile in zip(order,profiles)],'pairwise_equalities':pairs,
            'raw_count':len(moves),'distinct_count':len(order),'pair_count':len(pairs)}
    return result,moves,order,profiles

def check_profile_table(text,heading,result,compact=False,fixed=False):
    rows=markdown_rows(section(text,heading))
    expected={tuple(row['operations']):row['profile'] for row in result['rows']}
    assert len(rows)==len(expected),(heading,'profile row count')
    seen=set()
    for row in rows:
        group=ops(row[0]); p=expected[group];seen.add(group)
        if fixed:
            assert p['kind']=='fixed_word'
            wanted=[p['word'],str(p['final'])]
        elif compact:
            wanted=[p['u'],str(p['q']),str(p['seed']),str(p['r']),p['v'],str(p['final'])]
        else:
            wanted=[p['u'],str(p['q']),str(p['seed']),str(p['r']),str(p['EE_r']),p['v'],str(p['final'])]
        assert row[1:]==wanted,('manuscript DFA profile',heading,group,row[1:],wanted)
    assert seen==set(expected)

def edge(source,operation,target,minimum):
    moves=one_layer(source,minimum)
    assert operation in moves,(fmt(source),'illegal operation',operation)
    assert moves[operation]==target,(fmt(source),operation,fmt(moves[operation]),fmt(target))
    return {'source':fmt(source),'operation':operation,'target':fmt(target),'domain_minimum':minimum}

def domain(argument,minimum,contract_minimum,parity):
    a,b=argument
    assert a>=0
    actual=a*minimum+b if minimum is not None else b
    assert actual>=contract_minimum,(argument,minimum,contract_minimum)
    assert actual%2==parity
    return {'argument':form(argument),'actual_least_argument':actual,
            'required_minimum':contract_minimum,'required_parity':parity,
            'step_under_parameter_plus_two':2*a}

def mex_certificate(rows,certificates,target):
    # This checks explicit proof certificates only; it never evaluates a game.
    assert len(rows)==len(certificates)
    witnesses={}
    for i,cert in enumerate(certificates):
        assert cert['kind'] in ('exact','excludes')
        if cert['kind']=='exact':
            assert cert['value']!=target
            witnesses.setdefault(cert['value'],[]).append(i+1)
        else:
            assert cert['value']==target
    assert all(k in witnesses for k in range(target)),('missing lower mex witness',target,witnesses)
    return {'target':target,'all_rows_covered':len(rows),'lower_value_witness_rows':witnesses,
            'row_certificates':certificates,'conclusion':'complete mex '+str(target)}

def exact(value,reason):
    return {'kind':'exact','value':value,'reason':reason}

def excludes(value,reason):
    return {'kind':'excludes','value':value,'reason':reason}

def conjugacy(source,target):
    sw,tw=word(source),word(target)
    transformed=sw[::-1].translate(str.maketrans('EN','NE'))
    assert transformed==tw,('word conjugacy',sw,transformed,tw)
    # Independent Ferrers transpose on these actual finite compositions.
    lengths=[];total=0
    for a,b in source:
        assert a==0
        total+=b;lengths.append(total)
    column_heights=[sum(length>=j for length in lengths) for j in range(1,total+1)]
    ascending=list(reversed(column_heights))
    increments=[];previous=0
    for n in ascending:
        increments.append((0,n-previous));previous=n
    assert tuple(increments)==target,('Ferrers transpose',source,target,increments)
    return {'source':fmt(source),'source_word':sw,'conjugate':fmt(target),'conjugate_word':tw,
            'reverse_exchange':transformed,'ferrers_increment_identity':True}

def save(path,record):
    path=Path(path)
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(record,indent=2)+'\n')
