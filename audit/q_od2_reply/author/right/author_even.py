"""Author bookkeeping for three explicitly named even families, no SG computation."""
from pathlib import Path
import hashlib,json,subprocess
import proof_layers as p

ROOT=Path(__file__).resolve().parent
SOURCES={
 'CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 'crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
 'CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 'CRIM4_Q_TWO_LEFT_ONES_LEMMAS.md':'8b8edb6232abf95dd0000267d123f4fda0032efaf223530adc88b1369ea16fb1',
 'CRIM4_Q_D4_U1_OBSTRUCTION.md':'144f203e7cbe4a6477e0eabd78acabc869618bf439cc8ccfc8d6879a3da714d0',
 'CRIM4_Q_LEFT_ZERO_C_REPLY.md':'0afa86c6772847d0ad2301007e89831c67b931c30282121686f103f1b3e41055',
}
for path,expected in SOURCES.items():
    raw=subprocess.check_output(['git','show',p.PIN+':research/'+path],cwd=p.REPO)
    assert hashlib.sha256(raw).hexdigest()==expected

x=(1,0);xm=(1,-1);xp=(1,1)
N=(1,0,1,0,x)
T=(1,0,1,0,x,0,0)
P=(1,0,1,0,x,0,1)
manual=[
 ('N_even',N,[
  (['D1'],(1,0,x),True),
  (['D3'],(1,0,0,0,x),True),
  (['D5'],(1,0,1,0,xm),False),
  (['M12','M23'],(1,1,0,x),False),
  (['M34','M45'],(1,0,1,x),True),
  (['drop'],(1,0,1,0),True),
 ]),
 ('T_even',T,[
  (['D1'],(1,0,x,0,0),True),
  (['D3'],(1,0,0,0,x,0,0),True),
  (['D5'],(1,0,1,0,xm,0,0),True),
  (['M12','M23'],(1,1,0,x,0,0),False),
  (['M34','M45'],(1,0,1,x,0,0),True),
  (['M56','M67','drop'],(1,0,1,0,x,0),True),
 ]),
 ('P_even',P,[
  (['D1'],(1,0,x,0,1),False),
  (['D3'],(1,0,0,0,x,0,1),False),
  (['D5'],(1,0,1,0,xm,0,1),False),
  (['D7'],T,False),
  (['M12','M23'],(1,1,0,x,0,1),False),
  (['M34','M45'],(1,0,1,x,0,1),False),
  (['M56','M67'],(1,0,1,0,x,1),False),
  (['drop'],(1,0,1,0,x,0),True),
 ]),
]
tables=[]
for name,source,expected in manual:
    source=p.pos(source);ops=p.moves(source,4);groups={}
    for label,t in ops:groups.setdefault(t,[]).append(label)
    rows=list(groups)
    assert [(groups[t],t) for t in rows]==[(ops,p.pos(t)) for ops,t,_ in expected]
    observed=[]
    for child,(_,_,is_P) in zip(rows,expected,strict=True):
        profile=p.profile(child,4)
        assert profile['all_P']==is_P,(name,p.text(child),profile,is_P)
        observed.append({'operations':groups[child],'tuple':p.text(child),'affine_tuple':child,'profile':profile})
    pairs=[{'i':i,'j':j,**p.distinct_equations(rows[i],rows[j],4)} for i in range(len(rows)) for j in range(i+1,len(rows))]
    tables.append({'name':name,'source':p.text(source),'variable':'c','minimum':4,'step':2,'raw_operations':len(ops),'distinct_rows':len(rows),'pairs':pairs,'rows':observed})

def edge(name,source,op,target,minimum):
    source=p.pos(source);target=p.pos(target)
    assert dict(p.moves(source,minimum))[op]==target
    return {'name':name,'source':p.text(source),'operation':op,'target':p.text(target),'minimum':minimum,'step':2}

edges=[
 edge('N_central_reply',(1,0,1,0,xm),'M12',(1,1,0,xm),4),
 edge('T_exceptional_reply',(1,1,0,x,0,0),'M23',(1,1,x,0,0),4),
 edge('P_D1_reply',(1,0,x,0,1),'drop',(1,0,x,0),4),
 edge('P_D3_reply',(1,0,0,0,x,0,1),'drop',(1,0,0,0,x,0),4),
 edge('P_central_reply',(1,0,1,0,xm,0,1),'drop',(1,0,1,0,xm,0),4),
 edge('P_first_merge_reply',(1,1,0,x,0,1),'M23',(1,1,x,0,1),4),
 edge('P_second_merge_reply',(1,0,1,x,0,1),'M12',(1,1,x,0,1),4),
 edge('P_terminal_merge_reply',(1,0,1,0,x,1),'drop',N,4),
 edge('G_to_P',(1,0,1,0,1,x,0,1),'M56',(1,0,1,0,xp,0,1),3),
]
profiles=[r['profile'] for t in tables for r in t['rows']]
variable=[q for q in profiles if 'fixed_word' not in q]
fixed=[q for q in profiles if 'fixed_word' in q]
for q in variable:
    assert len(q['actual_seeds'])==1 and q['actual_seeds']==q['EE_images']
    assert q['minimum_exponent']>=3
summary={'author_only':True,'nimbers_computed':False,'tables':len(tables),'raw_operations':sum(t['raw_operations'] for t in tables),'rows_summed_within_tables':sum(t['distinct_rows'] for t in tables),'affine_pairs':sum(len(t['pairs']) for t in tables),'EE_profiles':len(variable),'fixed_child_words':len(fixed),'literal_edges':len(edges)}
out={'pin':p.PIN,'old_source_hashes':SOURCES,'summary':summary,'tables':tables,'edges':edges,'domain_checks':['c>=4 even implies c-1>=3 odd','c>=4 belongs to S2 F and its exact terminal-zero one witness','d>=3 odd implies c=d+1>=4 even for G_to_P']}
(ROOT/'even_observations.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
