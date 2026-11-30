"""Fresh independent verification of the new odd terminal-zero induction.

Previously checked M45 mathematics is consumed at its exact accepted scope;
it is not rerun. All old positive values are checked against frozen source
statements and domain predicates, not re-proved by old scripts or SG calls.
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
 ROOT/'even5_zero_author/CRIM4_Q_FIVE_LEFT_ODD_TERMINAL_ZERO.md':'f141326d85cb4af9cffe3cbee56d89050c46fc8f7248bed1fc393ffee136d7b3',
 ROOT/'even5_zero_author/terminal_support/CRIM4_Q_FIVE_LEFT_ZERO_M45_SUPPORT.md':'eed24c7f2ce4812103af46b92f90937056da87d7edac00edbf09e996f4ff7fdb',
 REPO/'research/CRIM4_COMPOSITION_GAME.md':'4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67',
 REPO/'research/CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md':'9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415',
 REPO/'research/CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md':'2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e',
 REPO/'research/CRIM4_Q_SIX_LEFT_ODD_U_SUPPORT.md':'d560d9f77b4d1a0c531d742d1ad8296e1cff56b77a4e5b2bfbd213d2ae73701f',
 REPO/'research/CRIM4_Q_SIX_LEFT_EVEN_BASE.md':'ca28a7450f505eb3c8a013ab9dde8aee1384f908b1cfe5c778a541712fed6a26',
 REPO/'research/CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION.md':'42ed578d2b84417d0ffb36d6b1b3a4d4f5037d38973ba4b66735e11798e6bcec',
 REPO/'research/CRIM4_Q_SIX_LEFT_V2_ZERO_REPLY_OBSTRUCTION.md':'aed65d89782d07c50251e343d6f2f57c130282fe6004dd6a919576e8afcdce44',
 REPO/'research/crim4_family_automaton_check.py':'74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66',
}


def fixed_word(xs):
    if any(x.k for x in xs):
        raise ValueError('Only a literal fixed word is allowed here')
    return ''.join('E'*x.b+'N' for x in xs)


def odd_domain(name, parameter, minimum, audit=AUDIT):
    audit.check(parameter.k>=0 and parameter.k%2==0 and parameter.b%2==1 and parameter.b>=minimum,
                f'{name} accepted odd domain',f'parameter={parameter}; minimum={minimum}')


def run():
    print('METHOD d=3+2h, h integer >=0; static full one-step tables only for new Ustar and Z; exact affine collision equations and DFA orbits. No SG evaluation or parameter sampling.',flush=True)
    head=subprocess.run(['git','rev-parse','HEAD'],cwd=REPO,text=True,capture_output=True,check=True).stdout.strip()
    AUDIT.check(head==HEAD,'fixed repository HEAD',head)
    data={p:verify_hash(p,s,AUDIT) for p,s in INPUTS.items()}
    dfa=LiteralDFA(data[REPO/'research/crim4_family_automaton_check.py'])
    source=lambda stem:data[REPO/f'research/{stem}.md'].decode()
    four=source('CRIM4_Q_FOUR_LEFT_ONES_REDUCTION')
    AUDIT.check('For every positive c, put A_c=(1,1,1,1,c).' in four and 'G(A_c)=1\\quad(c\\text{ odd})' in four,'accepted Four exact row statement','all positive odd parameters')
    u_source=source('CRIM4_Q_SIX_LEFT_ODD_U_SUPPORT')
    AUDIT.check('U_d=(2,1,1,0,d)' in u_source and 'G(U_d)=2\\qquad(d\\ge3\\text{ odd})' in u_source,'accepted odd-U exact statement','(2,1,1,0,d)=2, odd d>=3')
    k_source=source('CRIM4_Q_SIX_LEFT_EVEN_BASE')
    AUDIT.check('G(K)=1,\\qquad K=(2,1,1,1,1,1)' in k_source,'accepted K exact tuple/value','K=(2,1,1,1,1,1), G=1')
    v_source=source('CRIM4_Q_SIX_LEFT_V2_ZERO_REPLY_OBSTRUCTION')
    AUDIT.check('For every odd d>=3 define' in v_source and 'V^*_d=(2,0,1,1,d,0)' in v_source and 'G(V^*_d)=1' in v_source,'accepted Vstar exact tuple/value/domain','odd d>=3')
    h_source=source('CRIM4_Q_SIX_LEFT_V2_FIRST_MERGE_REDUCTION')
    AUDIT.check('H_d=(3,1,1,d,0), and H_d has value 1 for odd d>=3.' in h_source,'accepted H exact tuple/value/domain','odd d>=3, independent accepted support')
    print('REUSED_NEW_SUPPORT: run_01 accepted G(1,1,3,d,0)=1 for odd d>=3. Its tables/mathematics are not rerun.',flush=True)

    d=Affine(2,3)
    U=comp(2,1,1,0,d,0)
    table={
      'D1':comp(1,1,1,0,d,0),'D2':comp(2,0,1,0,d,0),
      'D3':comp(2,1,0,0,d,0),'D5':comp(2,1,1,0,d-1,0),
      'M12':comp(3,1,0,d,0),'M23':comp(2,2,0,d,0),
      'M34':comp(2,1,1,d,0),'M45':comp(2,1,1,d,0),
      'M56':comp(2,1,1,0,d),'drop':comp(2,1,1,0,d),
    }
    actual=check_table('Ustar_d',U,table,[['M34','M45'],['M56','drop']],AUDIT)
    parent_length=sum(U,Affine())+len(U)
    AUDIT.check(parent_length==d+10 and parent_length.b%2==1,'Ustar parent exact odd word length',str(parent_length))
    for op,child in table.items():
        if op in {'M56','drop'}:
            AUDIT.check(child==comp(2,1,1,0,d),f'Ustar/{op} accepted odd-U tuple',fmt(child))
            odd_domain(f'Ustar/{op}',d,3)
            dfa.prove_n(f'Ustar/{op}/N-consistency-only',child,AUDIT)
        else:
            if op!='D1':
                protected_even(f'Ustar/{op}',child,AUDIT)
            states=dfa.prove_p(f'Ustar/{op}',child,AUDIT)
            AUDIT.check(states=={2},f'Ustar/{op} exact claimed terminal state',sorted(states))
    prefix=dfa.word(0,fixed_word(comp(1,1,1,0)))
    after=dfa.word(prefix,'EEE')
    orbit,cycle=dfa.orbit(after)
    AUDIT.check((prefix,after,orbit,cycle,dfa.word(after,'NN'))==(7,8,(8,),0,2),'Ustar D1 full claimed state identity',(prefix,after,orbit,cycle,dfa.word(after,'NN')))
    facts={op:('known-2' if op in {'M56','drop'} else 'P') for op in table}
    AUDIT.check(set(facts)==set(actual) and all(x in {'P','known-2'} for x in facts.values()) and 'P' in facts.values(),'Ustar full mex-1 logic',sorted(facts.items()))
    print('DEDUCTION Ustar_d: all 8 distinct children have values 0 or 2, with 0 present; hence mex=1.',flush=True)

    Z1=comp(1,1,1,1,1,1,0)
    K=comp(2,1,1,1,1,1)
    word=fixed_word(Z1)
    conjugate=''.join('N' if letter=='E' else 'E' for letter in reversed(word))
    AUDIT.check(word=='EN'*6+'N','Z1 canonical word with retained trailing zero',word)
    AUDIT.check(conjugate==fixed_word(K)=='EEN'+'EN'*5,'Z1 exact conjugation to fixed K',conjugate)
    AUDIT.check(Z1!=comp(1,1,1,1,1,1,1),'Z1 is distinct from I1=S7',fmt(Z1))
    print('ACCEPTED_BASE: conjugation preserves the move graph and G; K=1 from fixed source gives Z1=1. No old K proof or Z1 game tree was run.',flush=True)

    Z=comp(1,1,1,1,1,d,0)
    table={
      'D1':comp(1,1,1,1,d,0),'D2':comp(1,0,1,1,1,d,0),
      'D3':comp(1,1,0,1,1,d,0),'D4':comp(1,1,1,0,1,d,0),
      'D5':comp(1,1,1,1,0,d,0),'D6':comp(1,1,1,1,1,d-1,0),
      'M12':comp(2,1,1,1,d,0),'M23':comp(1,2,1,1,d,0),
      'M34':comp(1,1,2,1,d,0),'M45':comp(1,1,1,2,d,0),
      'M56':comp(1,1,1,1,d+1,0),'M67':comp(1,1,1,1,1,d),
      'drop':comp(1,1,1,1,1,d),
    }
    actual=check_table('Z_d',Z,table,[['M67','drop']],AUDIT)
    p_claims={'D2':2,'D4':2,'M12':2,'M34':2,'M56':2,'M67':14,'drop':14}
    for op,child in table.items():
        if op in p_claims:
            states=dfa.prove_p(f'Z/{op}',child,AUDIT)
            AUDIT.check(states=={p_claims[op]},f'Z/{op} exact manuscript state',sorted(states))
        else:
            dfa.prove_n(f'Z/{op}/N-only',child,AUDIT)
    state_rows=[
       ('D2',comp(1,0,1,1,1),5,3,8,'NN',2),
       ('D4',comp(1,1,1,0,1),5,3,8,'NN',2),
       ('M12',comp(2,1,1,1),5,3,8,'NN',2),
       ('M34',comp(1,1,2,1),5,3,8,'NN',2),
       ('M56',comp(1,1,1,1),10,4,2,'NN',2),
       ('M67/drop',comp(1,1,1,1,1),3,3,11,'N',14),
    ]
    for op,prefix,claimed_prefix,offset,claimed_after,tail,claimed_final in state_rows:
        start=dfa.word(0,fixed_word(prefix))
        after=dfa.word(start,'E'*offset)
        orbit,cycle=dfa.orbit(after)
        observed=(start,after,orbit,cycle,dfa.word(after,tail))
        AUDIT.check(observed==(claimed_prefix,claimed_after,(claimed_after,),0,claimed_final),f'Z/{op} all listed state-table entries',observed)

    replies={
       'D1':('drop',comp(1,1,1,1,d),'fixed Four row',1),
       'D3':('M12',comp(2,0,1,1,d,0),'fixed Vstar',3),
       'D5':('M12',U,'new proved Ustar',3),
       'D6':('D6',comp(1,1,1,1,1,d-2,0),'smaller odd induction',None),
       'M23':('M12',comp(3,1,1,d,0),'fixed H',3),
       'M45':('M34',comp(1,1,3,d,0),'run01 new accepted M45 support',3),
    }
    for op,(move,target,dependency,minimum) in replies.items():
        observed=literal_reply(table[op],move)
        AUDIT.check(observed==target,f'Z/{op} literal {move} reply',f'{fmt(table[op])}->{fmt(observed)}; {dependency}')
        if minimum is not None:
            odd_domain(f'Z/{op} source {dependency}',d,minimum)
    previous=d-2
    AUDIT.check(previous==Affine(2,1) and d-previous==Affine(0,2),'induction strict positive decrease',f'd={d}, previous={previous}, difference={d-previous}')
    endpoint=tuple(Affine(0,x.b) for x in replies['D6'][1])
    AUDIT.check(endpoint==Z1,'induction h=0 endpoint exactly Z1',fmt(endpoint))
    shifted_previous=Affine(previous.k,previous.b+previous.k)
    AUDIT.check(shifted_previous==Affine(2,3),'induction h>=1 reparameterized h=1+j returns theorem domain',str(shifted_previous))
    AUDIT.check(table['D6'][5].b>=2,'second central decrement legal at endpoint and beyond',str(table['D6'][5]))
    mex_one('Z_d',{op:('P' if op in p_claims else 'reply-to-1') for op in table},actual,AUDIT)
    I=comp(1,1,1,1,1,d,1)
    AUDIT.check(literal_reply(I,'D7')==Z,'I_d actual final decrement to proved Z_d=1',f'{fmt(I)}->{fmt(Z)}')
    print('SCOPE_ACCEPT: Ustar_d=1, Z_d=1, and I_d!=1 for all odd d>=3. No even-interface, T_d, L_d or parent exact value follows.',flush=True)
    print('DEPENDENCY_DAG: fixed scopes + run01 support -> Ustar and independent conjugate Z1 base -> odd Z induction -> I exclusion. The only self-reference is Z_(d-2); no even interface premise.',flush=True)
    return AUDIT.finish()


if __name__=='__main__':
    sys.exit(run())
