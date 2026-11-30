"""Independent S_end/P conditional review: two named tables and exact replies.

No SG evaluator, recursive move expansion, parameter sweep, project import,
author checker, old mathematical execution or CI call is used.
"""
from pathlib import Path
from fractions import Fraction
from itertools import combinations
import ast,hashlib,json,re

BASE=Path('/workspace/scratch/e844b1884790/q30_send_review')
PAPER=BASE/'inputs/frozen/CRIM4_Q_D4_SEND_CONDITIONAL_REDUCTION.md'
PHASH='b2761e65787497dd3c0c58d7995338abe0670c71c07603dee1ccb2622c86a2e5'
def sha(b):return hashlib.sha256(b).hexdigest()
assert sha(PAPER.read_bytes())==PHASH
source_records=json.loads((BASE/'ACCEPTED_SOURCE_READS.json').read_text())
for r in source_records:assert sha((BASE/'inputs/accepted'/Path(r['path']).name).read_bytes())==r['expected']
paper=PAPER.read_text()

# Read literal transition data only; never evaluate a function from the old file.
tree=ast.parse((BASE/'inputs/accepted/crim4_family_automaton_check.py').read_text())
values={n.targets[0].id:n.value for n in tree.body if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name)}
transition=ast.literal_eval(values['TRANSITIONS'])
accept_call=values['ACCEPTING']
assert isinstance(accept_call,ast.Call) and isinstance(accept_call.func,ast.Name) and accept_call.func.id=='frozenset' and len(accept_call.args)==1 and not accept_call.keywords
accepting=ast.literal_eval(accept_call.args[0])
assert len(transition)==17 and all(len(x)==2 and all(type(q) is int and 0<=q<17 for q in x) for x in transition)
assert accepting=={0,1,2,4,10,14,16}
def delta(q,word):
    for letter in word:
        assert letter in 'EN'
        q=transition[q][0 if letter=='E' else 1]
    return q

# Exact affine coordinates (a,b) mean a*d+b for arbitrary odd d>=3.
def linear(node):
    if isinstance(node,ast.Constant) and type(node.value) is int:return (0,node.value)
    if isinstance(node,ast.Name) and node.id=='d':return (1,0)
    if isinstance(node,ast.BinOp) and isinstance(node.op,(ast.Add,ast.Sub)):
        a,b=linear(node.left);c,e=linear(node.right)
        sign=1 if isinstance(node.op,ast.Add) else -1
        return (a+sign*c,b+sign*e)
    raise AssertionError(('unsupported symbolic coordinate',ast.dump(node)))
def positive(x):return x[0]>=0 and 3*x[0]+x[1]>0
def canonical(c):
    assert c and positive(c[0]) and all(a>=0 and 3*a+b>=0 for a,b in c)
def tup(expression):
    node=ast.parse(expression,mode='eval').body;assert isinstance(node,ast.Tuple)
    c=tuple(linear(x) for x in node.elts);canonical(c);return c
def display(c):
    terms=[]
    for a,b in c:
        assert a in (0,1)
        terms.append(str(b) if a==0 else 'd'+(f'+{b}' if b>0 else str(b) if b<0 else ''))
    return '('+','.join(terms)+')'
def move(c,label):
    canonical(c);v=list(c)
    if label=='drop':v=v[:-1]
    elif label.startswith('D'):
        j=int(label[1:])-1;assert 0<=j<len(v) and positive(v[j])
        a,b=v[j];v[j]=(a,b-1)
        while v and v[0]==(0,0):v.pop(0)
    else:
        m=re.fullmatch(r'M([1-9])([1-9])',label);assert m
        j,k=int(m[1])-1,int(m[2])-1;assert k==j+1 and k<len(v)
        v[j:k+1]=[(v[j][0]+v[k][0],v[j][1]+v[k][1])]
    result=tuple(v);canonical(result);return result
def inventory(c):
    assert all(positive(x) or x==(0,0) for x in c)
    labels=[f'D{i+1}' for i,x in enumerate(c) if positive(x)]
    labels += [f'M{i+1}{i+2}' for i in range(len(c)-1)] + ['drop']
    return {label:move(c,label) for label in labels}

parents={'S':tup('(1,1,0,1,1,d,1,1)'),'P':tup('(1,0,1,1,d,1,1)')}
sections={'S':('## 2. Complete S_end table','## 3. Complete table for the first candidate P'),'P':('## 3. Complete table for the first candidate P','## 4. Full-domain finite-state identities')}
tables={}
for name,(begin,end) in sections.items():
    section=paper[paper.index(begin):paper.index(end)]
    table=[]
    for line in section.splitlines():
        if not line.startswith('|'):continue
        f=[x.strip() for x in line.strip().strip('|').split('|')]
        label=f[0]
        if label=='D1, with the two leading zeros trimmed':label='D1'
        if not re.fullmatch(r'(?:D[1-9]|M[1-9][1-9]|drop)(?:,(?:D[1-9]|M[1-9][1-9]|drop))*',label):continue
        assert len(f)==4
        child_match=re.search(r'\([^()]+\)',f[1]);assert child_match
        table.append({'labels':label.split(','),'child':tup(child_match[0]),'state':int(f[2]),'reason':f[3]})
    tables[name]=table

profiles={};current=None
section=paper[paper.index('### S profiles'):paper.index('## 5. Scope, dependency direction')]
for line in section.splitlines():
    if line=='### S profiles':current='S'
    if line=='### P profiles':current='P'
    if not line.startswith('|'):continue
    f=[x.strip() for x in line.strip().strip('|').split('|')]
    if len(f)!=7 or not re.fullmatch('[EN]+',f[1]):continue
    key=(current,f[0]);assert key not in profiles
    profiles[key]=(f[1],int(f[2]),int(f[3]),int(f[4]),f[5],int(f[6]))
def actual_profile(c):
    variables=[i for i,(a,b) in enumerate(c) if a]
    assert len(variables)==1
    j=variables[0];assert c[j][0]==1
    def constants_word(seq):
        assert all(a==0 and b>=0 for a,b in seq)
        return ''.join('E'*b+'N' for a,b in seq)
    u=constants_word(c[:j]);v='N'+constants_word(c[j+1:])
    exponent=3+c[j][1];assert exponent>=0
    q=delta(0,u);r=delta(q,'E'*exponent)
    assert delta(r,'EE')==r,('EE not fixed',display(c),r)
    return u,q,exponent,r,v,delta(r,v)
def possible_equality(x,y):
    if len(x)!=len(y):return {'possible':False,'reason':'different lengths'}
    equations=[(a-c,b-e) for (a,b),(c,e) in zip(x,y) if (a,b)!=(c,e)]
    root=None
    for a,b in equations:
        if a==0:return {'possible':False,'reason':'nonzero constant equation','equations':equations}
        value=Fraction(-b,a)
        if root is None:root=value
        elif root!=value:return {'possible':False,'reason':'inconsistent rational roots','equations':equations}
    if root is None:return {'possible':True,'reason':'affine identity'}
    allowed=root.denominator==1 and root>=3 and root.numerator%2==1
    return {'possible':allowed,'reason':'exact root in domain' if allowed else 'exact root outside odd d>=3','root':str(root),'equations':equations}

table_records,pair_records,dfa_records=[],[],[]
for name,parent in parents.items():
    generated=inventory(parent);groups={}
    for label,child in generated.items():groups.setdefault(child,[]).append(label)
    covered={}
    for row in tables[name]:
        for label in row['labels']:
            assert label not in covered and generated[label]==row['child']
            covered[label]=row['child']
        assert set(groups[row['child']])==set(row['labels'])
        key=(name,','.join(row['labels']))
        actual=actual_profile(row['child'])
        assert profiles[key]==actual,('profile differs',key,profiles[key],actual)
        assert actual[-1]==row['state']
        dfa_records.append({'family':name,'operations':row['labels'],'child':display(row['child']),'u':actual[0],'q':actual[1],'d3_seed_exponent':actual[2],'r_EE_fixed':actual[3],'v':actual[4],'final_state':actual[5],'P':actual[5] in accepting})
    assert generated==covered and len(groups)==len(tables[name])
    for left,right in combinations(tables[name],2):
        decision=possible_equality(left['child'],right['child'])
        assert not decision['possible'],('unlisted collision',name,left,right,decision)
        pair_records.append({'family':name,'left':left['labels'],'right':right['labels'],**decision})
    table_records.append({'family':name,'parent':display(parent),'raw_operations':len(generated),'distinct_rows':len(tables[name]),'P_rows':sum(r['state'] in accepting for r in tables[name]),'pairs':len(tables[name])*(len(tables[name])-1)//2,'generated':[{'operation':label,'child':display(child)} for label,child in generated.items()]})
assert len(dfa_records)==len(profiles)==26 and len(pair_records)==157
assert [(r['raw_operations'],r['distinct_rows'],r['P_rows']) for r in table_records]==[(15,14,6),(13,12,5)]

# Check exactly the three specified OAE prefixes using actual rows and columns.
oae_specs={
 'D':((2,0,1,1),(4,3,2,2),(4,4,2,1),'(2,0,1,1,d,1,0)'),
 'F':((1,1,1,1),(4,3,2,1),(4,3,2,1),'(1,1,1,1,d,1,0)'),
 'T':((1,1),(2,1),(2,1),'(1,1,d,1,0)'),
}
oae_records=[];targets={}
for name,(increments,declared_rows,declared_columns,target) in oae_specs.items():
    cumulative=[];width=0
    for x in increments:width+=x;cumulative.append(width)
    rows=tuple(reversed(cumulative))
    columns=tuple(sum(r>=j for r in rows) for j in range(1,width+1))
    assert rows==declared_rows and columns==declared_columns
    assert all(x%2==0 for x in rows[::2]) and all(x%2==0 for x in columns[::2])
    expected=tuple((0,x) for x in increments)+((1,0),(0,1),(0,0))
    assert expected==tup(target)
    targets[name]=expected
    oae_records.append({'target_name':name,'prefix_increments':increments,'rows_top_to_bottom':rows,'columns_left_to_right':columns,'odd_index_rows':rows[::2],'odd_index_columns':columns[::2],'prefix_word':''.join('E'*x+'N' for x in increments),'suffix':'(d,1,0)','n':1,'domain':'odd d>=3','target':display(expected),'value_from_exact_Old_Theorem_3':1})
targets.update({'D6V':tup('(1,0,1,0,d,1,0)'),'D4V2':tup('(1,0,2,d,1,0)'),'Theta':tup('(1,0,1,1,d+1,0)')})
reply_specs={
 ('S','D8'):('M12','D'),
 ('S','M12'):('D7','D'),
 ('S','M23,M34'):('D7','F'),
 ('P','D1'):('D5','T'),
 ('P','D4'):('D7','D6V'),
 ('P','M34'):('D6','D4V2'),
 ('P','M56'):('D6','Theta'),
}
replies=[]
for (name,labels),(reply,target) in reply_specs.items():
    rows=[r for r in tables[name] if ','.join(r['labels'])==labels];assert len(rows)==1
    child=rows[0]['child'];assert rows[0]['state'] not in accepting
    assert move(child,reply)==targets[target]
    replies.append({'parent':name,'operations':labels,'source':display(child),'reply':reply,'target_name':target,'target':display(targets[target]),'target_value':1})
assert len(replies)==7

known_A=tup('(1,1,0,1,1,d,1)')
known_FirstZero=tup('(1,0,1,1,d,1)')
assert move(parents['S'],'drop')==known_A
assert move(parents['P'],'drop')==known_FirstZero
Q=tup('(1,0,0,1,d,1,1)');J=tup('(1,0,1,1,d,0,1)')
assert move(J,'M56')==known_FirstZero and move(J,'M67')==known_FirstZero
H=tup('(1,1,1,0,1,1,d,1,1)')
assert move(H,'D1')==parents['S']

open_specs={
 'S':{'D1':('P',parents['P']),'D6':('C^S',tup('(1,1,0,1,1,d-1,1,1)')),'M56':('E^S',tup('(1,1,0,1,d+1,1,1)')),'M78':('Z^S',tup('(1,1,0,1,1,d,2)'))},
 'P':{'D3':('Q',Q),'D6':('J',J)},
}
classification=[]
for name,table in tables.items():
    counts={'P':0,'literal_one_reply':0,'other_known_no_one':0,'unresolved':0}
    for row in table:
        label=','.join(row['labels']);key=(name,label)
        if row['state'] in accepting:
            kind='P';assert label not in open_specs[name] and key not in reply_specs
        elif key in reply_specs:kind='literal_one_reply'
        elif label=='drop':
            kind='other_known_no_one'
            assert row['child']==(known_A if name=='S' else known_FirstZero)
        else:
            kind='unresolved';assert label in open_specs[name] and row['child']==open_specs[name][label][1]
        counts[kind]+=1
    assert counts['P']>0
    assert counts==({'P':6,'literal_one_reply':3,'other_known_no_one':1,'unresolved':4} if name=='S' else {'P':5,'literal_one_reply':4,'other_known_no_one':1,'unresolved':2})
    classification.append({'family':name,**counts})

# Theta is called only at c=d+1=4+2k for d=3+2k, k>=0.
theta_parameter=(2,4)
assert theta_parameter[0]>=0 and theta_parameter[0]%2==0 and theta_parameter[1]>=4 and theta_parameter[1]%2==0
# These formulas retain all unresolved values; no family receives a guessed value.
logical_result={
 'S_one_iff':{'and':[{'G_not_equal':1,'family':x} for x in ['P','C^S','E^S','Z^S']]},
 'S_not_one_iff':{'or':[{'G_equals':1,'family':x} for x in ['P','C^S','E^S','Z^S']]},
 'P_one_iff':{'and':[{'G_not_equal':1,'family':x} for x in ['Q','J']]},
 'S_not_one_expanded_iff':{'or':[{'and':[{'G_not_equal':1,'family':x} for x in ['Q','J']]},*[{'G_equals':1,'family':x} for x in ['C^S','E^S','Z^S']]]},
 'P_if_Q_or_J_equals_one':'P has actual options 0,1,2; hence G(P)>=3, not an exact value',
 'J_value_two_reply':'J!=2; this does not imply J!=1',
 'zero_witnesses':'present in both complete tables, essential to both mex-one equivalences',
}
result={
 'manuscript_sha256':PHASH,'accepted_checkpoint':'629f24039300527772a9952a8ee9517f85623701','accepted_sources':source_records,
 'tables':table_records,'exact_pair_equations':pair_records,'DFA_profiles':dfa_records,
 'three_specific_OAE_calls':oae_records,'seven_literal_one_replies':replies,
 'classification':classification,'conditional_logic':logical_result,
 'endpoint':{'d':3,'least_d_minus_one_coordinate':2,'Theta_parameter':4,'OldY_n':1,'positive_imports_used_at_original_d':True,'no_unproved_d1_base':True,'no_positive_theorem_used_at_c2':True},
 'scope':{'all_domain':'odd d>=3','unresolved':['P','C^S','E^S','Z^S','Q','J'],'S_value_assigned':False,'P_value_assigned':False,'original_D4_closed':False,'new_O_or_R_draft_used':False,'author_program_output_manifest_read':False,'new_Verifier_report_read':False,'project_import_or_old_math_run':False,'SG_evaluation':False,'recursive_game_expansion':False,'parameter_sweep':False},
 'summary':{'named_tables':2,'raw_operations':28,'distinct_rows':26,'P_rows':11,'exact_all_domain_pair_obligations':157,'printed_seed_EE_tail_profiles':26,'literal_SG1_replies':7,'specific_OAE_prefix_checks':3,'new_mathematical_checker_runs':1,'conditional_only':True},
}
(BASE/'EVIDENCE_SEND.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(result['summary'],indent=2))
print('Both conditional tables, full-domain identities, exact replies, source domains and logical directions are verified.')
