"""Independent exact one-layer review of the frozen odd-I two-value reduction.

Only the named I parent is fully expanded. Literal replies and named boundary
identities are checked individually. No SG evaluation or game-tree recursion.
"""
from pathlib import Path
from fractions import Fraction
from itertools import combinations
import ast,hashlib,json,re

BASE=Path('/workspace/scratch/e844b1884790/q30_iodd_two_review')
PAPER=BASE/'inputs/frozen/CRIM4_Q_FIVE_LEFT_ODD_I_TWO_REDUCTION.md'
PHASH='0073c2bfdf848d87b86acd8457d68aea7e986896b5a0dafd3dff3a3546402fd9'
def sha(raw):return hashlib.sha256(raw).hexdigest()
assert sha(PAPER.read_bytes())==PHASH
sources=json.loads((BASE/'ACCEPTED_SOURCE_READS.json').read_text())
for r in sources:assert sha((BASE/'inputs/accepted'/Path(r['path']).name).read_bytes())==r['expected']
paper=PAPER.read_text()

# The old source is parsed only for literal data assignments.
tree=ast.parse((BASE/'inputs/accepted/crim4_family_automaton_check.py').read_text())
assign={n.targets[0].id:n.value for n in tree.body if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name)}
trans=ast.literal_eval(assign['TRANSITIONS']);node=assign['ACCEPTING']
assert isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id=='frozenset' and len(node.args)==1 and not node.keywords
accept=ast.literal_eval(node.args[0])
assert len(trans)==17 and all(len(row)==2 and all(type(q) is int and 0<=q<17 for q in row) for row in trans)
assert accept=={0,1,2,4,10,14,16}
def delta(q,word):
    for char in word:
        assert char in 'EN'
        q=trans[q][0 if char=='E' else 1]
    return q

# Coordinates are exact affine pairs (coefficient of d, constant).
def affine(node):
    if isinstance(node,ast.Constant) and type(node.value) is int:return 0,node.value
    if isinstance(node,ast.Name) and node.id=='d':return 1,0
    if isinstance(node,ast.BinOp) and isinstance(node.op,(ast.Add,ast.Sub)):
        a,b=affine(node.left);c,e=affine(node.right)
        sign=1 if isinstance(node.op,ast.Add) else -1
        return a+sign*c,b+sign*e
    raise AssertionError(ast.dump(node))
def positive(x):return x[0]>=0 and 3*x[0]+x[1]>0
def canonical(c):assert c and positive(c[0]) and all(a>=0 and 3*a+b>=0 for a,b in c)
def tup(expr):
    node=ast.parse(expr,mode='eval').body;assert isinstance(node,ast.Tuple)
    c=tuple(affine(x) for x in node.elts);canonical(c);return c
def show(c):
    result=[]
    for a,b in c:
        assert a in (0,1)
        result.append(str(b) if a==0 else 'd'+(f'+{b}' if b>0 else str(b) if b<0 else ''))
    return '('+','.join(result)+')'
def move(c,label):
    canonical(c);v=list(c)
    if label=='drop':v.pop()
    elif re.fullmatch('D[1-9]',label):
        j=int(label[1:])-1;assert j<len(v) and positive(v[j])
        a,b=v[j];v[j]=(a,b-1)
        while v and v[0]==(0,0):v.pop(0)
    else:
        m=re.fullmatch(r'M([1-9])([1-9])',label);assert m
        j,k=int(m[1])-1,int(m[2])-1;assert k==j+1 and k<len(v)
        v[j:k+1]=[(v[j][0]+v[k][0],v[j][1]+v[k][1])]
    result=tuple(v);canonical(result);return result

I=tup('(1,1,1,1,1,d,1)')
assert all(positive(x) for x in I)
# Exactly the one requested complete table; descendants are never expanded.
labels=[f'D{i+1}' for i in range(len(I))]+[f'M{i+1}{i+2}' for i in range(len(I)-1)]+['drop']
generated={label:move(I,label) for label in labels}
section=paper[paper.index('## 2. All fourteen legal operations'):paper.index('## 3. The exact mex reduction')]
rows={}
for line in section.splitlines():
    if not line.startswith('|'):continue
    f=[x.strip() for x in line.strip().strip('|').split('|')]
    label=f[0]
    if label=='D1, followed by leading-zero trimming':label='D1'
    if label not in labels:continue
    assert len(f)==4 and label not in rows
    match=re.search(r'\([^()]+\)',f[1]);assert match
    rows[label]={'child':tup(match[0]),'state':int(f[2]),'text':f[3]}
assert set(rows)==set(generated)
for label in labels:assert rows[label]['child']==generated[label],('wrong row',label)
assert len(set(generated.values()))==14

def collision(x,y):
    if len(x)!=len(y):return {'possible':False,'reason':'different lengths'}
    equations=[(a-c,b-e) for (a,b),(c,e) in zip(x,y) if (a,b)!=(c,e)]
    root=None
    for a,b in equations:
        if not a:return {'possible':False,'reason':'nonzero constant equation','equations':equations}
        candidate=Fraction(-b,a)
        if root is None:root=candidate
        elif root!=candidate:return {'possible':False,'reason':'inconsistent rational roots','equations':equations}
    if root is None:return {'possible':True,'reason':'affine identity'}
    allowed=root.denominator==1 and root>=3 and root.numerator%2==1
    return {'possible':allowed,'reason':'root in domain' if allowed else 'root outside odd d>=3','root':str(root),'equations':equations}
pairs=[]
for left,right in combinations(labels,2):
    result=collision(generated[left],generated[right]);assert not result['possible'],(left,right,result)
    pairs.append({'left':left,'right':right,**result})
assert len(pairs)==91

printed={}
section=paper[paper.index('## 5. Uniform DFA identities'):paper.index('## 6. What an eventual I=2')]
for line in section.splitlines():
    if not line.startswith('|'):continue
    f=[x.strip() for x in line.strip().strip('|').split('|')]
    if len(f)!=7 or f[0] not in labels:continue
    assert f[0] not in printed
    printed[f[0]]=(f[1],int(f[2]),int(f[3]),int(f[4]),f[5],int(f[6]))
assert set(printed)==set(labels)
def profile(c):
    variable=[j for j,(a,b) in enumerate(c) if a];assert len(variable)==1
    j=variable[0];assert c[j][0]==1
    def fixed_word(seq):
        assert all(a==0 and b>=0 for a,b in seq)
        return ''.join('E'*b+'N' for a,b in seq)
    u=fixed_word(c[:j]);v='N'+fixed_word(c[j+1:]);seed=3+c[j][1]
    assert seed>=0
    q=delta(0,u);r=delta(q,'E'*seed);assert delta(r,'EE')==r
    return u,q,seed,r,v,delta(r,v)
profiles=[]
for label in labels:
    derived=profile(generated[label]);assert derived==printed[label],('profile mismatch',label,derived,printed[label])
    assert derived[-1]==rows[label]['state']
    profiles.append({'operation':label,'child':show(generated[label]),'u':derived[0],'q':derived[1],'seed_exponent_at_d3':derived[2],'r_EE_fixed':derived[3],'v':derived[4],'state':derived[5],'P':derived[5] in accept})
assert {label for label in labels if rows[label]['state'] in accept}=={'D1','drop'}

targets={
 'SecondZero':tup('(1,1,0,1,d,1)'),
 'LastLeftMerge':tup('(1,1,2,d,1)'),
 'FourEvenRow':tup('(1,1,1,1,d+1)'),
}
reply_specs={'D4':('D1','SecondZero'),'M45':('D1','LastLeftMerge'),'M56':('drop','FourEvenRow'),'M67':('D1','FourEvenRow')}
replies=[]
for row,(reply,target) in reply_specs.items():
    assert move(generated[row],reply)==targets[target]
    replies.append({'I_operation':row,'source':show(generated[row]),'reply':reply,'target':show(targets[target]),'accepted_target_contract':target,'accepted_target_value':2,'conclusion':'source !=2, no exact source value'})

direct_contracts={
 'D3':(tup('(1,1,0,1,1,d,1)'),'>=3','accepted short A'),
 'D5':(tup('(1,1,1,1,0,d,1)'),1,'accepted D6 short interface'),
 'D7':(tup('(1,1,1,1,1,d,0)'),1,'accepted odd terminal-zero'),
 'M23':(tup('(1,2,1,1,d,1)'),1,'accepted M34 short interface'),
}
for row,(target,value,contract) in direct_contracts.items():assert generated[row]==target
even_five=tup('(1,1,1,1,1,d-1,1)');assert generated['D6']==even_five
# Exact domain transformation: d=3+2k gives c=2+2k, d=5+2k gives c=4+2k.
even_five_full_domain=(2,2);even_five_restricted_domain=(2,4);four_even_domain=(2,4)
assert even_five_full_domain[1]<4 and even_five_restricted_domain[1]>=4
assert four_even_domain[0]%2==0 and four_even_domain[1]%2==0 and four_even_domain[1]>0
Kstar=tuple((0,3*a+b) for a,b in even_five)
S7=tup('(1,1,1,1,1,1,1)')
assert Kstar==tup('(1,1,1,1,1,2,1)') and Kstar!=S7
assert move(Kstar,'D6')==S7  # Fixed identity only, no S7 value is computed.

residuals={'U':tup('(1,0,1,1,1,d,1)'),'V':tup('(2,1,1,1,d,1)'),'W':tup('(1,1,2,1,d,1)')}
assert generated['D2']==residuals['U'] and generated['M12']==residuals['V'] and generated['M34']==residuals['W']
assert rows['D1']['state'] in accept and generated['D7']==direct_contracts['D7'][0]
classification={}
for domain in ['odd d>=5','d=3']:
    kinds={}
    for label in labels:
        if label in {'D1','drop'}:kind='exact zero'
        elif label in reply_specs:kind='has exact value-two option; avoids two'
        elif label in direct_contracts:kind='accepted direct value or lower bound; avoids two'
        elif label=='D6':kind='accepted exact one' if domain=='odd d>=5' else 'unresolved Kstar'
        else:kind='unresolved U/V/W'
        kinds[label]=kind
    unknown={k for k,v in kinds.items() if v.startswith('unresolved')}
    assert unknown==({'D2','M12','M34'} if domain=='odd d>=5' else {'D2','M12','M34','D6'})
    classification[domain]=kinds

L=tup('(1,1,1,2,1,d,1)');R=tup('(1,1,1,0,1,1,d,1)')
LR_edges=[]
for name,parent,label in [('L',L,'D4'),('R',R,'M34'),('R',R,'M45')]:
    assert move(parent,label)==I
    LR_edges.append({'source_name':name,'source':show(parent),'operation':label,'target':show(I),'conditional_conclusion':'if G(I)=2 then G('+name+')!=2'})
logical={
 'unconditional_lower_bound':{'I_zero_option':'D1','I_one_option':'D7','conclusion':'G(I)>=2 for all odd d>=3'},
 'odd_d_ge_5':{'I_equals_two_iff_all_not_two':['U','V','W'],'I_not_two_iff_some_equals_two':['U','V','W']},
 'd_3':{'I_equals_two_iff_all_not_two':['U_3','V_3','W_3','Kstar'],'I_not_two_iff_some_equals_two':['U_3','V_3','W_3','Kstar']},
 'if_any_residual_is_two':'actual options 0,1,2 imply G(I)>=3; no residual value is assigned',
 'L_R_implication':'conditional on I=2 only, not on I>=2',
}
result={
 'frozen_manuscript_sha256':PHASH,'accepted_checkpoint':'629f24039300527772a9952a8ee9517f85623701','accepted_source_bindings':sources,
 'complete_I_table':[{'operation':label,'child':show(generated[label]),'state':rows[label]['state']} for label in labels],
 'all_domain_pairs':pairs,'all_printed_DFA_profiles':profiles,'four_value_two_reply_edges':replies,
 'direct_contracts':{row:{'tuple':show(t),'accepted_value':v,'source':s} for row,(t,v,s) in direct_contracts.items()},
 'classification':classification,'logical_results':logical,'three_conditional_L_R_edges':LR_edges,
 'boundary':{'Kstar':show(Kstar),'Kstar_is_not_S7':True,'Kstar_D6_is_S7':True,'Kstar_value_not_assigned':True,'S7_standalone_contract':'only S7!=1, no exact value imported','even_five_c_on_d3_plus_2k':even_five_full_domain,'even_five_c_on_d5_plus_2k':even_five_restricted_domain,'FourEven_c_on_d3_plus_2k':four_even_domain},
 'summary':{'complete_tables':1,'raw_operations':14,'distinct_rows':14,'exact_all_domain_pair_obligations':91,'seed_EE_tail_profiles':14,'P_rows':2,'value_two_reply_edges':4,'conditional_L_R_edges':3,'fixed_Kstar_to_S7_identity':1,'I_lower_bound':'>=2','I_exact_value_proved':False,'L_or_R_no_two_proved_unconditionally':False,'residual_count_odd_d_ge_5':3,'residual_count_d3':4,'SG_evaluation':False,'recursive_game_expansion':False,'parameter_sweep':False,'old_math_program_run':False,'working_source_read':False,'author_program_output_manifest_read':False,'new_Verifier_verdict_read':False,'new_mathematical_checker_runs':1},
}
(BASE/'EVIDENCE_I_TWO.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result['summary'],indent=2))
print('Exact I lower-bound and residual obligations verified; no residual condition or I=2 theorem is asserted.')
