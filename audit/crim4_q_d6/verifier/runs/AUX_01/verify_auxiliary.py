"""Independent finite symbolic verification of eight explicitly named parents.

No SG evaluation, no recursive move expansion, no parameter sampling.
Only the author's frozen mathematical statement is read; no author code or
author execution output is used as evidence. Old code is AST-literal data only.
"""
from pathlib import Path
from fractions import Fraction
import ast
import hashlib
import itertools
import json
import re

ROOT = Path('/workspace/scratch/ed9e1de5dec9/d6_verify')
DOC = ROOT / 'frozen_inputs/CRIM4_Q_SIX_LEFT_D6_TERMINAL_SUPPORTS.md'
EXPECTED = '45b163fbb4c7951a0822659eb09737f31e5b6044fcd5147b267747a67b3e21de'
assert hashlib.sha256(DOC.read_bytes()).hexdigest() == EXPECTED
BODY = DOC.read_text()
MANIFEST = json.loads((ROOT / 'INPUT_HASH_MANIFEST.json').read_text())
for rel, sha in MANIFEST['accepted_sources'].items():
    assert hashlib.sha256((ROOT / 'frozen_inputs/accepted' / rel).read_bytes()).hexdigest() == sha
DFA_SOURCE = ROOT / 'frozen_inputs/accepted/research/crim4_family_automaton_check.py'
T = A = None
for node in ast.parse(DFA_SOURCE.read_text()).body:
    if not isinstance(node, ast.Assign):
        continue
    names = {n.id for n in node.targets if isinstance(n, ast.Name)}
    if 'TRANSITIONS' in names:
        T = ast.literal_eval(node.value)
    if 'ACCEPTING' in names:
        v = node.value
        assert isinstance(v, ast.Call) and isinstance(v.func, ast.Name)
        assert v.func.id == 'frozenset' and len(v.args) == 1 and not v.keywords
        A = frozenset(ast.literal_eval(v.args[0]))
assert len(T) == 17 and all(len(row) == 2 and all(0 <= x < 17 for x in row) for row in T)
assert A == frozenset({0, 1, 2, 4, 10, 14, 16})

def coordinate(s):
    s = s.strip()
    if 'd' not in s:
        return (0, int(s))
    assert re.fullmatch(r'd(?:[+-]\d+)?', s), s
    return (1, int(s[1:] or 0))

def composition(s):
    s = s.strip().strip('`')
    assert s.startswith('(') and s.endswith(')'), s
    return tuple(coordinate(x) for x in s[1:-1].split(','))

def show(x):
    def c(v):
        a, b = v
        if a == 0:
            return str(b)
        assert a == 1
        return 'd' + (('+' + str(b)) if b > 0 else str(b) if b < 0 else '')
    return '(' + ','.join(c(v) for v in x) + ')'

def minimum(c):
    a, b = c
    assert a >= 0
    return 3*a+b

def trim(x):
    while x and x[0] == (0,0):
        x = x[1:]
    assert not x or minimum(x[0]) > 0
    return x

def apply(x, op):
    if op == 'drop':
        assert x
        return x[:-1]
    if op.startswith('D'):
        i = int(op[1:])-1
        assert 0 <= i < len(x) and minimum(x[i]) > 0
        return trim(x[:i] + ((x[i][0],x[i][1]-1),) + x[i+1:])
    match = re.fullmatch(r'M(\d)(\d)',op)
    assert match, op
    i,j = (int(n)-1 for n in match.groups())
    assert 0 <= i < j < len(x) and j == i+1
    return x[:i] + ((x[i][0]+x[j][0],x[i][1]+x[j][1]),) + x[j+1:]

def complete_named_table(x):
    assert all(minimum(c) >= 0 for c in x) and minimum(x[0]) > 0
    ops = [f'D{i+1}' for i,c in enumerate(x) if minimum(c) > 0]
    ops += [f'M{i+1}{i+2}' for i in range(len(x)-1)] + ['drop']
    out = {}
    for op in ops:
        child = apply(x,op)
        out.setdefault(child,[]).append(op)
    return out

def collision(x,y):
    """Solve all coordinate equations over the entire odd d>=3 domain."""
    if len(x) != len(y):
        return None
    solution = None
    for (a,b),(c,e) in zip(x,y):
        slope, intercept = a-c, b-e
        if slope == 0:
            if intercept != 0:
                return None
        else:
            candidate = Fraction(-intercept,slope)
            if solution is not None and solution != candidate:
                return None
            solution = candidate
    if solution is None:
        return 'all-domain identity'
    if solution.denominator == 1 and solution >= 3 and solution.numerator % 2 == 1:
        return int(solution)
    return None

def delta(q, word):
    assert set(word) <= {'E','N'}
    for letter in word:
        q = T[q][letter == 'N']
    return q

def profile(x):
    variable = [i for i,c in enumerate(x) if c[0] != 0]
    assert len(variable) == 1
    i = variable[0]
    assert x[i][0] == 1
    before = ''.join('E'*b+'N' for a,b in x[:i])
    after = 'N'+''.join('E'*b+'N' for a,b in x[i+1:])
    exponent = 3+x[i][1]
    assert exponent >= 0
    q = delta(0,before)
    r = delta(q,'E'*exponent)
    fixed = delta(r,'EE')
    assert fixed == r, (show(x),q,exponent,r,fixed)
    return {'fixed_prefix':before,'q':q,'seed_exponent':exponent,'r':r,
            'EE':fixed,'tail':after,'last_state':delta(r,after)}

def cells(line):
    return [x.strip() for x in line.strip().strip('|').split('|')]

profiles = {}
for line in BODY.splitlines():
    if re.match(r'^\| p\d+ \|',line):
        p,q,e,r,f,tail,last = cells(line)
        profiles[p] = {'q':int(q),'seed_exponent':int(e),'r':int(r),
                       'EE':int(f),'tail':tail.strip('`'),'last_state':int(last)}
assert len(profiles) == 9

PARENTS = {
    'V': '(1,0,1,0,d,1,0)',
    'J': '(2,1,0,d,1,0)',
    'P3': '(3,0,1,0,d,1,0)',
    'P4': '(4,1,0,d,1,0)',
    'T1': '(1,0,1,1,1,0,d,1,0)',
    'T2': '(1,1,1,0,1,0,d,1,0)',
    'T3': '(2,1,1,1,0,d,1,0)',
    'T4': '(1,1,2,1,0,d,1,0)',
}
PARENTS = {name:composition(x) for name,x in PARENTS.items()}
KNOWN = {'OldRect':composition('(2,0,d,1,0)'), 'OldS4':composition('(1,1,1,1,d,1,0)')}

def fixed_oae(word,expected_rows,expected_cols):
    assert word[0] == 'E' and word[-1] == 'N'
    bottom_rows=[]
    width=0
    for letter in word:
        if letter == 'E':
            width += 1
        else:
            bottom_rows.append(width)
    rows=tuple(reversed(bottom_rows))
    cols=tuple(sum(v >= j for v in rows) for j in range(1,width+1))
    assert rows == expected_rows and cols == expected_cols
    assert all(v%2 == 0 for v in rows[::2])
    assert all(v%2 == 0 for v in cols[::2])
    return {'word':word,'rows_top_to_bottom':rows,'columns_left_to_right':cols,
            'odd_indexed_rows_even':True,'odd_indexed_columns_even':True}

oae = {
    'OldRect':fixed_oae('EENN',(2,2),(2,2)),
    'OldS4':fixed_oae('ENENENEN',(4,3,2,1),(4,3,2,1)),
}
suffix = composition('(d,1,0)')
assert composition('(2,0)')+suffix == KNOWN['OldRect']
assert composition('(1,1,1,1)')+suffix == KNOWN['OldS4']
for entry in oae.values():
    entry['suffix'] = show(suffix)
    entry['source'] = 'Old Theorem 3, d odd>=3, n=1 odd>=1'

all_observed = {}
totals = {'families':0,'raw_operations':0,'distinct_children':0,'P_children':0,'N_children':0,'literal_replies':0,'pairwise_collision_obligations':0}
for section,(name,parent) in enumerate(PARENTS.items(),3):
    heading = re.search(r'^## '+str(section)+r'\. '+name+r': `([^`]+)`\s*$',BODY,re.M)
    assert heading and composition(heading.group(1)) == parent
    end = BODY.find('\n## ',heading.end())
    body = BODY[heading.end():end if end != -1 else None]
    stated = re.search(r'There are (\d+) raw operations and (\d+) distinct children: (\d+) P and (\d+) N',body)
    assert stated
    table = complete_named_table(parent)
    comparisons = []
    for left,right in itertools.combinations(table,2):
        answer=collision(left,right)
        assert answer is None,(name,show(left),show(right),answer)
        comparisons.append([show(left),show(right),'no solution in odd d>=3'])
    totals['pairwise_collision_obligations'] += len(comparisons)
    parsed={}
    observed=[]
    countP=countN=0
    for line in body.splitlines():
        if not re.match(r'^\| (?:D\d|M\d|drop)',line):
            continue
        ops_text, child_text, state_text, reason = cells(line)
        ops=ops_text.split(', ')
        child=composition(child_text)
        assert child not in parsed,(name,'duplicate distinct row')
        parsed[child]=ops
        assert child in table and set(ops) == set(table[child]),(name,ops,show(child))
        state,pid = state_text.split(' / ')
        actual=profile(child)
        assert int(state) == actual['last_state']
        assert {k:v for k,v in actual.items() if k != 'fixed_prefix'} == profiles[pid],(name,ops,actual,profiles[pid])
        record={'operations':ops,'child':show(child),'profile_name':pid,'profile':actual}
        if actual['last_state'] in A:
            assert reason == 'P, hence SG 0'
            countP += 1
            record['classification'] = 'P (exact SG 0)'
        else:
            match=re.fullmatch(r'(D\d+|M\d+|drop) to `([^`]+)` = 1 \((\w+)\)',reason)
            assert match,(name,reason)
            reply,target_text,target_name=match.groups()
            target=composition(target_text)
            assert target_name in KNOWN,(name,'unproved or cyclic dependency',target_name)
            assert target == KNOWN[target_name],(name,target_name,show(target))
            assert apply(child,reply) == target,(name,ops,reply)
            countN += 1
            totals['literal_replies'] += 1
            record['classification'] = 'N; no exact positive value inferred from DFA'
            record['reply']={'local_operation':reply,'target_name':target_name,'target':show(target),'source_value':1}
        observed.append(record)
    assert parsed == table,(name,'incomplete or reordered grouped operation list')
    actual_counts=(sum(map(len,table.values())),len(table),countP,countN)
    assert actual_counts == tuple(map(int,stated.groups())),(name,actual_counts,stated.groups())
    assert countP > 0 and countN == sum('reply' in x for x in observed)
    KNOWN[name]=parent
    all_observed[name]={'parent':show(parent),'domain':'d=3+2k, integer k>=0',
                        'raw_operations':actual_counts[0],'distinct_children':actual_counts[1],
                        'P_children':countP,'N_children':countN,'rows':observed,
                        'collision_equation_results':comparisons,
                        'mex_obligation':'zero occurs; every remaining option has a legal option of value one; hence no option has value one'}
    totals['families'] += 1
    totals['raw_operations'] += actual_counts[0]
    totals['distinct_children'] += actual_counts[1]
    totals['P_children'] += countP
    totals['N_children'] += countN
    print(json.dumps({'family':name,'raw_operations':actual_counts[0],'distinct_children':actual_counts[1],
                      'P_children':countP,'N_children':countN,'all_domain_collision_pairs':len(comparisons),
                      'reply_targets':[r['reply']['target_name'] for r in observed if 'reply' in r]},sort_keys=True))

assert totals == {'families':8,'raw_operations':100,'distinct_children':80,'P_children':70,'N_children':10,'literal_replies':10,'pairwise_collision_obligations':376}
evidence={'input_draft_sha256':EXPECTED,'accepted_commit':MANIFEST['accepted_commit'],
          'accepted_source_hashes':MANIFEST['accepted_sources'],'dfa_accepting':sorted(A),
          'scope':'Exactly eight named complete one-step symbolic tables; no parameter instantiation sweep or SG evaluation',
          'oae_calls':oae,'families':all_observed,'totals':totals,
          'dependency_order':['OldRect','OldS4']+list(PARENTS)}
(ROOT/'auxiliary_observations.json').write_text(json.dumps(evidence,indent=2)+'\n')
print(json.dumps({'verified_obligations':totals,'source_calls':'Old Theorem 3 only; d unchanged odd>=3; n=1',
                  'uniformity':'Each seed exponent is 3+b and the reached state is fixed by EE; exact identity for all d=3+2k.'},sort_keys=True))
