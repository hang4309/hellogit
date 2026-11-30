"""Explicit finite list of directly relevant author one-layer families."""
from pathlib import Path
import hashlib,json
import named_layers as n

def table(name,t,minimum):
    t=n.pos(t);ops=n.moves(t,minimum);groups={}
    for label,child in ops:groups.setdefault(child,[]).append(label)
    rows=list(groups)
    return {'name':name,'tuple':n.text(t),'minimum':minimum,'parity_step':2,'parent_profile':n.profile(t,minimum),'raw_operations':len(ops),'distinct_rows':len(rows),'pairs':[{'i':i,'j':j,**n.distinct_equations(rows[i],rows[j],minimum)} for i in range(len(rows)) for j in range(i+1,len(rows))],'rows':[{'operations':groups[t],'tuple':n.text(t),'affine_tuple':t,'profile':n.profile(t,minimum)} for t in rows]}

d=(1,0)
named=[
    ('C_terminal_one',(1,0,1,0,0,1,d,0,0),3),
    ('J0',(1,0,0,1,d,0),3),
    ('J4',(1,0,0,0,0,1,d,0),3),
    ('G',(1,0,1,0,1,d,0,1),3),
    ('G_drop_Y',(1,0,1,0,1,d,0),3),
]
data={'role':'author exploration; no nimbers calculated','pin':n.PIN,'dfa_sha256':hashlib.sha256(n.raw).hexdigest(),'tables':[table(*x) for x in named]}
Path(__file__).with_name('support_observations.json').write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps(data,indent=2))
