"""Author-only named symbolic proof bookkeeping; no SG evaluator."""
from pathlib import Path
from fractions import Fraction
import argparse, ast, hashlib, json, subprocess
PIN='30f25b37b1f39a9080e8f2e5ce915bb01853c821'
PROOF_SHA='2f4b251fc9b079013973df963b32f37c3a8da6894d59528adf9608e74194ff8b'
SOURCES={
 'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
 'CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md':'1e2e68e2d488a1183a94ac1542b317fb9a781aef5f7704d45fbe1549af036973',
}
DFA=()
ACC=set()
X=(1,0)

def digest(b): return hashlib.sha256(b).hexdigest()

def affine(v): return v if isinstance(v,tuple) else (0,v)
def word(const): return ''.join('E'*v+'N' for v in const)
def run(q,w):
    for ch in w: q=DFA[q][int(ch=='N')]
    return q
def fmt(t):
    def f(v):
        a,b=v
        if not a:return str(b)
        assert a==1
        return 'x'+('+'+str(b) if b>0 else str(b) if b<0 else '')
    return '('+','.join(map(f,t))+')'
def profile(t,lo):
    indexes=[i for i,(a,b) in enumerate(t) if a]
    if not indexes:
        w=word([b for a,b in t]);q=run(0,w)
        return {'word':w,'states':[q],'P':q in ACC}
    assert len(indexes)==1
    k=indexes[0];a,b=t[k];assert a==1 and lo+b>=0
    u=word([b for a,b in t[:k]]);v='N'+word([b for a,b in t[k+1:]])
    q=run(0,u);seed=lo+b;r=run(q,'E'*seed);orbit=[]
    while r not in orbit:
        orbit.append(r);r=run(r,'EE')
    final=[run(r,v) for r in orbit]
    return {'u':u,'q':q,'seed':seed,'run_states':orbit,'EE_images':[run(r,'EE') for r in orbit],'repeat_index':orbit.index(r),'v':v,'states':final,'P':all(q in ACC for q in final),'all_N':all(q not in ACC for q in final)}
def operations(raw,lo):
    t=tuple(map(affine,raw));out=[]
    for i,(a,b) in enumerate(t):
        assert a*lo+b>=0
        if a*lo+b==0:
            assert a==0,'Domain must split when a decrement becomes legal after the endpoint'
            continue
        s=list(t);s[i]=(a,b-1)
        while s and s[0]==(0,0):s.pop(0)
        out.append(('D'+str(i+1),tuple(s)))
    for i in range(len(t)-1):
        a,b=t[i];c,d=t[i+1];out.append(('M'+str(i+1)+str(i+2),t[:i]+((a+c,b+d),)+t[i+2:]))
    out.append(('drop',t[:-1]));return out
def pair(x,y,lo):
    if len(x)!=len(y):return {'status':'impossible:length'}
    candidate=None
    for (a,b),(c,d) in zip(x,y):
        if a==c:
            if b!=d:return {'status':'impossible:constant'}
        else:
            z=Fraction(d-b,a-c)
            if candidate is not None and candidate!=z:return {'status':'impossible:inconsistent'}
            candidate=z
    assert candidate is not None,'Identical rows should be grouped'
    legal=candidate.denominator==1 and candidate>=lo and (candidate-lo)%2==0
    assert not legal,('Unexpected collision',fmt(x),fmt(y),candidate)
    return {'status':'outside_domain','solution':str(candidate)}
def table(name,raw,lo):
    t=tuple(map(affine,raw));ops=operations(t,lo);groups={}
    for op,row in ops:groups.setdefault(row,[]).append(op)
    rs=list(groups);pairs=[{'i':i,'j':j,**pair(rs[i],rs[j],lo)} for i in range(len(rs)) for j in range(i+1,len(rs))]
    return {'name':name,'minimum':lo,'step':2,'parent':fmt(t),'parent_profile':profile(t,lo),'raw_operations':len(ops),'distinct_rows':len(rs),'row_pairs':pairs,'rows':[{'ops':groups[r],'tuple':fmt(r),'affine':r,'profile':profile(r,lo)} for r in rs]}


def edge(name,src,op,target,minimum):
    a=tuple(map(affine,src));b=tuple(map(affine,target))
    generated=dict(operations(a,minimum));assert generated[op]==b,(name,op,fmt(generated[op]),fmt(b))
    return {'name':name,'source':fmt(a),'operation':op,'target':fmt(b),'minimum':minimum,'step':2,'affine_identity':True}

def main():
    global DFA,ACC
    ap=argparse.ArgumentParser()
    ap.add_argument('--repo',type=Path,required=True)
    ap.add_argument('--manuscript',type=Path,required=True)
    ap.add_argument('--output-dir',type=Path,required=True)
    args=ap.parse_args()
    manuscript=args.manuscript.read_bytes();assert digest(manuscript)==PROOF_SHA
    text=manuscript.decode()
    source_data={};ledger={}
    for f,h in SOURCES.items():
        argv=['git','show',PIN+':research/'+f]
        data=subprocess.check_output(argv,cwd=args.repo);assert digest(data)==h,f
        source_data[f]=data.decode()
        ledger[f]={'sha256':h,'bytes':len(data),'argv':argv,'cwd':str(args.repo)}
    tree=ast.parse(source_data['crim4_family_automaton_check.py'])
    for n in tree.body:
        if isinstance(n,ast.Assign):
            if any(isinstance(t,ast.Name) and t.id=='TRANSITIONS' for t in n.targets):DFA=ast.literal_eval(n.value)
            if any(isinstance(t,ast.Name) and t.id=='ACCEPTING' for t in n.targets):
                assert isinstance(n.value,ast.Call) and isinstance(n.value.func,ast.Name) and n.value.func.id=='frozenset'
                ACC=set(ast.literal_eval(n.value.args[0]))
    assert len(DFA)==17 and ACC=={0,1,2,4,10,14,16}
    assert r'G(Wv_d)=G(Wj_d)=G(Wp_d)=1\quad(d\ge3\text{ odd}).' in source_data['CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md']
    assert '### 4.2 Wj: `(2,1,0,0,d,1)`' in source_data['CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md']
    r=table('R',(2,0,0,1,X,0,0),3);u=table('U',(2,1,0,0,1,X,0,0),3)
    expected={
      'R':[
        ('D1','(1,0,0,1,d,0,0)',2),('D4','(2,0,0,0,d,0,0)',2),
        ('D5','(2,0,0,1,d-1,0,0)',2),('M12,M23,M34','(2,0,1,d,0,0)',2),
        ('M45','(2,0,0,d+1,0,0)',2),('M56,M67,drop','(2,0,0,1,d,0)',2)],
      'U':[
        ('D1','(1,1,0,0,1,d,0,0)',9),('D2','(2,0,0,0,1,d,0,0)',2),
        ('D5','(2,1,0,0,0,d,0,0)',2),('D6','(2,1,0,0,1,d-1,0,0)',2),
        ('M12','(3,0,0,1,d,0,0)',2),('M23,M34,M45','(2,1,0,1,d,0,0)',2),
        ('M56','(2,1,0,0,d+1,0,0)',2),('M67,M78,drop','(2,1,0,0,1,d,0)',2)],
    }
    for t in [r,u]:
        actual=[(','.join(z['ops']),z['tuple'].replace('x','d'),z['profile']['states'][0]) for z in t['rows']]
        assert actual==expected[t['name']],(t['name'],actual)
        for z in t['rows']:
            q=z['profile'];assert q['run_states']==q['EE_images'] and len(q['run_states'])==1
            line='| '+','.join(z['ops'])+' | `'+q['u']+'` | '+str(q['q'])+' | '+str(q['seed'])+' | '+str(q['run_states'][0])+' | '+str(q['EE_images'][0])+' | `'+q['v']+'` | '+str(q['states'][0])+' |'
            assert line in text,line
            assert z['tuple'].replace('x','d') in text,z['tuple']
    assert r['raw_operations']==10 and r['distinct_rows']==6 and len(r['row_pairs'])==15
    assert u['raw_operations']==12 and u['distinct_rows']==8 and len(u['row_pairs'])==28
    assert all(z['profile']['P'] for z in r['rows'])
    assert not u['rows'][0]['profile']['P'] and u['rows'][0]['profile']['states']==[9]
    assert all(z['profile']['P'] for z in u['rows'][1:])
    edges=[
      edge('Z to R',(1,1,0,0,1,X,0,0),'M12',(2,0,0,1,X,0,0),3),
      edge('E to U',(2,1,0,0,1,X,0,1),'D8',(2,1,0,0,1,X,0,0),3),
      edge('F even to Wj',(2,1,0,0,1,X,1),'M56',(2,1,0,0,(1,1),1),4),
      edge('P D7 identifies E',(2,1,0,0,1,X,1,1),'D7',(2,1,0,0,1,X,0,1),3),
      edge('P M67 identifies F',(2,1,0,0,1,X,1,1),'M67',(2,1,0,0,1,(1,1),1),3),
    ]
    contract={'theorem':'Wj','literal_tuple':'(2,1,0,0,t,1)','value':1,'source':'CRIM4_Q_SIX_LEFT_D6_ODD_SUPPORT.md Section 4.2 / (4)','target_domain':'odd t>=3','source_domain':'even c>=4','substitution':'t=c+1','minimum':5,'step':2,'actual_endpoint_target':'(2,1,0,0,5,1)'}
    assert contract['minimum']>=3 and contract['minimum']%2==1 and contract['step']%2==0
    output={'role':'author bookkeeping only; independent review remains separate','pinned_input':PIN,'current_head_record_only':subprocess.check_output(['git','rev-parse','HEAD'],cwd=args.repo).decode().strip(),'manuscript':{'path':str(args.manuscript),'sha256':PROOF_SHA},'sources':ledger,'tables':[r,u],'edges':edges,'contract_applications':[contract],'mex_certificates':{'R':{'all_options_zero':True,'exact_value':1},'U':{'zero_rows':7,'nonzero_classified_row':'D1 has actual M12 to R=1, hence avoids one','every_option_avoids_one':True,'exact_value':1}},'scope':{'E_odd_ge3':'!=1','F_even_ge4':'!=1','P_value_not_proved_by_this_note':True,'O_M12_not_closed_by_this_note_alone':True},'counts':{'tables':2,'raw_operations':22,'distinct_rows_within_tables':14,'pair_equations':43,'DFA_profiles':14,'proof_reply_edges':3,'parent_identification_edges':2,'positive_contract_uses':1}}
    args.output_dir.mkdir(parents=True,exist_ok=False)
    (args.output_dir/'observations.json').write_text(json.dumps(output,indent=2)+'\n')
    (args.output_dir/'source_hashes.json').write_text(json.dumps(ledger,indent=2)+'\n')
    print(json.dumps({'observed':output['counts'],'mathematical_claims':{'R_odd_ge3':1,'U_odd_ge3':1,'E_odd_ge3':'!=1','F_even_ge4':'!=1'},'all_14_seed_EE_identities_fixed':True,'U_first_decrement_state':9,'manuscript_sha256':PROOF_SHA,'scope':output['scope']},indent=2))

if __name__=='__main__':
    main()
