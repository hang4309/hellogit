"""Measured author bookkeeping for the frozen O-M12 left support, not acceptance."""
from pathlib import Path
import argparse, hashlib, json, subprocess
import affine_author as a

MANUSCRIPT_SHA='5a91b5675e8758fef64223ccd4702bf096c0dbb6323acbc88d7ad41bf2bd8f0c'
SOURCES={
    'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
    'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
    'CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md':'c7e6df9c3f4b0cd2e80b2ffaea771cc7c443b62d37c3ff83205c4b7b66237055',
}
def sha(b):return hashlib.sha256(b).hexdigest()
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--repo',type=Path,required=True)
    ap.add_argument('--manuscript',type=Path,required=True)
    ap.add_argument('--output-dir',type=Path,required=True)
    args=ap.parse_args()
    body=args.manuscript.read_bytes();assert sha(body)==MANUSCRIPT_SHA
    ledger={};old=None
    for file,digest in SOURCES.items():
        command=['git','show',a.PIN+':research/'+file]
        source=subprocess.check_output(command,cwd=args.repo)
        assert sha(source)==digest,file
        ledger[file]={'actual_argv':command,'bytes':len(source),'sha256':digest}
        if file=='CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md':old=source.decode()
    assert 'T_d=(1,1,0,0,0,d,1,0), odd d>=3' in old
    assert r'\boxed{G(T_d)=2\quad(d\ge3\text{ odd}).}\tag{12}' in old
    a.init(args.repo)
    d=a.D
    obj=a.table('Z',(2,1,0,0,0,d,1,0),3)
    claims=[
        (['D1'],(1,1,0,0,0,d,1,0),('ENENNNN',13,3,15,'NENN',9),2),
        (['D2'],(2,0,0,0,0,d,1,0),('EENNNNN',5,3,8,'NENN',2),0),
        (['D6'],(2,1,0,0,0,(1,-1),1,0),('EENENNNN',2,2,2,'NENN',2),0),
        (['D7'],(2,1,0,0,0,d,0,0),('EENENNNN',2,3,4,'NNN',2),0),
        (['M12'],(3,0,0,0,d,1,0),('EEENNNN',5,3,8,'NENN',2),0),
        (['M23','M34','M45','M56'],(2,1,0,0,d,1,0),('EENENNN',5,3,8,'NENN',2),0),
        (['M67'],(2,1,0,0,0,(1,1),0),('EENENNNN',2,4,2,'NN',2),0),
        (['M78','drop'],(2,1,0,0,0,d,1),('EENENNNN',2,3,4,'NEN',2),0),
    ]
    assert obj['raw_count']==12 and obj['distinct_rows']==8 and len(obj['pair_equations'])==28
    values=[]
    for row,(ops,t,prof,value) in zip(obj['rows'],claims,strict=True):
        assert row['ops']==ops and tuple(row['affine'])==tuple(map(a.cv,t))
        actual=row['profile'];u,q,exponent,seed,v,final=prof
        assert actual=={'u':u,'q':q,'minimum_exponent':exponent,'states':[seed],
                       'repeat_index':0,'EE_images':[seed],'v':v,'final':[final],
                       'P':final in a.ACCEPTING}
        assert actual['P']==(value==0)
        row['exact_value']=value
        row['reason']='accepted old T contract, identity parameter substitution' if value==2 else 'whole-domain accepting DFA identity'
        values.append(value)
    assert set(values)=={0,2}
    source_v=tuple(map(a.cv,(2,1,0,0,1,d,1,1)))
    source_j=tuple(map(a.cv,(2,1,0,0,0,d,1,1)))
    target_z=tuple(map(a.cv,(2,1,0,0,0,d,1,0)))
    def decrement(t,index):
        aa,bb=t[index];assert aa*3+bb>0
        z=list(t);z[index]=(aa,bb-1)
        while z and z[0]==(0,0):z.pop(0)
        return tuple(z)
    assert decrement(source_v,4)==source_j
    assert decrement(source_j,7)==target_z
    edges=[{'source':a.fmt(source_v),'move':'D5','target':a.fmt(source_j),'role':'orientation only'},
           {'source':a.fmt(source_j),'move':'D8','target':a.fmt(target_z),'target_value':1,'conclusion':'J differs from one'}]
    result={
        'role':'author bookkeeping; not independent acceptance',
        'pin':a.PIN,'manuscript_sha256':MANUSCRIPT_SHA,'sources':ledger,'table':obj,
        'counts':{'complete_tables':1,'raw_operations':12,'distinct_rows':8,'exact_row_pairs':28,'DFA_profiles':8,'positive_contract_uses':1,'literal_edges':2},
        'positive_contract_use':{'tuple':'(1,1,0,0,0,d,1,0)','source':'CRIM4_Q_O_D6_FIRST_DECREMENT_OBSTRUCTION.md Section 6 equation (12)',
                                 'value':2,'substitution':'d -> d','source_domain':'odd d >= 3','target_domain':'odd d >= 3'},
        'mex_certificate':{'complete_option_values':values,'option_value_set':[0,2],'mex':1},'edges':edges,
        'scope':'Z=1 and J!=1 for odd d>=3 only; no exact J value or O row closure by this support alone',
    }
    args.output_dir.mkdir(parents=True,exist_ok=True)
    (args.output_dir/'observations.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'role':result['role'],'manuscript_sha256':MANUSCRIPT_SHA,'counts':result['counts'],
                      'actual_option_values':values,'actual_final_states':[row['profile']['final'][0] for row in obj['rows']],
                      'mex_certificate':result['mex_certificate'],'edges':edges},indent=2))

if __name__=='__main__':main()
