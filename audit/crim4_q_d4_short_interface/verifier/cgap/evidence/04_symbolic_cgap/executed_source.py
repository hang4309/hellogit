"""Independent incremental symbolic check, started only after the U1/U2 verdict was sealed."""
from pathlib import Path
import hashlib
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0,str(ROOT))
assert hashlib.sha256((ROOT/'verify_u1_u2.py').read_bytes()).hexdigest() == '2064b3233f63498baa985cd6131209579d8275130fed2ebcbbf9923371513a15'
# This is verifier-owned frozen bookkeeping, not author/Reviewer or old math code.
# The imported module's main() is not run. Its only old-code access is AST literals.
from verify_u1_u2 import T, tup, ODD3, audit_table, move, fmt, profile, delta, ACCEPTING, base_conjugation, small_mex

J=tup(2,0,0,0,T)
L=tup(1,1,0,0,0,T)
K=tup(2,0,0,0,T,0)
N=tup(1,1,0,0,0,T,0)
C=tup(1,1,0,0,1,T,1)
C0=tup(1,1,0,0,1,T,0)
A=tup(1,1,0,1,1,T,1)

TABLES=[
 ('J',J,ODD3,[
  ('D1',tup(1,0,0,0,T)), ('D5',tup(2,0,0,0,T-1)),
  ('M12,M23,M34,M45',tup(2,0,0,T)), ('drop',tup(2,0,0,0))]),
 ('L',L,ODD3,[
  ('D1',tup(1,0,0,0,T)), ('D2',tup(1,0,0,0,0,T)), ('D6',tup(1,1,0,0,0,T-1)),
  ('M12',J), ('M23,M34,M45,M56',tup(1,1,0,0,T)), ('drop',tup(1,1,0,0,0))]),
 ('K',K,ODD3,[
  ('D1',tup(1,0,0,0,T,0)), ('D5',tup(2,0,0,0,T-1,0)),
  ('M12,M23,M34,M45',tup(2,0,0,T,0)), ('M56,drop',J)]),
 ('N',N,ODD3,[
  ('D1',tup(1,0,0,0,T,0)), ('D2',tup(1,0,0,0,0,T,0)), ('D6',tup(1,1,0,0,0,T-1,0)),
  ('M12',K), ('M23,M34,M45,M56',tup(1,1,0,0,T,0)), ('M67,drop',L)]),
 ('Cgap',C,ODD3,[
  ('D1',tup(1,0,0,1,T,1)), ('D2',tup(1,0,0,0,1,T,1)), ('D5',tup(1,1,0,0,0,T,1)),
  ('D6',tup(1,1,0,0,1,T-1,1)), ('D7',C0), ('M12',tup(2,0,0,1,T,1)),
  ('M23,M34,M45',tup(1,1,0,1,T,1)), ('M56',tup(1,1,0,0,T+1,1)),
  ('M67',tup(1,1,0,0,1,T+1)), ('drop',tup(1,1,0,0,1,T))]),
]

def word(xs):
    return ''.join('E'*x+'N' for x in xs)

def check_bases():
    rows=[
      ('J1',(2,0,0,0,1),(1,4,0),1,'EENNNNEN','ENEEEENN'),
      ('L1',(1,1,0,0,0,1),(1,4,1),2,'ENENNNNEN','ENEEEENEN'),
      ('L drop',(1,1,0,0,0),(4,1),3,'ENENNNN','EEEENEN'),
      ('Cgap1',(1,1,0,0,1,1,1),(1,1,1,3,1),1,'ENENNNENENEN','ENENENEEENEN'),
    ]
    for name, source, expected, exact_value, source_word, target_word in rows:
        src_rows, target_rows, target = base_conjugation(source)
        assert target == expected
        actual_source_word=word(source)
        actual_target_word=actual_source_word[::-1].translate(str.maketrans('EN','NE'))
        assert actual_source_word == source_word and actual_target_word == target_word == word(expected)
        print(f'CONJUGATION {name}: {source}; rows={src_rows}; transpose_rows={target_rows}; increments={target}; word={source_word}; reverse_exchange={target_word}; accepted_exact_value={exact_value}')
    print('J1: S2 L_4=1; L1: S2 K_4=2; L drop: S2 bar-I_4=3; Cgap1: Three(t=3)=1. No zero-state inference supplies these positive values.')

PROFILES=[
 ('J D1; L D1',tup(1,0,0,0,T),('ENNNN',7,3,8,8,'N',5)),
 ('J D5',tup(2,0,0,0,T-1),('EENNNN',2,2,2,2,'N',5)),
 ('J zero merges',tup(2,0,0,T),('EENNN',5,3,8,8,'N',5)),
 ('L D2',tup(1,0,0,0,0,T),('ENNNNN',3,3,11,11,'N',14)),
 ('L D6',tup(1,1,0,0,0,T-1),('ENENNNN',13,2,12,12,'N',9)),
 ('L M12; K last',J,('EENNNN',2,3,4,4,'N',8)),
 ('L zero merges',tup(1,1,0,0,T),('ENENNN',10,3,4,4,'N',8)),
 ('K D1; N D1',tup(1,0,0,0,T,0),('ENNNN',7,3,8,8,'NN',2)),
 ('K D5',tup(2,0,0,0,T-1,0),('EENNNN',2,2,2,2,'NN',2)),
 ('K zero merges',tup(2,0,0,T,0),('EENNN',5,3,8,8,'NN',2)),
 ('N D2',tup(1,0,0,0,0,T,0),('ENNNNN',3,3,11,11,'NN',12)),
 ('N D6',tup(1,1,0,0,0,T-1,0),('ENENNNN',13,2,12,12,'NN',12)),
 ('N M12',K,('EENNNN',2,3,4,4,'NN',5)),
 ('N zero merges',tup(1,1,0,0,T,0),('ENENNN',10,3,4,4,'NN',5)),
 ('N last',L,('ENENNNN',13,3,15,15,'N',12)),
 ('C D1',tup(1,0,0,1,T,1),('ENNNEN',10,3,4,4,'NEN',2)),
 ('C D2',tup(1,0,0,0,1,T,1),('ENNNNEN',5,3,8,8,'NEN',5)),
 ('C D5',tup(1,1,0,0,0,T,1),('ENENNNN',13,3,15,15,'NEN',12)),
 ('C D6',tup(1,1,0,0,1,T-1,1),('ENENNNEN',3,2,9,9,'NEN',12)),
 ('C D7',C0,('ENENNNEN',3,3,11,11,'NN',12)),
 ('C M12',tup(2,0,0,1,T,1),('EENNNEN',5,3,8,8,'NEN',5)),
 ('C zero merges',tup(1,1,0,1,T,1),('ENENNEN',12,3,15,15,'NEN',12)),
 ('C M56',tup(1,1,0,0,T+1,1),('ENENNN',10,4,2,2,'NEN',5)),
 ('C M67',tup(1,1,0,0,1,T+1),('ENENNNEN',3,4,9,9,'N',12)),
 ('C drop',tup(1,1,0,0,1,T),('ENENNNEN',3,3,11,11,'N',14)),
]

def check_profiles():
    for name, child, expected in PROFILES:
        actual=profile(child,ODD3)
        assert actual == expected, (name,actual,expected)
        assert actual[3] == actual[4]
        print(f'PROFILE {name}: {actual}; P={actual[-1] in ACCEPTING}')
    for name, xs, expected_state in [('J fixed drop',(2,0,0,0),2),('L fixed drop',(1,1,0,0,0),13)]:
        actual=delta(0,word(xs))
        assert actual == expected_state
        print(f'FIXED PROFILE {name}: word={word(xs)}, final={actual}, P={actual in ACCEPTING}')
    # Independent literal verification of the A lower bound's old zero input.
    a_zero=tup(1,1,0,1,1,T-1,1)
    actual=profile(a_zero,ODD3)
    assert actual == ('ENENNENEN',12,2,12,12,'NEN',14)
    assert actual[-1] in ACCEPTING
    print(f'PROFILE A D6 zero: {actual}; P=True')
    print('25 manuscript variable profiles, 2 fixed profiles, and 1 A-zero profile verified using a seed plus EE identity, for all odd d>=3.')

def check_edges_and_domains():
    rows=[
      ('J smaller reply',tup(2,0,0,0,T-1),'D5',tup(2,0,0,0,T-2)),
      ('L smaller reply',tup(1,1,0,0,0,T-1),'D6',tup(1,1,0,0,0,T-2)),
      ('N middle reply',tup(1,1,0,0,0,T-1,0),'D2',tup(1,0,0,0,0,T-1,0)),
      ('C D2 reply',tup(1,0,0,0,1,T,1),'D1',tup(1,T,1)),
      ('C D5 reply',tup(1,1,0,0,0,T,1),'D7',N),
      ('C smaller reply',tup(1,1,0,0,1,T-1,1),'D6',tup(1,1,0,0,1,T-2,1)),
      ('C0 obstruction / C D7 reply',C0,'D5',N),
      ('C M12 reply',tup(2,0,0,1,T,1),'M45',tup(2,0,0,T+1,1)),
      ('C M56 reply',tup(1,1,0,0,T+1,1),'D2',tup(1,0,0,0,T+1,1)),
      ('C M67 reply',tup(1,1,0,0,1,T+1),'M56',tup(1,1,0,0,T+2)),
      ('A zero witness',A,'D6',tup(1,1,0,1,1,T-1,1)),
      ('A one witness',A,'D4',C),
      ('A two witness',A,'drop',tup(1,1,0,1,1,T)),
    ]
    for name,source,label,target in rows:
        actual=move(source,label,ODD3)
        assert actual == target, (name,actual,target)
        print(f'EDGE {name}: {fmt(source)} --{label}--> {fmt(actual)}; legal for odd d>=3')
    # Exact affine domain implications; only arithmetic at the parameter bound.
    domains=[('J/L/C same-family reply',-2,1,1),('R4 central reply',-1,2,0),('EvenL reply',1,4,0),('F3 reply',1,4,0),('Crow reply',2,5,1)]
    for label,shift,minimum,parity in domains:
        assert 3+shift == minimum and (3+shift)%2 == parity
        print(f'DOMAIN {label}: d+({shift}) >= {minimum}, parity={parity}; exact lower bound attained at d=3')
    print('J/L/C ranks are (d-1)/2, and each same-family reply d-2 lowers rank exactly 1. At d=3 the reply is its own actual d=1 base.')
    print('No EvenL(2) call occurs: its sole parameter is d+1>=4. No even J/L/K/C positive formula is assumed.')

def check_mex_and_dependency():
    # Each row stores only a theorem-proved exact value or the exact value of
    # its specified reply. It never computes a child game nimber.
    ledgers={
      'J':(1,[('exact',3),('reply',1),('exact',3),('exact',0)]),
      'L':(2,[('exact',3),('exact',0),('reply',2),('exact',1),('exact',1),('exact',3)]),
      'K':(2,[('exact',0),('exact',0),('exact',0),('exact',1)]),
      'N':(1,[('exact',0),('exact',3),('reply',1),('exact',2),('exact',2),('exact',2)]),
      'Cgap':(1,[('exact',0),('reply',1),('reply',1),('reply',1),('reply',1),('reply',1),('exact',2),('reply',1),('reply',1),('exact',0)]),
    }
    for name,(target,rows) in ledgers.items():
        exact_values={value for kind,value in rows if kind=='exact'}
        assert set(range(target)) <= exact_values
        assert all((kind=='exact' and value!=target) or (kind=='reply' and value==target) for kind,value in rows)
        print(f'MEX LOGIC {name}: target={target}, exact_values={sorted(exact_values)}, reply_exclusions={sum(kind=="reply" for kind,value in rows)}; all lower values present and target absent.')
    assert small_mex([0,1]) == 2
    deps={'old':[], 'frozen_U1_R4_F3':[], 'old_EvenL':[], 'J':['old'], 'L':['old','J'], 'K':['J','old'], 'N':['old','frozen_U1_R4_F3','K','L'], 'Cgap':['old','old_EvenL','frozen_U1_R4_F3','N'], 'C0_exclusion':['N'], 'A_lower':['old','Cgap']}
    done=set()
    order=[]
    pending=dict(deps)
    while pending:
        ready=sorted(name for name,inputs in pending.items() if set(inputs)<=done)
        assert ready, ('cycle',pending)
        for name in ready:
            done.add(name)
            order.append(name)
            del pending[name]
    print('ACYCLIC ORDER: '+' -> '.join(order))
    print('No node depends on U2, Bgap, A exact values, original D4, or the original parent. A lower bound uses only three explicit option values 0,1,2.')

def main():
    counts=[audit_table(*row) for row in TABLES]
    totals={key:sum(row[key] for row in counts) for key in ('raw','distinct','pairs')}
    assert totals=={'raw':46,'distinct':30,'pairs':87}
    print('CGAP FIVE TABLE TOTALS',totals)
    check_bases()
    check_profiles()
    check_edges_and_domains()
    check_mex_and_dependency()
    print('Completed only the promoted Cgap mathematics and its literal A lower-bound consequence; no SG evaluator, recursive expansion, parameter sweep, old code/test/certificate, or CI.')

if __name__=='__main__':
    main()
