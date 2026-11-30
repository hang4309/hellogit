"""Independent revision-1 O=2 residual review. Only O has a complete new table.

No SG evaluator, recursive game expansion, parameter sweep, author program,
old mathematical execution, exploratory B/W/K inventory, or CI is used.
"""
from pathlib import Path
from fractions import Fraction
from itertools import combinations
import ast,hashlib,json,re

BASE=Path('/workspace/scratch/e844b1884790/q30_o_two_review')
PAPER=BASE/'inputs/frozen/CRIM4_Q_D4_O_TWO_REDUCTION.md'
PHASH='7d143218eb5c3f2fd56990aa2af5cfcb38b758885d70f39b3345204433831ebe'
def sha(b):return hashlib.sha256(b).hexdigest()
assert sha(PAPER.read_bytes())==PHASH
sources=json.loads((BASE/'ACCEPTED_SOURCE_READS.json').read_text())
for r in sources:
    folder='accepted' if r.get('commit') else 'accepted_terminal'
    assert sha((BASE/'inputs'/folder/Path(r['path']).name).read_bytes())==r['expected']
paper=PAPER.read_text()

# Strictly literal AST data extraction, never import/execute the old source.
tree=ast.parse((BASE/'inputs/accepted/crim4_family_automaton_check.py').read_text())
assign={n.targets[0].id:n.value for n in tree.body if isinstance(n,ast.Assign) and len(n.targets)==1 and isinstance(n.targets[0],ast.Name)}
trans=ast.literal_eval(assign['TRANSITIONS']);node=assign['ACCEPTING']
assert isinstance(node,ast.Call) and isinstance(node.func,ast.Name) and node.func.id=='frozenset' and len(node.args)==1 and not node.keywords
accept=ast.literal_eval(node.args[0])
assert len(trans)==17 and all(len(row)==2 and all(type(q) is int and 0<=q<17 for q in row) for row in trans)
assert accept=={0,1,2,4,10,14,16}
def delta(q,word):
    for char in word:
        assert char in 'EN';q=trans[q][0 if char=='E' else 1]
    return q

# Affine pairs (a,b) represent a*d+b; canonicality is checked for all d>=3.
def linear(node):
    if isinstance(node,ast.Constant) and type(node.value) is int:return 0,node.value
    if isinstance(node,ast.Name) and node.id=='d':return 1,0
    if isinstance(node,ast.BinOp) and isinstance(node.op,(ast.Add,ast.Sub)):
        a,b=linear(node.left);c,e=linear(node.right);s=1 if isinstance(node.op,ast.Add) else -1
        return a+s*c,b+s*e
    raise AssertionError(ast.dump(node))
def positive(x):return x[0]>=0 and 3*x[0]+x[1]>0
def canonical(c):assert c and positive(c[0]) and all(a>=0 and 3*a+b>=0 for a,b in c)
def tup(expr):
    node=ast.parse(expr,mode='eval').body;assert isinstance(node,ast.Tuple)
    c=tuple(linear(x) for x in node.elts);canonical(c);return c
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

O=tup('(1,1,1,0,0,1,d,1,1)')
labels=[f'D{i+1}' for i,x in enumerate(O) if positive(x)]+[f'M{i+1}{i+2}' for i in range(len(O)-1)]+['drop']
assert len(labels)==16
generated={label:move(O,label) for label in labels}
groups={}
for label,child in generated.items():groups.setdefault(child,[]).append(label)
assert len(groups)==14

section=paper[paper.index('## 2. Complete one-step O table'):paper.index('## 3. One completed no-two row')]
table=[]
for line in section.splitlines():
    if not line.startswith('|'):continue
    f=[x.strip() for x in line.strip().strip('|').split('|')]
    label=f[0]
    if label=='D1 and leading trim':label='D1'
    if not re.fullmatch(r'(?:D[1-9]|M[1-9][1-9]|drop)(?:,(?:D[1-9]|M[1-9][1-9]|drop))*',label):continue
    assert len(f)==4
    # Skip the (d) in names such as U2(d); use the actual tuple with commas.
    expressions=[x for x in re.findall(r'\([^()]+\)',f[1]) if ',' in x]
    assert len(expressions)==1
    table.append({'labels':label.split(','),'child':tup(expressions[0]),'state':int(f[2]),'text':f[3]})
covered={}
for row in table:
    for label in row['labels']:
        assert label not in covered and generated[label]==row['child']
        covered[label]=row['child']
    assert set(groups[row['child']])==set(row['labels'])
assert generated==covered and len(table)==14
assert [v for v in groups.values() if len(v)>1]==[['M34','M45','M56']]

def equality(x,y):
    if len(x)!=len(y):return {'possible':False,'reason':'different lengths'}
    equations=[(a-c,b-e) for (a,b),(c,e) in zip(x,y) if (a,b)!=(c,e)]
    root=None
    for a,b in equations:
        if a==0:return {'possible':False,'reason':'nonzero constant equation','equations':equations}
        candidate=Fraction(-b,a)
        if root is None:root=candidate
        elif root!=candidate:return {'possible':False,'reason':'inconsistent exact rational roots','equations':equations}
    if root is None:return {'possible':True,'reason':'affine identity'}
    allowed=root.denominator==1 and root>=3 and root.numerator%2==1
    return {'possible':allowed,'reason':'root in domain' if allowed else 'root outside odd d>=3','root':str(root),'equations':equations}
pairs=[]
for left,right in combinations(table,2):
    verdict=equality(left['child'],right['child']);assert not verdict['possible']
    pairs.append({'left':left['labels'],'right':right['labels'],**verdict})
assert len(pairs)==91

printed={}
section=paper[paper.index('## 7. Full-domain DFA identities'):paper.index('## 8. Bounded candidate inspection')]
for line in section.splitlines():
    if not line.startswith('|'):continue
    f=[x.strip() for x in line.strip().strip('|').split('|')]
    if len(f)!=7 or not re.fullmatch('[EN]+',f[1]):continue
    assert f[0] not in printed
    printed[f[0]]=(f[1],int(f[2]),int(f[3]),int(f[4]),f[5],int(f[6]))
def profile(c):
    variable=[i for i,(a,b) in enumerate(c) if a];assert len(variable)==1
    j=variable[0];assert c[j][0]==1
    def fixed_word(seq):
        assert all(a==0 and b>=0 for a,b in seq)
        return ''.join('E'*b+'N' for a,b in seq)
    u=fixed_word(c[:j]);v='N'+fixed_word(c[j+1:]);seed=3+c[j][1];assert seed>=0
    q=delta(0,u);r=delta(q,'E'*seed);assert delta(r,'EE')==r
    return u,q,seed,r,v,delta(r,v)
profiles=[]
for row in table:
    name=','.join(row['labels']);actual=profile(row['child'])
    assert actual==printed[name] and actual[-1]==row['state']
    profiles.append({'operations':row['labels'],'child':show(row['child']),'u':actual[0],'q':actual[1],'d3_seed_exponent':actual[2],'r_EE_fixed':actual[3],'v':actual[4],'state':actual[5],'P':actual[5] in accept})
assert len(printed)==len(profiles)==14
assert [r['labels'] for r in table if r['state'] in accept]==[['D1'],['drop']]

T=tup('(1,1,1,0,0,1,d,1,0)')
J=tup('(1,1,1,0,1,d,1,1)')
X42=tup('(1,1,1,1,d,1,1)')
C=tup('(1,1,1,0,0,1,d-1,1,1)')
O_previous=tup('(1,1,1,0,0,1,d-2,1,1)')
H=tup('(1,1,1,0,1,1,d,1,1)')
assert generated['D9']==T
assert generated['M34']==generated['M45']==generated['M56']==J
assert move(J,'M34')==X42
assert generated['D7']==C and move(C,'D7')==O_previous
assert move(H,'D5')==O
core_edges=[
 {'source':show(O),'operation':'D9','target':show(T),'target_value':1,'status':'accepted terminal theorem for odd d>=3'},
 {'source':show(J),'operation':'M34','target':show(X42),'target_value':2,'status':'accepted FourLeftBaseD3 theorem for odd d>=3'},
 {'source':show(C),'operation':'D7','target':show(O_previous),'target_value':'2 only if predecessor O value is established','status':'conditional descending reply'},
 {'source':show(H),'operation':'D5','target':show(O),'target_value':'2 only if O equality is established','status':'conditional original-D4 consequence'},
]

def fixed_word(c):
    assert all(a==0 and b>=0 for a,b in c)
    return ''.join('E'*b+'N' for a,b in c)
def conjugate(c):
    word=fixed_word(c)
    other=''.join('N' if x=='E' else 'E' for x in reversed(word))
    result=[];count=0
    for char in other:
        if char=='E':count+=1
        else:result.append((0,count));count=0
    assert count==0
    result=tuple(result);canonical(result)
    return result,word,other
O1=tup('(1,1,1,0,0,1,1,1,1)')
O1conj,w1,w1c=conjugate(O1)
assert O1conj==tup('(1,1,1,1,3,1,1)')
assert w1=='ENENENNNENENENEN' and w1c=='ENENENENEEENENEN'
assert tuple((0,3*a+b) for a,b in O_previous)==O1
assert all(a>=0 and 3*a+b>=2 for a,b in [C[6]])

K=tup('(1,1,1,0,0,1,d)')
Knext=tup('(1,1,1,0,0,1,d+2)')
assert move(generated['M89'],'drop')==K
assert move(generated['M78'],'M78')==Knext
K1=tup('(1,1,1,0,0,1,1)')
K1conj,wk,wkc=conjugate(K1)
assert K1conj==tup('(1,1,3,1,1)')
assert wk=='ENENENNNENEN' and wkc=='ENENEEENENEN'
endpoint=tup('(1,1,3,2)')
assert move(K1conj,'M45')==endpoint
K_edges=[
 {'source':show(generated['M89']),'operation':'drop','target':show(K),'claim':'if G(K_d)=2 then V89(d)!=2; no K value proved'},
 {'source':show(generated['M78']),'operation':'M78','target':show(Knext),'claim':'if G(K_(d+2))=2 then V78(d)!=2; no K value proved'},
 {'source':show(K1conj),'operation':'M45','target':show(endpoint),'accepted_target_value':2,'claim':'by conjugacy, K1!=2; no exact K1 value'},
]

residual_labels={'D2':'U2','D3':'U3','D6':'U6','D8':'U8','M12':'V12','M23':'V23','M67':'V67','M78':'V78','M89':'V89'}
known_labels={'D1','D9','drop','M34','M45','M56'}
remaining=set(labels)-known_labels
assert remaining==set(residual_labels)|{'D7'} and len(residual_labels)==9
# Rank n=(d-1)/2 changes to n-1 for d-2. This is symbolic induction bookkeeping.
rank=(Fraction(1,2),Fraction(-1,2))
previous_rank=(Fraction(1,2),Fraction(-3,2))
assert (rank[0]-previous_rank[0],rank[1]-previous_rank[1])==(0,1)
logical={
 'unconditional':'O>=2 from actual zero child and accepted T=1; J^O!=2; O1=2; C3!=2; K1!=2',
 'pointwise_odd_d_ge_3':'O_d=2 iff C_d!=2 and all nine noncentral rows differ from 2',
 'pointwise_d3':'C3!=2 is established by C3->O1=2; O3=2 iff the nine noncentral exclusions at d3 hold',
 'pointwise_d_ge_5_limit':'nine exclusions at this d alone do not eliminate C_d; O_(d-2)=2 is a sufficient extra premise, not asserted',
 'global_equivalence':'(for every odd d>=3, O_d=2) iff (for every odd d>=3, all nine noncentral options differ from 2)',
 'global_reverse':'assume all nine inequalities over the entire domain; induct from O1=2 with rank (d-1)/2, use C_d D7->O_(d-2), then complete mex',
 'global_forward':'each named noncentral row is a legal option of a value-two O, so it cannot have value two',
 'no_side_of_global_equivalence_proved':True,
 'K_warning':'K1!=2 refutes only that proposed value-two base, not K_d=2 for odd d>=3 or a claimed central K3 exclusion',
}
result={
 'frozen_revision1_sha256':PHASH,'accepted_checkpoint':'629f24039300527772a9952a8ee9517f85623701','source_bindings':sources,
 'complete_O_table':[{'operations':row['labels'],'child':show(row['child']),'state':row['state']} for row in table],
 'all_domain_pairs':pairs,'printed_DFA_profiles':profiles,'core_edges':core_edges,
 'actual_O1_conjugation':{'source':show(O1),'word':w1,'conjugate':show(O1conj),'conjugate_word':w1c,'accepted_target':'X3(4,2)=2','conclusion':'O1=2'},
 'actual_K1_conjugation':{'source':show(K1),'word':wk,'conjugate':show(K1conj),'conjugate_word':wkc,'accepted_reply_target':show(endpoint),'target_source_domain':'S2 Section 2.4, odd c>=3, call c=3','conclusion':'K1!=2'},
 'three_K_diagnostic_edges':K_edges,'nine_noncentral_residuals':{name:show(generated[label]) for label,name in residual_labels.items()},'logical_scope':logical,
 'summary':{'expanded_complete_tables':1,'raw_operations':16,'distinct_rows':14,'all_domain_pairs':91,'DFA_profiles':14,'P_rows':2,'core_literal_edges':4,'fixed_conjugations':2,'K_edges':3,'pointwise_no_two_conditions':10,'pointwise_d3_unresolved_conditions':9,'global_noncentral_conditions':9,'O_value_at_d1':2,'O_exact_value_at_any_d_ge_3_proved':False,'K1_no_two_proved':True,'author_B_W_K_inventory_certified':False,'SG_evaluation':False,'game_tree_recursion':False,'parameter_sweep':False,'old_math_execution':False,'author_program_output_manifest_read':False,'new_Verifier_verdict_read':False,'earlier_09704_manuscript_read':False,'new_mathematical_checker_runs':1},
}
(BASE/'EVIDENCE_O_TWO.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result['summary'],indent=2))
print('O revision-1 exact residuals, actual O1 base, conditional induction and fixed K1 obstruction verified; O=2 on d>=3 remains unproved.')
