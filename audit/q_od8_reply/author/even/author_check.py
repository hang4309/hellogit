"""Author bookkeeping for frozen even R, never an independent verdict."""
from pathlib import Path
import argparse, hashlib, json, subprocess
import affine_author as a

MANUSCRIPT_SHA='a9c49488915c42e3d66319e1fc3bff1be0420aa71d73347bc853daf48eb0cbb4'
SOURCE_HASHES={
    'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
    'CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
    'CRIM4_Q_D4_CGAP_OBSTRUCTION.md':'b3edd323d86948e6348c0514bfbca93602bf8f3079595b08ceb1e8dbd8af1fb1',
    'CRIM4_Q_O_M67_EVEN_REPLY.md':'11c0e70a7e360f92a2c1b205c3940a149fb2dd3d3deb2c0a37fcf9dc248b3c64',
    'CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md':'55cdfee12fd9c613c4de6ef8cd02208289e789c380aac28c4bbba9ee753e4b9c',
    'CRIM4_Q_O_EVEN_GAP_REPLY.md':'c62f4451e8ac4c433fd30b945264b3b877ffc04c55fd32c23f17a481606dcd15',
}
def sha(b):return hashlib.sha256(b).hexdigest()
def tup(t):return tuple(map(a.cv,t))
def fmtc(t):return a.fmt(t).replace('d','c')
def move(t,kind,index=None):
    if kind=='drop':return t[:-1]
    if kind=='D':
        aa,bb=t[index];z=list(t);z[index]=(aa,bb-1)
        while z and z[0]==(0,0):z.pop(0)
        return tuple(z)
    assert kind=='M'
    aa,bb=t[index];cc,dd=t[index+1]
    return t[:index]+((aa+cc,bb+dd),)+t[index+2:]
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--repo',type=Path,required=True)
    ap.add_argument('--manuscript',type=Path,required=True)
    ap.add_argument('--output-dir',type=Path,required=True)
    args=ap.parse_args()
    body=args.manuscript.read_bytes();assert sha(body)==MANUSCRIPT_SHA
    texts={};sources={}
    for f,h in SOURCE_HASHES.items():
        argv=['git','show',a.PIN+':research/'+f]
        b=subprocess.check_output(argv,cwd=args.repo);assert sha(b)==h,f
        texts[f]=b.decode();sources[f]={'actual_argv':argv,'sha256':h,'bytes':len(b)}
    assert r'G(F_{d,k}(q))=2' in texts['CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md']
    assert r'G(K_d)=2\quad(d\ge3\text{ odd}).}\tag{7}' in texts['CRIM4_Q_D4_CGAP_OBSTRUCTION.md']
    assert r'G(S_c)=1\quad(c\ge4\text{ even}).}\tag{2}' in texts['CRIM4_Q_O_M67_EVEN_REPLY.md']
    assert r'G(A_d)=2\quad(d\ge3\text{ odd}).}\tag{2}' in texts['CRIM4_Q_O_D6_TERMINAL_REPLY_OBSTRUCTION.md']
    assert 'Every new parameter below is even c>=4.' in texts['CRIM4_Q_O_EVEN_GAP_REPLY.md']
    assert r'G(F_c)=2.}\tag{5}' in texts['CRIM4_Q_O_EVEN_GAP_REPLY.md']
    a.init(args.repo)
    c=a.D
    obj=a.table('R_even_ge4',(2,0,0,0,c,0,1),4)
    obj['source']=fmtc(obj['affine_source']);obj['parameter']='c=4+2n, n>=0'
    claims=[
        (['D1'],(1,0,0,0,c,0,1),('ENNNN',7,4,5,'NNEN',5),'not 2'),
        (['D5'],(2,0,0,0,(1,-1),0,1),('EENNNN',2,3,4,'NNEN',5),'not 2'),
        (['D7'],(2,0,0,0,c,0,0),('EENNNN',2,4,2,'NNN',5),1),
        (['M12','M23','M34','M45'],(2,0,0,c,0,1),('EENNN',5,4,5,'NNEN',5),'not 2'),
        (['M56','M67'],(2,0,0,0,c,1),('EENNNN',2,4,2,'NEN',5),'not 2'),
        (['drop'],(2,0,0,0,c,0),('EENNNN',2,4,2,'NN',2),0),
    ]
    assert obj['raw_count']==10 and obj['distinct_rows']==6 and len(obj['pair_equations'])==15
    for row,(ops,t,p,value) in zip(obj['rows'],claims,strict=True):
        assert row['ops']==ops and tuple(row['affine'])==tup(t)
        u,q,e,seed,v,final=p
        assert row['profile']=={'u':u,'q':q,'minimum_exponent':e,'states':[seed],'repeat_index':0,
                               'EE_images':[seed],'v':v,'final':[final],'P':final in a.ACCEPTING}
        row['tuple']=fmtc(row['affine']);row['value_certificate']=value
    edges=[]
    replies=[
        ((1,0,0,0,c,0,1),'D',0,(c,0,1),'Bare F'),
        ((2,0,0,0,(1,-1),0,1),'drop',None,(2,0,0,0,(1,-1),0),'Old K'),
        ((2,0,0,c,0,1),'drop',None,(2,0,0,c,0),'Old F'),
        ((2,0,0,0,c,1),'drop',None,(2,0,0,0,c),'Old A'),
    ]
    for source,kind,index,target,contract in replies:
        st=tup(source);tt=tup(target)
        assert move(st,kind,index)==tt
        if kind=='D':assert st[index][0]*4+st[index][1]>0
        edges.append({'source':fmtc(st),'move':'D1' if kind=='D' else 'drop','target':fmtc(tt),
                      'target_value':2,'contract':contract,'role':'proof reply'})
    domains=[]
    for name,offset,minimum,parity in [('Old K',-1,3,1),('Old S',0,4,0),('Old F',0,4,0),('Old A',-1,3,1)]:
        actual=4+offset;assert actual>=minimum and actual%2==parity
        domains.append({'contract':name,'substitution':'c'+str(offset) if offset else 'c',
                        'source_domain':'c=4+2n, n>=0','actual_target_minimum':actual,'target_minimum':minimum,
                        'target_parity':parity,'step':2})
    assert 4>=3 and 1>=1 and 0>=0 and (4+1)%2==1
    domains.insert(0,{'contract':'Bare F','a':'c','q':0,'k':1,'a_minimum':4,'a_required_minimum':3,
                      'a_plus_k_minimum':5,'a_plus_k_parity':1,'step':2,'exact_target':'(c,0,1)'})
    old_s=tup((2,0,0,0,c,0,0));assert tuple(obj['rows'][2]['affine'])==old_s
    assert [row['value_certificate'] for row in obj['rows']]==['not 2','not 2',1,'not 2','not 2',0]
    d=a.D;source_e=tup((2,1,0,0,1,d,0,1));source_b=tup((2,0,0,0,1,d,0,1));target_r=tup((2,0,0,0,(1,1),0,1))
    assert move(source_e,'D',1)==source_b and move(source_b,'M',4)==target_r
    assert 3+1>=4 and (3+1)%2==0
    edges.extend([{'source':a.fmt(source_e),'move':'D2','target':a.fmt(source_b),'role':'orientation'},
                  {'source':a.fmt(source_b),'move':'M56','target':a.fmt(target_r),'target_value':2,
                   'parameter_domain':'d=3+2n -> c=d+1=4+2n','role':'derived source exclusion'}])
    result={'role':'author bookkeeping, not independent acceptance','pin':a.PIN,'manuscript_sha256':MANUSCRIPT_SHA,
            'sources':sources,'table':obj,'positive_contract_uses':domains,'literal_edges':edges,
            'counts':{'complete_tables':1,'raw_operations':10,'distinct_rows':6,'exact_row_pairs':15,
                      'child_DFA_profiles':6,'old_positive_contract_uses':5,'proof_reply_edges':4,'orientation_and_derived_edges':2},
            'mex_certificate':{'zero_row':'drop','one_row':'D7','two_excluded_from_all_rows':True,'mex':2},
            'scope':'R_c=2 for even c>=4 and B_d!=2 for odd d>=3; no R2, odd R, exact E or O closure',
            'unused_L_exploration_counted':False}
    args.output_dir.mkdir(parents=True,exist_ok=True)
    (args.output_dir/'observations.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'role':result['role'],'manuscript_sha256':MANUSCRIPT_SHA,'counts':result['counts'],
                      'actual_final_states':[r['profile']['final'][0] for r in obj['rows']],
                      'row_value_certificates':[r['value_certificate'] for r in obj['rows']],
                      'mex_certificate':result['mex_certificate'],'literal_edges':edges},indent=2))

if __name__=='__main__':main()
