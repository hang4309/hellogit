"""Independent named one-step/affine/DFA review for one frozen O/T5 manuscript.

No SG evaluator, recursive game expansion, parameter enumeration, project import,
author checker, old mathematical program, or CI invocation occurs here.
"""
from pathlib import Path
from fractions import Fraction
from itertools import combinations
import ast, hashlib, json, re

BASE = Path('/workspace/scratch/e844b1884790/q30_o_review')
PAPER = BASE/'inputs/frozen/CRIM4_Q_D4_O_TERMINAL_REPLY.md'
EXPECTED_PAPER = '50760575ade89e4663358b1143f1291f8bf274f3b5c8b96e344b9ab88f41e206'
SOURCE_HASHES = {
    'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
    'CRIM4_Q_D4_CGAP_OBSTRUCTION.md':'b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1',
    'CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md':'1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973',
    'CRIM4_Q_ORIGINAL_D4_REDUCTION.md':'e4b3f8b5a7e516e3fc0c746f97b63fd6b13ce7455e0e6d63de127651a02cc6f2',
}
def sha(raw): return hashlib.sha256(raw).hexdigest()
assert sha(PAPER.read_bytes()) == EXPECTED_PAPER
for filename, expected in SOURCE_HASHES.items():
    assert sha((BASE/'inputs/accepted'/filename).read_bytes()) == expected
text = PAPER.read_text()

# Parse only the two literal DFA data assignments. No old function is evaluated.
dfa_ast = ast.parse((BASE/'inputs/accepted/crim4_family_automaton_check.py').read_text())
assignments = {n.targets[0].id:n.value for n in dfa_ast.body if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name)}
trans = ast.literal_eval(assignments['TRANSITIONS'])
accept_node = assignments['ACCEPTING']
assert isinstance(accept_node,ast.Call) and isinstance(accept_node.func,ast.Name) and accept_node.func.id=='frozenset' and len(accept_node.args)==1 and not accept_node.keywords
accepting = ast.literal_eval(accept_node.args[0])
assert len(trans)==17 and all(len(row)==2 and all(type(x) is int and 0<=x<17 for x in row) for row in trans)
assert accepting == {0,1,2,4,10,14,16}
def walk(start, word):
    state=start
    for letter in word:
        assert letter in 'EN'
        state=trans[state][0 if letter=='E' else 1]
    return state

# Affine coordinates are exact pairs (coefficient of d, constant).
def affine(node):
    if isinstance(node,ast.Constant) and type(node.value) is int: return (0,node.value)
    if isinstance(node,ast.Name) and node.id=='d': return (1,0)
    if isinstance(node,ast.UnaryOp) and isinstance(node.op,ast.USub):
        a,b=affine(node.operand);return (-a,-b)
    if isinstance(node,ast.BinOp) and isinstance(node.op,(ast.Add,ast.Sub)):
        x,y=affine(node.left),affine(node.right)
        sign=1 if isinstance(node.op,ast.Add) else -1
        return (x[0]+sign*y[0],x[1]+sign*y[1])
    raise AssertionError(('unsupported affine syntax',ast.dump(node)))
def composition(expression):
    node=ast.parse(expression.strip('` '),mode='eval').body
    assert isinstance(node,ast.Tuple)
    result=tuple(affine(x) for x in node.elts)
    canonical(result)
    return result
def positive(x): return x[0]>=0 and 3*x[0]+x[1]>0
def nonnegative(x): return x[0]>=0 and 3*x[0]+x[1]>=0
def canonical(c):
    assert c and positive(c[0]) and all(nonnegative(x) for x in c)
def add(x,y): return (x[0]+y[0],x[1]+y[1])
def literal_move(parent,label):
    canonical(parent)
    a=list(parent)
    if label=='drop':
        a.pop()
    elif re.fullmatch(r'D[1-9]',label):
        j=int(label[1:])-1
        assert j<len(a) and positive(a[j])
        a[j]=(a[j][0],a[j][1]-1)
        # Only leading zeros are trimmed. This never deletes an internal/final zero.
        while a and a[0]==(0,0): a.pop(0)
    else:
        m=re.fullmatch(r'M([1-9])([1-9])',label);assert m
        j,k=int(m[1])-1,int(m[2])-1
        assert k==j+1 and k<len(a)
        a[j:k+1]=[add(a[j],a[k])]
    result=tuple(a);canonical(result)
    return result
def one_step(parent):
    # This is exactly one legal move from a named parent, never a game-tree walk.
    labels=[f'D{i+1}' for i,x in enumerate(parent) if positive(x)]
    assert all(positive(x) or x==(0,0) for x in parent)
    labels += [f'M{i+1}{i+2}' for i in range(len(parent)-1)] + ['drop']
    return {label:literal_move(parent,label) for label in labels}
def show(c):
    def term(x):
        a,b=x
        if a==0:return str(b)
        assert a==1
        return 'd' + (f'+{b}' if b>0 else str(b) if b<0 else '')
    return '('+','.join(term(x) for x in c)+')'

parent_specs={
    'Z0':'(2,0,0,0,1,d,0)',
    'Z1':'(3,0,0,1,d,0)',
    'F0':'(2,0,0,0,1,d,1,0)',
    'F1':'(3,0,0,1,d,1,0)',
    'E':'(2,1,0,0,d+1,1,0)',
    'T':'(1,1,1,0,0,1,d,1,0)',
}
parents={name:composition(expr) for name,expr in parent_specs.items()}
section_bounds={
    'Z0':('### 2.1 Z0:', '### 2.2 Z1:'),
    'Z1':('### 2.2 Z1:', '## 3. The F0 terminal support'),
    'F0':('## 3. The F0 terminal support', '## 4. The F1 terminal support'),
    'F1':('## 4. The F1 terminal support', '## 5. The support with the even central parameter'),
    'E':('## 5. The support with the even central parameter', '## 6. Complete T table'),
    'T':('## 6. Complete T table', '## 7. Whole-domain DFA profiles'),
}
tables={}
for name,(start,end) in section_bounds.items():
    section=text[text.index(start):text.index(end)]
    table=[]
    for line in section.splitlines():
        if not line.startswith('|'):continue
        fields=[x.strip() for x in line.strip().strip('|').split('|')]
        if not re.fullmatch(r'(?:D[1-9]|M[1-9][1-9]|drop)(?:,(?:D[1-9]|M[1-9][1-9]|drop))*',fields[0]):continue
        assert len(fields)==4
        labels=fields[0].split(',')
        table.append({'labels':labels,'child':composition(fields[1]),'state':int(fields[2]),'reason':fields[3]})
    tables[name]=table

# Whole-domain collision proof; no substitution box is used.
def collision(left,right):
    if len(left)!=len(right):return {'possible':False,'reason':'different tuple lengths'}
    equations=[(x[0]-y[0],x[1]-y[1]) for x,y in zip(left,right)]
    equations=[eq for eq in equations if eq!=(0,0)]
    candidate=None
    for a,b in equations:
        if a==0:
            return {'possible':False,'reason':'nonzero constant equation','equations':equations}
        root=Fraction(-b,a)
        if candidate is None:candidate=root
        elif candidate!=root:
            return {'possible':False,'reason':'inconsistent exact rational roots','equations':equations}
    if candidate is None:return {'possible':True,'reason':'identically equal'}
    in_domain=candidate.denominator==1 and candidate>=3 and candidate.numerator%2==1
    return {'possible':in_domain,'reason':'unique exact root in domain' if in_domain else 'unique exact root outside odd d>=3','root':str(candidate),'equations':equations}

# Decode every printed profile independently of its claimed transitions.
profiles={}
profile_text=text[text.index('### 7.1 Z0 and Z1'):text.index('## 8. Exact collision')]
current=None
zero_merge_labels={'Z0':'M12,M23,M34,M45','Z1':'M12,M23,M34','F0':'M12,M23,M34,M45','F1':'M12,M23,M34'}
for line in profile_text.splitlines():
    if line.startswith('### 7.1') or line.startswith('### 7.2'):current=None
    if line.startswith('### 7.3 E'):current='E'
    if line.startswith('### 7.4 T'):current='T'
    if not line.startswith('|'):continue
    f=[x.strip() for x in line.strip().strip('|').split('|')]
    if len(f)!=7 or not re.fullmatch('[EN]+',f[1]):continue
    if current is None:
        name,label=f[0].split(' ',1)
        if label=='zero merges':label=zero_merge_labels[name]
    else:name,label=current,f[0]
    key=(name,label)
    assert key not in profiles
    profiles[key]=(f[1],int(f[2]),int(f[3]),int(f[4]),f[5],int(f[6]))

def word_profile(child):
    variables=[i for i,x in enumerate(child) if x[0]!=0]
    assert len(variables)==1
    j=variables[0]
    assert child[j][0]==1
    def fixed_word(c):
        assert all(x[0]==0 and x[1]>=0 for x in c)
        return ''.join('E'*x[1]+'N' for x in c)
    u=fixed_word(child[:j]);v='N'+fixed_word(child[j+1:])
    seed=3+child[j][1]
    assert seed>=0
    q=walk(0,u);r=walk(q,'E'*seed)
    assert walk(r,'EE')==r, ('EE identity failed',show(child),u,seed,r)
    s=walk(r,v)
    return (u,q,seed,r,v,s)

table_records,pair_records,profile_records=[],[],[]
for name,parent in parents.items():
    raw=one_step(parent);table=tables[name]
    covered={}
    generated_groups={}
    for label,child in raw.items():generated_groups.setdefault(child,[]).append(label)
    for row in table:
        key=(name,','.join(row['labels']))
        for label in row['labels']:
            assert label not in covered
            covered[label]=row['child']
            assert raw[label]==row['child'], ('wrong literal child',name,label,show(raw[label]),show(row['child']))
        assert set(generated_groups[row['child']])==set(row['labels'])
        derived=word_profile(row['child'])
        assert profiles[key]==derived, ('printed profile mismatch',key,profiles[key],derived)
        assert derived[-1]==row['state']
        profile_records.append({'parent':name,'operations':row['labels'],'child':show(row['child']),'u':derived[0],'q':derived[1],'seed_exponent_at_d3':derived[2],'r_EE_fixed':derived[3],'v':derived[4],'final_state':derived[5],'is_P':derived[5] in accepting})
    assert raw==covered and len(generated_groups)==len(table)
    for left,right in combinations(table,2):
        result=collision(left['child'],right['child'])
        assert not result['possible'],('unlisted collision',name,left,right,result)
        pair_records.append({'parent':name,'left':','.join(left['labels']),'right':','.join(right['labels']),**result})
    table_records.append({'parent':name,'tuple':show(parent),'raw_operations':len(raw),'distinct_children':len(table),'P_children':sum(row['state'] in accepting for row in table),'pair_obligations':len(table)*(len(table)-1)//2,'all_named_operations':[{'operation':label,'child':show(child)} for label,child in raw.items()]})
assert len(profile_records)==len(profiles)==48 and len(pair_records)==180
assert sum(r['raw_operations'] for r in table_records)==68
assert sum(r['P_children'] for r in table_records)==41

accepted={
    'Cgap':composition('(1,1,0,0,1,d,1)'),
    'Wj':composition('(2,1,0,0,d,1)'),
}
# These are accepted source contracts, not inferred from N states or old code.
reply_specs={
    ('F0','M78,drop'):('D7','Z0'),
    ('F1','M67,drop'):('D6','Z1'),
    ('E','M67,drop'):('D5','Wj'),
    ('T','D1'):('drop','Cgap'),
    ('T','D3'):('M12','F0'),
    ('T','M23'):('M12','F1'),
    ('T','M67'):('M12','E'),
}
established=dict(accepted)
reply_records=[]
mex_certificates=[]
for name in ['Z0','Z1','F0','F1','E','T']:
    rows=tables[name]
    assert any(row['state'] in accepting for row in rows)
    excluded=[]
    for row in rows:
        key=(name,','.join(row['labels']))
        if row['state'] in accepting:
            assert key not in reply_specs
            excluded.append({'operations':row['labels'],'reason':'SG zero from accepting DFA state'})
        else:
            reply,target=reply_specs[key]
            assert target in established,('dependency not yet proved',name,target)
            actual=literal_move(row['child'],reply)
            assert actual==established[target],('incorrect reply',key,reply,show(actual),target)
            reply_records.append({'parent':name,'operations':row['labels'],'source':show(row['child']),'reply':reply,'target':target,'target_tuple':show(actual),'target_value':1,'domain':'all odd d>=3'})
            excluded.append({'operations':row['labels'],'reason':'has literal SG-one option; therefore cannot have SG one','target':target})
    # A complete finite symbolic certificate: zero present, each option excludes one.
    # No exact SG value is computed for any child or any numeric position.
    mex_certificates.append({'family':name,'domain':'all odd d>=3','zero_present':True,'all_options_exclude_one':excluded,'logical_mex_conclusion':'G('+name+')=1'})
    established[name]=parents[name]
assert len(reply_records)==7

O=composition('(1,1,1,0,0,1,d,1,1)')
H=composition('(1,1,1,0,1,1,d,1,1)')
Send=composition('(1,1,0,1,1,d,1,1)')
R=composition('(1,1,1,0,1,1,d,1)')
assert literal_move(O,'D9')==parents['T']
assert literal_move(H,'D5')==O
assert literal_move(H,'D1')==Send
assert literal_move(H,'drop')==R
residual={'S_end!=1','O!=1','R!=1'}-{'O!=1'}
assert residual=={'S_end!=1','R!=1'}

# Literal textual contracts supplement the manual source/domain/dependency reading.
cgap_source=(BASE/'inputs/accepted/CRIM4_Q_D4_CGAP_OBSTRUCTION.md').read_text()
wj_source=(BASE/'inputs/accepted/CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md').read_text()
old_h=(BASE/'inputs/accepted/CRIM4_Q_ORIGINAL_D4_REDUCTION.md').read_text()
assert 'C_d=(1,1,0,0,1,d,1)' in cgap_source and 'G(C_d)=1' in cgap_source
assert 'Wj_d&=(2,1,0,0,d,1)' in wj_source and 'G(Wv_d)=G(Wj_d)=G(Wp_d)=1' in wj_source
assert 'G(S_d)\\ne1,\\quad G(O_d)\\ne1,\\quad G(R_d)\\ne1.' in old_h
result={
    'frozen_manuscript_sha256':EXPECTED_PAPER,
    'accepted_checkpoint':'629f24039300527772a9952a8ee9517f85623701',
    'accepted_source_sha256':SOURCE_HASHES,
    'method':'exact affine named one-step tables, complete pair equations, literal DFA seed/EE/tail identities, legal replies and ordered mex certificates',
    'domain':'arbitrary odd integer d>=3; d=3 is the literal DFA seed, not a sampled SG value',
    'table_records':table_records,
    'all_domain_collision_records':pair_records,
    'all_printed_DFA_profiles':profile_records,
    'literal_positive_replies':reply_records,
    'ordered_mex_certificates':mex_certificates,
    'O_reply':{'source':show(O),'operation':'D9','target':show(parents['T']),'target_value':1,'conclusion':'G(O)!=1; no exact O value'},
    'H_residual':{'source':show(H),'O_child_operation':'D5','S_end_child_operation':'D1 with leading-zero trimming','R_child_operation':'drop','accepted_old_conditions':['S_end!=1','O!=1','R!=1'],'new_conditions':sorted(residual),'claim':'H=1 iff S_end!=1 and R!=1; neither remaining condition is asserted'},
    'summary':{'families':6,'raw_operations':68,'distinct_rows':48,'P_rows':41,'all_domain_pairs':180,'seed_EE_tail_profiles':48,'non_P_rows_with_literal_one_reply':7,'O_reply_checked':True,'H_local_edges_checked':3,'parameter_sweep':False,'SG_evaluation':False,'recursive_game_expansion':False,'old_program_execution':False,'author_checker_or_output_read':False,'new_Verifier_verdict_read':False,'new_mathematical_run_count':1},
}
(BASE/'EVIDENCE_O.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result['summary'],indent=2))
print('Exact O/T5 one-step, collision, DFA, reply and residual obligations verified.')
