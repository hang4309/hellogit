"""Independent frozen-scope check of nine new even-interface tables.

Uses only fixed accepted old statements, the previously verified new Z
scope, newly derived one-step tables, literal replies, affine collision
equations, and exhaustive finite EE orbits. No old mathematics is rerun.
"""
from pathlib import Path
import subprocess
import sys
from symbolic_core import (Affine, Audit, LiteralDFA, check_table, comp, fmt,
                           literal_reply, mex_one, protected_even, verify_hash)

ROOT=Path('/workspace/scratch/261f044369bd')
REPO=ROOT/'open-math-research'
AUDIT=Audit()
HEAD='afe4b9966ab4cc5b2ae1cc478ef231bd405a7205'
INPUTS={
 ROOT/'even5_interface_author/CRIM4_Q_FIVE_LEFT_EVEN_INTERFACE.md':'fc1f2a5282fc91439dd2714c42fc068c653ef1637fd01a61c35007a86333f06c',
 ROOT/'even5_zero_author/CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md':'f141326d85cb4af9cffe3cbee56d89050c46fc8f7248bed1fc393ffee136d7b3',
 ROOT/'even5_zero_author/terminal_support/CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md':'eed24c7f2ce4812103af46b92f90937056da87d7edac00edbf09e996f4ff7fdb',
 REPO/'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 REPO/'research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md':'42ed578d2b84417d0ffb36d6b1b3a4d4f5037d38973ba4b66735e11798e6bcec',
 REPO/'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
 REPO/'research/crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
}


def fixed_word(xs):
    if any(x.k for x in xs):
        raise ValueError('Literal prefix only')
    return ''.join('E'*x.b+'N' for x in xs)


def domain(label,t,parity,minimum):
    AUDIT.check(t.k>=0 and t.k%2==0 and t.b%2==parity and t.b>=minimum,
                f'{label} exact source-domain inclusion',f'parameter={t}; parity={parity}; minimum={minimum}')


def run():
    print('METHOD c=4+2h for all integer h>=0; nine expressly named new parent tables only; exact pairwise affine collision equations and finite EE orbits; no SG evaluation or parameter sweep.',flush=True)
    head=subprocess.run(['git','rev-parse','HEAD'],cwd=REPO,text=True,capture_output=True,check=True).stdout.strip()
    AUDIT.check(head==HEAD,'fixed accepted HEAD',head)
    data={p:verify_hash(p,s,AUDIT) for p,s in INPUTS.items()}
    four=data[REPO/'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md'].decode()
    first=data[REPO/'research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md'].decode()
    AUDIT.check('For every positive c, put A_c=(1,1,1,1,c).' in four and 'G(A_c)=1\\quad(c\\text{ odd})' in four,'fixed Four odd row formula','positive odd parameter')
    AUDIT.check('G(S_5)=1.' in four,'fixed Four S5 value','literal S5=(1,1,1,1,1)')
    AUDIT.check('G(Z_c)=1\\quad(c\\ge2\\text{ even})' in four and 'Z_c=(1,1,0,1,c).' in four,'fixed Four even witness formula','(1,1,0,1,c)=1 for even c>=2')
    section=four.split('### 4. Three no-two witnesses used by the final family',1)[1].split('### 5.',1)[0]
    AUDIT.check('For even c>=2,' in section and 'Finally (2,1,c_even,0) has value 1' in section,'fixed Four III.4 accepted helper domain','(2,1,c,0)=1 for even c>=2')
    section=first.split('### 3.2 A positive even-spike one-witness',1)[1].split('## 4.',1)[0]
    AUDIT.check('For every even c>=2' in section and 'G(2,1,1,1,c,0)=1' in section,'fixed FirstMerge exact helper domain','(2,1,1,1,c,0)=1 for even c>=2')
    print('REUSED_NEW_INPUT: run_02 proves Z_d=1 for odd d>=3 using run_01. Neither prior run is repeated here.',flush=True)
    dfa=LiteralDFA(data[REPO/'research/crim4_family_automaton_check.py'])
    c=Affine(2,4)
    domain('all current families',c,0,4)
    domain('Four even21/zero-row and FirstMerge even support',c,0,2)
    domain('Four odd row at c+1',c+1,1,1)
    domain('new Z at c-1',c-1,1,3)
    known={
      'old21':comp(2,1,c,0),
      'old1101':comp(1,1,0,1,c),
      'oldrow':comp(1,1,1,1,c+1),
      'oldS5':comp(1,1,1,1,1),
      'oldFirst':comp(2,1,1,1,c,0),
      'newZ':comp(1,1,1,1,1,c-1,0),
    }
    uses=[]
    completed=[]

    def family(name,parent,rows,expected_ops,protected=False):
        # Each row: operation-label group, literal child, exact terminal
        # DFA state, optional reply move, optional independently known target.
        table={op:child for ops,child,state,move,key in rows for op in ops}
        duplicates=[list(ops) for ops,child,state,move,key in rows if len(ops)>1]
        start_failures=len(AUDIT.failures)
        actual=check_table(name,parent,table,duplicates,AUDIT)
        AUDIT.check(len(actual)==expected_ops and len(set(actual.values()))==len(rows),f'{name} manuscript operation and distinct totals',f'{len(actual)} operations, {len(set(actual.values()))} distinct')
        if protected:
            plen=sum(parent,Affine())+len(parent)
            AUDIT.check(plen==c+9 and plen.b%2==1 and parent[0].b>=2 and parent[-1]==Affine(),f'{name} protected parent conditions',f'length={plen}; initial={parent[0]}; last={parent[-1]}')
        facts={}
        for ops,child,state,move,key in rows:
            label='/'.join(ops)
            states=dfa.terminal_states(child,f'{name}/{label}')
            AUDIT.check(states=={state},f'{name}/{label} exact universal DFA state',sorted(states))
            is_p=state in dfa.accepting
            AUDIT.check((move is None and key is None)==is_p,f'{name}/{label} P versus reply classification',f'claimed state={state}; accepting={is_p}; reply={move}; target={key}')
            if protected and child[0].b>=2 and child[-1]==Affine():
                protected_even(f'{name}/{label}',child,AUDIT)
            if not is_p:
                AUDIT.check(key in known,f'{name}/{label} earlier exact-one dependency exists',f'target={key}; prior_new={completed}')
                if key not in known:
                    raise RuntimeError('Missing earlier value-one target')
                target=literal_reply(child,move)
                AUDIT.check(target==known[key],f'{name}/{label} literal {move} one-move reply',f'{fmt(child)}->{fmt(target)}; wanted {key}={fmt(known[key])}')
                if key=='newZ':
                    AUDIT.check(name=='E' and ops==('D6',),'new Z used only at E/D6',f'{name}/{label}')
                    domain('E/D6 target Z_(c-1)',c-1,1,3)
                elif key in {'old21','old1101','oldFirst'}:
                    domain(f'{name}/{label} old even target',c,0,2)
                elif key=='oldrow':
                    domain(f'{name}/{label} old odd row target',c+1,1,1)
                elif key=='oldS5':
                    AUDIT.check(target==comp(1,1,1,1,1),f'{name}/{label} fixed S5 target',fmt(target))
                else:
                    domain(f'{name}/{label} new helper target',c,0,4)
                uses.append((name,label,key))
            for op in ops:
                facts[op]='P' if is_p else 'reply-to-1'
        mex_one(name,facts,actual,AUDIT)
        AUDIT.check(len(AUDIT.failures)==start_failures,f'{name} local derivation valid before registration',f'new_failures={len(AUDIT.failures)-start_failures}')
        known[name]=parent
        completed.append(name)

    family('H1',comp(2,0,0,1,c,0),[
      (('D1',),comp(1,0,0,1,c,0),2,None,None),
      (('D4',),comp(2,0,0,0,c,0),2,None,None),
      (('D5',),comp(2,0,0,1,c-1,0),2,None,None),
      (('M12','M23','M34'),comp(2,0,1,c,0),2,None,None),
      (('M45',),comp(2,0,0,c+1,0),2,None,None),
      (('M56','drop'),comp(2,0,0,1,c),2,None,None),
    ],9,True)
    family('H2',comp(2,1,0,0,c,0),[
      (('D1',),comp(1,1,0,0,c,0),2,None,None),
      (('D2',),comp(2,0,0,0,c,0),2,None,None),
      (('D5',),comp(2,1,0,0,c-1,0),2,None,None),
      (('M12',),comp(3,0,0,c,0),2,None,None),
      (('M23','M34','M45'),comp(2,1,0,c,0),2,None,None),
      (('M56','drop'),comp(2,1,0,0,c),2,None,None),
    ],9,True)
    family('H3',comp(3,0,1,c,0),[
      (('D1',),comp(2,0,1,c,0),2,None,None),
      (('D3',),comp(3,0,0,c,0),2,None,None),
      (('D4',),comp(3,0,1,c-1,0),2,None,None),
      (('M12','M23'),comp(3,1,c,0),2,None,None),
      (('M34',),comp(3,0,c+1,0),2,None,None),
      (('M45','drop'),comp(3,0,1,c),2,None,None),
    ],8,True)
    family('H4',comp(4,1,c,0),[
      (('D1',),comp(3,1,c,0),2,None,None),
      (('D2',),comp(4,0,c,0),2,None,None),
      (('D3',),comp(4,1,c-1,0),2,None,None),
      (('M12',),comp(5,c,0),2,None,None),
      (('M23',),comp(4,c+1,0),2,None,None),
      (('M34','drop'),comp(4,1,c),2,None,None),
    ],7,True)
    for label,prefix in [('H1 first E',comp(1,0,0,1)),('H2 first E',comp(1,1,0,0))]:
        s=dfa.word(0,fixed_word(prefix)); after=dfa.word(s,'EEEE'); orbit,cyc=dfa.orbit(after)
        observed=(s,after,orbit,cyc,dfa.word(after,'NN'))
        AUDIT.check(observed==(10,2,(2,),0,2),f'{label} exact exceptional state identity',observed)
    for name,prefix in [('H1',comp(2,0,0,1)),('H2',comp(2,1,0,0)),('H3',comp(3,0,1)),('H4',comp(4,1))]:
        s=dfa.word(0,fixed_word(prefix)); after=dfa.word(s,'EEEE'); orbit,cyc=dfa.orbit(after)
        observed=(s,after,orbit,cyc,dfa.word(after,'N'))
        AUDIT.check(observed==(5,5,(5,),0,2),f'{name} exact terminal-N exceptional identity',observed)

    family('Theta',comp(1,0,1,1,c,0),[
      (('D1',),comp(1,1,c,0),2,None,None),
      (('D3',),comp(1,0,0,1,c,0),2,None,None),
      (('D4',),comp(1,0,1,0,c,0),2,None,None),
      (('D5',),comp(1,0,1,1,c-1,0),2,None,None),
      (('M12','M23'),comp(1,1,1,c,0),9,'M12','old21'),
      (('M34',),comp(1,0,2,c,0),2,None,None),
      (('M45',),comp(1,0,1,c+1,0),2,None,None),
      (('M56','drop'),comp(1,0,1,1,c),2,None,None),
    ],10)
    family('A',comp(1,0,1,1,1,c,0),[
      (('D1',),comp(1,1,1,c,0),9,'M12','old21'),
      (('D3',),comp(1,0,0,1,1,c,0),9,'M12','Theta'),
      (('D4',),comp(1,0,1,0,1,c,0),2,None,None),
      (('D5',),comp(1,0,1,1,0,c,0),2,None,None),
      (('D6',),comp(1,0,1,1,1,c-1,0),2,None,None),
      (('M12','M23'),comp(1,1,1,1,c,0),2,None,None),
      (('M34',),comp(1,0,2,1,c,0),2,None,None),
      (('M45',),comp(1,0,1,2,c,0),2,None,None),
      (('M56',),comp(1,0,1,1,c+1,0),2,None,None),
      (('M67','drop'),comp(1,0,1,1,1,c),2,None,None),
    ],12)
    family('B',comp(1,1,1,0,1,c,0),[
      (('D1',),comp(1,1,0,1,c,0),12,'drop','old1101'),
      (('D2',),comp(1,0,1,0,1,c,0),2,None,None),
      (('D3',),comp(1,1,0,0,1,c,0),9,'M12','H1'),
      (('D5',),comp(1,1,1,0,0,c,0),9,'M12','H2'),
      (('D6',),comp(1,1,1,0,1,c-1,0),2,None,None),
      (('M12',),comp(2,1,0,1,c,0),2,None,None),
      (('M23',),comp(1,2,0,1,c,0),9,'M12','H3'),
      (('M34','M45'),comp(1,1,1,1,c,0),2,None,None),
      (('M56',),comp(1,1,1,0,c+1,0),2,None,None),
      (('M67','drop'),comp(1,1,1,0,1,c),2,None,None),
    ],12)
    family('C',comp(1,1,2,1,c,0),[
      (('D1',),comp(1,2,1,c,0),12,'D1','old21'),
      (('D2',),comp(1,0,2,1,c,0),2,None,None),
      (('D3',),comp(1,1,1,1,c,0),2,None,None),
      (('D4',),comp(1,1,2,0,c,0),2,None,None),
      (('D5',),comp(1,1,2,1,c-1,0),2,None,None),
      (('M12',),comp(2,2,1,c,0),2,None,None),
      (('M23',),comp(1,3,1,c,0),9,'M12','H4'),
      (('M34',),comp(1,1,3,c,0),2,None,None),
      (('M45',),comp(1,1,2,c+1,0),2,None,None),
      (('M56','drop'),comp(1,1,2,1,c),2,None,None),
    ],11)
    family('E',comp(1,1,1,1,1,c,1),[
      (('D1',),comp(1,1,1,1,c,1),5,'M56','oldrow'),
      (('D2',),comp(1,0,1,1,1,c,1),8,'D7','A'),
      (('D3',),comp(1,1,0,1,1,c,1),14,None,None),
      (('D4',),comp(1,1,1,0,1,c,1),8,'D7','B'),
      (('D5',),comp(1,1,1,1,0,c,1),14,None,None),
      (('D6',),comp(1,1,1,1,1,c-1,1),9,'D7','newZ'),
      (('D7',),comp(1,1,1,1,1,c,0),9,'M12','oldFirst'),
      (('M12',),comp(2,1,1,1,c,1),8,'D6','oldFirst'),
      (('M23',),comp(1,2,1,1,c,1),14,None,None),
      (('M34',),comp(1,1,2,1,c,1),8,'D6','C'),
      (('M45',),comp(1,1,1,2,c,1),14,None,None),
      (('M56',),comp(1,1,1,1,c+1,1),2,None,None),
      (('M67',),comp(1,1,1,1,1,c+1),14,None,None),
      (('drop',),comp(1,1,1,1,1,c),12,'drop','oldS5'),
    ],14)
    AUDIT.check(completed==['H1','H2','H3','H4','Theta','A','B','C','E'],'complete acyclic new-helper order',completed)
    AUDIT.check([(f,op) for f,op,key in uses if key=='newZ']==[('E','D6')],'sole new external Z dependency',uses)
    X=comp(1,1,1,1,1,c,1,1)
    AUDIT.check(literal_reply(X,'drop')==known['E'],'claimed X_c(5,2) drop to proved E_c=1',f'{fmt(X)}->{fmt(known["E"])}')
    print('SCOPE_ACCEPT: all nine helper/interface values in stated even c>=4 domain; in particular X_c(5,1)=1 and X_c(5,2)!=1. No exact parent value or odd I equality assumed.',flush=True)
    print('N_STATES_SCOPE: every N state is used only for classification; all exclusions of value 1 come from verified literal replies to previously established value-one targets.',flush=True)
    return AUDIT.finish()


if __name__=='__main__':
    sys.exit(run())
