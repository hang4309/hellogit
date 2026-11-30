#!/usr/bin/env python3
"""Independent scoped verifier; no SG evaluator, search, or repository imports.

Only literal DFA data are extracted from the pinned Python source. Existing
theorems are trusted at their stated domains; this program verifies their uses,
one-step operations, conjugations, complete named-parent lists and bookkeeping.
This is ordinary auditable Python, not a formal proof-assistant certificate.
"""
import argparse
import ast
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import subprocess

HEAD = "223f5a5a4ff4dbba708f4b3ad8f09a4ca261e899"
OLD = "51e8d15167099ac50de40762d6ab717c0592960a"
LEDGER_HASH = "a538876ffad4c198883c27aee0e43377f08de8aed859817d99ec65e9f2c89f9c"
CENTRAL_HASH = "1c9378efbd829d89c4c76e3cb96419fc1c429839ec6924b211519a95276c867a"
ENDPOINT_HASH = "977a55fd8d2c1ec51c900c4cb1869ae50a852a6875b4bebada3e42910a0826a3"
D3_HASH = "a758a75a5ba8894ee8f73f0480b902773afec5db73399dfdae6326063d17e058"
B6_HASH = "dacf79f6ff2bd17c7ac4ea6fcb8631119eb7dc7a21e87595ece876fb20efe780"
SOURCES = {
    "CRIM4_COMPOSITION_GAME.md": "4c2eca80442b11a3bc44334c7830ba93dbdb5440015d6912247baeb42dc7cb67",
    "CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md": "95923c94eec4b12ee0b6699c8e36f939c32d91bf173b136dc2b846e79d1343e6",
    "CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md": "9e0a8aa504a3b20c3f900f8f4f246e5d5aec85c7ed8afc242ec65d561c19a415",
    "CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md": "2dd99ae0beafe8a20137d4c6b13b06c5d4682727b98e8d108a8541b7c18b8a9e",
    "CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md": "39894967d3afb38ec7c3937ba17ff3bd679df31a2bf8f6e6b3edef63e9b88126",
    "CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md": "ba5afa2100691d0b2dfd81afb7ab5f86425759957eac5b03fceb0bb3872d06e9",
    "crim4_family_automaton_check.py": "74c0a8d24c7156c167249ec96c67c6e64993e58092fefcc12da68ff5c77c3a66",
}
EXPECTED_T = ((1,0),(2,3),(4,5),(6,7),(2,8),(8,2),(9,10),(8,3),
              (5,5),(11,12),(1,13),(9,14),(15,9),(15,10),(16,12),(12,12),(14,9))
EXPECTED_ACCEPT = {0,1,2,4,10,14,16}
EVIDENCE = []

def check(name, condition, observed):
    record = {"check": name, "passed": bool(condition), "observed": observed}
    EVIDENCE.append(record)
    if not condition:
        raise AssertionError(json.dumps(record, ensure_ascii=False))

def bind_bytes(name, data, expected):
    actual = hashlib.sha256(data).hexdigest()
    check(name + " SHA-256", actual == expected, actual)
    return data.decode("utf-8")  # Decoding follows the successful hash check.

def git_bytes(repo, commit, name):
    return subprocess.check_output(["git", "-C", str(repo), "show",
                                    commit + ":research/" + name])

def section(text, start, end):
    a = text.index(start)
    return text[a:text.index(end, a + len(start))]

def normalize(a):
    a = tuple(a)
    while a and a[0] == 0:
        a = a[1:]
    return a

def step(a, kind, i=0):
    """Apply exactly one supplied operation; never inspect its descendants."""
    a = tuple(a)
    if kind == "D":
        assert 0 <= i < len(a) and a[i] > 0
        return normalize(a[:i] + (a[i]-1,) + a[i+1:])
    if kind == "M":
        assert 0 <= i < len(a)-1
        return a[:i] + (a[i]+a[i+1],) + a[i+2:]
    assert kind == "Delete" and a
    return a[:-1]

def immediate(a):
    """The complete single-step list for a named parent only."""
    out = {"D"+str(i+1): step(a,"D",i) for i,x in enumerate(a) if x > 0}
    out.update({"M"+str(i+1)+str(i+2): step(a,"M",i) for i in range(len(a)-1)})
    out["Delete"] = step(a,"Delete")
    return out

def boundary(a):
    return "".join("E"*x+"N" for x in a)

def decode(word):
    assert not word or (word[0] == "E" and word[-1] == "N")
    return tuple(len(run) for run in word.split("N")[:-1])

def conjugate_word(a):
    return decode(boundary(a)[::-1].translate(str.maketrans("EN","NE")))

def conjugate_partition(a):
    rows, current = [], 0
    for x in a:
        current += x
        rows.append(current)
    transposed = [sum(s >= j for s in rows) for j in range(current,0,-1)]
    return tuple(x-y for x,y in zip(transposed,[0]+transposed[:-1]))

def table(text, start, end, has_state=False):
    result = {}
    for line in section(text,start,end).splitlines():
        cols = [s.strip() for s in line.split("|")]
        if len(cols) < 4:
            continue
        label = re.match(r"(D\d+|M\d+|Delete)",cols[1])
        if not label:
            continue
        m = re.search(r"\(([\d,\s]+)\)",cols[2])
        assert m, line
        key = label.group(1)
        assert key not in result
        child = tuple(int(x) for x in m.group(1).split(","))
        result[key] = (child,int(cols[3])) if has_state else child
    return result

def named_set(text):
    return set(re.findall(r"D\d+|M\d+",text))

def row_value(a):
    assert len(a)==5 and a[:4]==(1,1,1,1) and a[-1]>=1
    return 1 if a[-1]%2 else 2

def interface_value(a):
    assert len(a)==5 and a[:3]==(1,1,1) and a[-1]==1 and a[3]>=1
    return 1 if a[3]%2 else 2

def odd_spike_zero(a):
    spikes = [i for i,x in enumerate(a) if x != 1]
    return (len(spikes)==1 and a[spikes[0]]>=3 and a[spikes[0]]%2==1
            and (len(a)-1)%2==1)

def affine_step(a, kind, i=0):
    """A coordinate (c,k) means c+k*h for every integer h>=0."""
    if kind=="D":
        assert a[i][0]>=1 and a[i][1]>=0
        z = (a[i][0]-1,a[i][1])
        result = a[:i]+(z,)+a[i+1:]
        while result and result[0]==(0,0):
            result = result[1:]
        return result
    if kind=="M":
        z = tuple(x+y for x,y in zip(a[i],a[i+1]))
        return a[:i]+(z,)+a[i+2:]
    assert kind=="Delete"
    return a[:-1]

def affine_immediate(a):
    assert all(c>=1 and k>=0 or (c,k)==(0,0) for c,k in a)
    result = {"D"+str(i+1):affine_step(a,"D",i) for i,(c,k) in enumerate(a) if c>=1}
    result.update({"M"+str(i+1)+str(i+2):affine_step(a,"M",i) for i in range(len(a)-1)})
    result["Delete"] = affine_step(a,"Delete")
    return result

def collision_parameter(a,b):
    """Solve every coordinate equation exactly, rather than sample h."""
    if len(a)!=len(b):
        return None
    candidate = None
    for (ac,ak),(bc,bk) in zip(a,b):
        c,k = ac-bc,ak-bk
        if not k:
            if c:
                return None
        else:
            value = Fraction(-c,k)
            if candidate is not None and candidate!=value:
                return None
            candidate = value
    if candidate is None:
        return "all h>=0"
    return int(candidate) if candidate.denominator==1 and candidate>=0 else None

def parse_affine_child(text, minimum=3):
    m = re.search(r"\(([^)]+)\)",text)
    assert m, text
    result = []
    for token in m.group(1).split(","):
        token = token.strip()
        if token.isdigit():
            result.append((int(token),0))
        else:
            v = re.fullmatch(r"d([+-]\d+)?",token)
            assert v,token
            result.append((minimum+int(v.group(1) or 0),2))
    return tuple(result)

def parse_fixed_child(text):
    m = re.search(r"\(([^)]+)\)",text)
    assert m,text
    result = []
    for token in m.group(1).split(","):
        token=token.strip()
        if token.isdigit():
            result.append(int(token))
        else:
            v = re.fullmatch(r"(\d+)\^(\d+)",token)
            assert v,token
            result.extend([int(v.group(1))]*int(v.group(2)))
    return tuple(result)

def run_main(args):
    ledger = bind_bytes("ledger proof",args.ledger_proof.read_bytes(),LEDGER_HASH)
    central = bind_bytes("central proof",args.central_proof.read_bytes(),CENTRAL_HASH)
    endpoint = bind_bytes("endpoint proof",args.endpoint_proof.read_bytes(),ENDPOINT_HASH)
    d3_proof = bind_bytes("D3 proof",args.d3_proof.read_bytes(),D3_HASH)
    b6_proof = bind_bytes("B6 proof",args.b6_proof.read_bytes(),B6_HASH)
    source = {name: bind_bytes(HEAD+":"+name,git_bytes(args.repo,HEAD,name),sha)
              for name,sha in SOURCES.items()}
    old_q = bind_bytes(OLD+":Q",git_bytes(args.repo,OLD,"CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md"),
                       "deaa6f605f093593c383f3d08f6a93c89c39c9f52fe2adf7f97729146ef003f9")
    current_q = source["CRIM4_Q_FAMILY_SYMBOLIC_REDUCTION.md"]
    for start,end in [("## 2.","## 3."),("## 4.","## 5."),
                      ("### 7.2","### 7.3"),("### 7.3","### 7.4")]:
        a,b = section(old_q,start,end),section(current_q,start,end)
        check("old/current Q "+start,a==b,{"equal":a==b,"sha256":hashlib.sha256(a.encode()).hexdigest()})
    for name in ["CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md","CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md",
                 "CRIM4_Q_THREE_LEFT_ONES_INTERFACE.md","CRIM4_Q_FOUR_LEFT_ONES_BASE_CLOSURE.md"]:
        bind_bytes(OLD+":"+name,git_bytes(args.repo,OLD,name),SOURCES[name])

    # Extract two static assignments, without importing/executing the old program.
    raw = source["crim4_family_automaton_check.py"]
    T = ast.literal_eval(re.search(r"(?m)^TRANSITIONS\s*=\s*(\([\s\S]*?\n\))",raw).group(1))
    accepting = set(ast.literal_eval(re.search(r"(?m)^ACCEPTING\s*=\s*frozenset\((\{[^\n]+\})\)",raw).group(1)))
    check("exact 17-state DFA constants",T==EXPECTED_T and accepting==EXPECTED_ACCEPT,
          {"transitions":T,"accepting":sorted(accepting),"symbol_columns":["E","N"],"initial":0})
    def run(word, q=0):
        for letter in word:
            q = T[q][0 if letter=="E" else 1]
        return q
    def state(a):
        return run(boundary(a))
    def transform(word):
        return tuple(run(word,q) for q in range(17))
    def compose(a,b):
        return tuple(b[q] for q in a)
    for word in ["EE","ENEN"]:
        f = transform(word)
        check(word+" full-state idempotent closure",compose(f,f)==f,
              {"map":f,"closure_size_including_identity":2,"identity_distinct":f!=tuple(range(17))})
    q = run(boundary((1,1,0,1,1))+"E")
    check("all odd B_d finite-state closure",q==15 and run("EE",q)==q and run("N",q)==12,
          {"before_final_N":q,"E_squared_successor":run("EE",q),"all_odd_d_final_state":run("N",q)})

    parents = {"X5":(1,1,1,1,1,1,5),"Y":(1,1,1,1,1,1,4)}
    x, y = immediate(parents["X5"]), immediate(parents["Y"])
    lt = table(ledger,"## 2.","## 3.")
    ct = table(central,"## 2.","## 3.",True)
    check("X5 complete parsed fourteen-child list",lt==x and len(set(x.values()))==14,
          [{"move":k,"child":a,"state":state(a),"P":state(a) in accepting} for k,a in x.items()])
    observed_y = {k:(a,state(a)) for k,a in y.items()}
    check("Y complete parsed fourteen-child/state list",ct==observed_y and len(set(y.values()))==14,
          [{"move":k,"child":a,"state":state(a),"P":state(a) in accepting} for k,a in y.items()])
    p_x = {k for k,a in x.items() if state(a) in accepting}
    p_y = {k for k,a in y.items() if state(a) in accepting}
    check("exact P sets",p_x=={"D1","Delete"} and p_y=={"D2","D4","D6","M12","M34","M56","M67","Delete"},
          {"X5":sorted(p_x),"Y":sorted(p_y),"counts":[len(p_x),len(p_y)]})

    identities = [((1,0,1,1,1,1),(1,1,1,1,2)),
                  ((1,1,0,1,1,1),(1,1,1,2,1)),
                  ((1,1,1,0,1,1),(1,1,2,1,1))]
    for a,b in identities:
        w,p = conjugate_word(a),conjugate_partition(a)
        check("two independent conjugations "+str(a),w==p==b,{"source":a,"word_method":w,"partition_method":p})
    axis = conjugate_word(parents["X5"])
    check("conjugation is not an axis swap",axis != (5,1,1,1,1,1,1),
          {"actual_conjugate":axis,"axis_swap_candidate":(5,1,1,1,1,1,1)})

    def witness(name, parent, kind, i, target, value, theorem):
        actual = step(parent,kind,i)
        if theorem=="odd-spike odd-total":
            valid = value==0 and odd_spike_zero(target) and state(target) in accepting
        elif theorem=="Four II":
            valid = row_value(target)==value
        elif theorem=="Four II via conjugation":
            valid = row_value(conjugate_word(target))==value
        elif theorem=="Interface":
            valid = interface_value(target)==value
        elif theorem=="Interface via conjugation":
            valid = interface_value(conjugate_word(target))==value
        elif theorem=="Closure 3.1":
            valid = target==(1,1,2,0,1) and value==2
        else:
            raise AssertionError(theorem)
        check(name,actual==target and valid,
              {"from":parent,"operation":[kind,i+1] if kind!="Delete" else [kind],
               "actual_target":actual,"fixed_value":value,"source":theorem})
    W = [
      ("D2 zero",x["D2"],"M",0,(1,1,1,1,1,5),0,"odd-spike odd-total"),
      ("D2 one",x["D2"],"D",0,(1,1,1,1,5),1,"Four II"),
      ("D2 two",x["D2"],"Delete",0,(1,0,1,1,1,1),2,"Four II via conjugation"),
      ("M56 zero",x["M56"],"D",4,(1,1,1,1,1,5),0,"odd-spike odd-total"),
      ("M56 one",x["M56"],"M",4,(1,1,1,1,7),1,"Four II"),
      ("M56 two",x["M56"],"Delete",0,(1,1,1,1,2),2,"Four II"),
      ("M67 zero",x["M67"],"D",5,(1,1,1,1,1,5),0,"odd-spike odd-total"),
      ("M67 one",x["M67"],"M",4,(1,1,1,1,7),1,"Four II"),
      ("M67 two",x["M67"],"D",0,(1,1,1,1,6),2,"Four II"),
      ("D3 two",x["D3"],"Delete",0,(1,1,0,1,1,1),2,"Interface via conjugation"),
      ("M45 two",x["M45"],"Delete",0,(1,1,1,2,1),2,"Interface"),
      ("middle terminal target avoids two",(1,1,2,1,1),"D",3,(1,1,2,0,1),2,"Closure 3.1"),
      ("H zero",y["D1"],"D",5,(1,1,1,1,1,3),0,"odd-spike odd-total"),
      ("H one",y["D1"],"Delete",0,(1,1,1,1,1),1,"Four II"),
      ("H two",y["D1"],"D",0,(1,1,1,1,4),2,"Four II")]
    for item in W:
        witness(*item)
    check("D4/M34 failed terminal route targets",
          conjugate_word(step(x["D4"],"Delete"))==step(x["M34"],"Delete")== (1,1,2,1,1),
          {"D4_drop":step(x["D4"],"Delete"),"M34_drop":step(x["M34"],"Delete"),"target_avoids_2":True})

    lower_three = {"D2","M56","M67"}
    excluded_two = p_x | lower_three | {"D3","M45"}
    remaining_two = set(x)-excluded_two
    possible_one = set(x)-p_x-lower_three
    recorded_two = named_set(ledger.split("no-two obligations are",1)[1].split("$$",2)[1])
    recorded_one = named_set(ledger.split("remaining possible one-witness set",1)[1].split("$$",2)[1])
    check("ledger complete exclusions/candidates",remaining_two==recorded_two and possible_one==recorded_one,
          {"excluded_two":sorted(excluded_two),"remaining_two":sorted(remaining_two),"possible_one":sorted(possible_one),"counts":[7,7,9]})
    remaining_one = set(y)-p_y-{"D1"}
    recorded_u = named_set(section(central,"## 4.","The complete table"))
    check("central exact five-obligation complement",remaining_one==recorded_u=={"D3","D5","D7","M23","M45"},
          {"known_zero_count":len(p_y),"known_lower_three":["D1"],"remaining_no_one":sorted(remaining_one),
           "mex_logic":"G(Y)=1 iff none of these five has value 1; zero is present"})

    # Polynomial pairs (constant, h coefficient) prove the arbitrary odd run.
    one,zero,d = (1,0),(0,0),(1,2)
    b = (one,one,zero,one,one,d)
    target = (one,one,one,one,d)
    def affine_merge(seq,i):
        z = tuple(a+b for a,b in zip(seq[i],seq[i+1]))
        return seq[:i]+(z,)+seq[i+2:]
    check("B_(1+2h) symbolic zero-removal identities",
          affine_merge(b,1)==affine_merge(b,2)==target and d[0]>=1 and d[0]%2==1 and d[1]%2==0,
          {"parameter_domain":"integer h>=0; d=1+2h", "source":b,"either_merge_target":target,"target_fixed_value":1,
           "consequence":"G(B_d)!=1 for every positive odd d"})
    actual_b5 = step(y["D3"],"M",5)
    check("central D3 candidate reply is B5",actual_b5==(1,1,0,1,1,5),
          {"actual_target":actual_b5,"target_avoids_one":True,"no_obligation_closed":True})

    terminal_domain = lambda u,v: u>=0 and u%2==0 and v>=2 and v%2==0
    strip_domain = lambda u,d,n: u==4 and d>=5 and d%2==1 and n>=2 and n%2==0
    check("source-domain boundary rejection",
          not terminal_domain(6,0) and not strip_domain(6,5,0) and not strip_domain(4,5,0),
          {"terminal_zero_lemma_at_u6_v0":False,"positive_even_strip_at_u6_v0":False,
           "positive_even_strip_at_u4_v0":False,"odd_B_d_minimum":1,"odd_spike_P_minimum":3,
           "X3_6_0_state":state(y["D7"]),"X3_6_0_only_conclusion":"nonzero, no exclusion of value 1"})

    # New endpoint: a finite complete single-step table, not an SG search.
    endpoint_h = (1,2,1,1,0)
    h_children = immediate(endpoint_h)
    h_table = []
    for line in section(endpoint,"## 3.","The fixed exclusion").splitlines():
        columns = [v.strip() for v in line.split("|")]
        if len(columns)<4:
            continue
        found = re.fullmatch(r"\(([\d,\s]+)\)",columns[2])
        if found:
            h_table.append(tuple(int(v) for v in found.group(1).split(",")))
    h_unique = set(h_children.values())
    check("endpoint H nine raw/eight distinct complete table",
          len(h_children)==9 and len(h_unique)==8 and len(h_table)==8 and set(h_table)==h_unique
          and h_children["M45"]==h_children["Delete"],
          {"raw_count":len(h_children),"distinct_count":len(h_unique),"operations":h_children,
           "only_duplicate":["M45","Delete"],"parsed_table":h_table})

    new_conjugations = [((1,1,1,1,0),(2,1,1,1)),
                        ((1,2,1,0,0),(3,1,0,1)),
                        (endpoint_h,(2,1,1,0,1)),
                        ((1,1,1,1,0,1),(1,2,1,1,1)),
                        ((1,1,1,1,1,0),(2,1,1,1,1))]
    for a,b in new_conjugations:
        w,p = conjugate_word(a),conjugate_partition(a)
        check("endpoint two-method conjugation "+str(a),w==p==b,
              {"source":a,"word_method":w,"partition_method":p})

    four = source["CRIM4_Q_FOUR_LEFT_ONES_REDUCTION.md"]
    old = source["CRIM4_Q_POSITIVE_AUXILIARY_LEMMAS.md"]
    domain_records = [
        {"family":"N_c=(1,1,0,c,0)","parameter":1,"domain":"positive odd c",
         "value":1,"source":"Four III.2 (2.4)"},
        {"family":"D^0_c=(2,0,c,0)","parameter":1,"domain":"positive odd c",
         "value":2,"source":"Four III.2 (2.2)"},
        {"family":"(3,1,d,0)","parameter":1,"domain":"positive odd d",
         "value":1,"source":"Four III.4 (4.1)"},
        {"family":"V_c=(1,3,c,0)","parameter":1,"domain":"positive odd c",
         "value":3,"source":"Four III.3"},
        {"family":"U_c=(1,2,c,0)","parameter":2,"domain":"even c>=2",
         "value":3,"source":"Four III.3 (3.3)"},
        {"family":"F_d,k(q)=(d,1^q,0^k,1)","parameters":{"d":4,"k":1,"q":0},
         "domain":"d>=3, k>=1, q>=0, d+k odd","value":2,"source":"Old Theorem 4"}]
    source_markers = ["G(N_c)=1\\ (c\\text{ odd})", "G(D^0_c)=2\\ (c\\text{ odd})",
                      "G(3,1,d,0)=1\\quad(d\\text{ odd})", "V_c=(1,3,c,0)",
                      "G(U_c)=3\\quad(c\\ge2\\text{ even})"]
    check("endpoint precise fixed-source d=1/even/F domains",
          all(marker in four for marker in source_markers)
          and "d\\ge3,\\ k\\ge1,\\ q\\ge0,\\ d+k\\text{ odd}" in old,
          domain_records)
    check("old H theorem does not include d=1",
          "G(H_d)=G(1,2,1,d,0)=2\\quad(d\\ge3\\text{ odd})" in four and not (1>=3),
          {"old_odd_lower_bound":3,"new_single_endpoint":1,
           "old_plus_endpoint_domain":"all positive odd d","no_old_case_recomputed":True})

    # These imported values are exact theorem instances, not recursive evaluations.
    w_parent = (1,2,0,1,0)
    w_targets = [step(w_parent,"M",0),step(w_parent,"D",1),step(w_parent,"D",0)]
    protected = lambda a: boundary(a).startswith("EE") and boundary(a).endswith("NN") and len(boundary(a))%2==0
    check("new W three legal witnesses and domains",
          w_targets==[(3,0,1,0),(1,1,0,1,0),(2,0,1,0)]
          and protected(w_targets[0]) and state(w_targets[0]) in accepting,
          {"from":w_parent,"targets":w_targets,"fixed_values":[0,1,2],
           "zero_word":boundary(w_targets[0]),"zero_state":state(w_targets[0]),
           "one_source":"Four III.2 (2.4), c=1","two_source":"Four III.2 (2.2), c=1",
           "conclusion":"G(W)>=3"})
    f_target = step((3,1,0,1),"M",0)
    check("H fourth decrement exclusion exact F instance",
          conjugate_word(h_children["D4"])==(3,1,0,1) and f_target==(4,0,1)
          and 4>=3 and 1>=1 and 0>=0 and (4+1)%2==1,
          {"H_child":h_children["D4"],"conjugate":(3,1,0,1),"merge_target":f_target,
           "target_value":2,"source":"Old Theorem 4 with (d,k,q)=(4,1,0)"})
    zero_h = h_children["D1"]
    h_classes = {
        (2,1,1,0):"0",
        (1,1,1,1,0):">=3 by conjugate fixed Four II.1",
        (1,2,0,1,0):">=3 by new W witnesses",
        (1,2,1,0,0):"!=2 by conjugate F reply",
        (3,1,1,0):"1 by Four III.4 d=1",
        (1,3,1,0):"3 by Four III.3 d=1",
        (1,2,2,0):"3 by Four III.3 c=2",
        (1,2,1,1):">=3 by fixed Four II.1",
    }
    check("complete H mex premises",
          set(h_classes)==h_unique and protected(zero_h) and state(zero_h) in accepting
          and h_children["M12"]==(3,1,1,0),
          {"each_distinct_child":[{"child":a,"established":s} for a,s in h_classes.items()],
           "zero_present":zero_h,"one_present":h_children["M12"],"every_child_avoids_two":True,
           "mex_conclusion":"G(1,2,1,1,0)=2","conjugate_conclusion":"G(2,1,1,0,1)=2"})

    p_named = {"P0":(2,1,1,1,1),"P1":(1,2,1,1,1),"P2":(1,1,2,1,1)}
    p_ops = {"P0":(("M",0),("D",0),("D",3)),
             "P1":(("M",0),("D",1),("D",4)),
             "P2":(("M",2),("D",2),("D",3))}
    expected_targets = {
        "P0":[(3,1,1,1),(1,1,1,1,1),(2,1,1,0,1)],
        "P1":[(3,1,1,1),(1,1,1,1,1),endpoint_h],
        "P2":[(1,1,3,1),(1,1,1,1,1),(1,1,2,0,1)]}
    for name,a in p_named.items():
        targets = [step(a,kind,index) for kind,index in p_ops[name]]
        check(name+" three explicit witness operations",
              targets==expected_targets[name] and odd_spike_zero(targets[0])
              and state(targets[0]) in accepting and row_value(targets[1])==1,
              {"parent":a,"operations":[[kind,index+1] for kind,index in p_ops[name]],
               "operation_indices":"one based","targets":targets,"target_values":[0,1,2],
               "SG2_source":"new H/H conjugate" if name!="P2" else "fixed Closure 3.1",
               "conclusion":"at least 3; exact value not assigned"})

    terminal_map = {"D4":"P2","D5":"P1","D6":"P0","M12":"P0","M23":"P1","M34":"P2"}
    terminal_evidence = []
    for name,p_name in terminal_map.items():
        target = step(x[name],"Delete")
        normalized_target = conjugate_word(target) if name.startswith("D") else target
        check("terminal failure "+name,normalized_target==p_named[p_name],
              {"parent_child":x[name],"drop_target":target,"identified_target":p_name,
               "conjugated":name.startswith("D"),"target_lower_bound":3,
               "does_not_exclude_parent_value_2":True})
        terminal_evidence.append({"move":name,"target":target,"target_family":p_name,"target_bound":">=3"})
    central_drop = step(x["D7"],"Delete")
    check("all seven remaining no-two terminal routes fail",
          set(terminal_map)|{"D7"}==remaining_two and central_drop==(1,1,1,1,1,1)
          and state(central_drop) in accepting,
          {"six_noncentral":terminal_evidence,"central_drop":central_drop,"central_drop_value":0,
           "no_parent_obligation_closed":True,"no_SG1_witness_found":True})

    # The direct D3 route uses only the fixed row/interface values and DFA.
    a_one,a_zero,a_d = (1,0),(0,0),(3,2)
    yd = (a_one,a_one,a_zero,a_one,a_one,a_one,a_d)
    yd_operations = affine_immediate(yd)
    yd_unique = set(yd_operations.values())
    parsed_d3 = []
    for line in section(d3_proof,"## 2.","## 3.").splitlines():
        cols = [s.strip() for s in line.split("|")]
        if len(cols)>=5 and re.fullmatch(r"\d+",cols[3]):
            parsed_d3.append((parse_affine_child(cols[2]),int(cols[3])))
    check("D3 complete affine thirteen-operation/twelve-child list",
          len(yd_operations)==13 and len(yd_unique)==12 and len(parsed_d3)==12
          and {a for a,q in parsed_d3}==yd_unique and "D3" not in yd_operations,
          {"parameter":"d=3+2h, integer h>=0","raw_count":len(yd_operations),
           "distinct_symbolic_count":len(yd_unique),"operations":yd_operations})
    collisions = []
    op_items = list(yd_operations.items())
    for i,(name,a) in enumerate(op_items):
        for other,b in op_items[i+1:]:
            parameter = collision_parameter(a,b)
            if parameter is not None:
                collisions.append({"operations":[name,other],"parameter":parameter})
    check("D3 exact affine collision equations",
          collisions==[{"operations":["M23","M34"],"parameter":"all h>=0"}],
          {"collisions":collisions,"pair_equations_solved":len(op_items)*(len(op_items)-1)//2,
           "parameter_dependent_additional_collisions":0})

    def affine_dfa(a):
        variable = [i for i,(c,k) in enumerate(a) if k]
        assert len(variable)<=1
        if not variable:
            q=run(boundary(tuple(c for c,k in a)))
            return {q},{"fixed_state":q}
        i=variable[0]
        assert a[i][1]==2
        prefix=boundary(tuple(c for c,k in a[:i]))+"E"*a[i][0]
        suffix="N"+boundary(tuple(c for c,k in a[i+1:]))
        q=run(prefix)
        orbit=[]
        while q not in orbit:
            orbit.append(q)
            q=run("EE",q)
        finals={run(suffix,s) for s in orbit}
        return finals,{"orbit":orbit,"cycle_starts_at_index":orbit.index(q),"states":sorted(finals)}
    d3_states = {}
    d3_orbits = []
    for a,expected in parsed_d3:
        states,orbit = affine_dfa(a)
        check("D3 arbitrary-run row "+str(a),states=={expected},
              {"affine_child":a,"claimed_state":expected,"exact_closure":orbit})
        d3_states[a]=expected
        d3_orbits.append(orbit)
    d3_zero = {a for a,q in d3_states.items() if q in accepting}
    d3_known_no_one = d3_zero|{yd_operations["D1"],yd_operations["Delete"]}
    d3_unknown = yd_unique-d3_known_no_one
    d3_u_names = ["D2","D4","D5","D7","M45","M67"]
    check("D3 exact six-condition complement",
          len(d3_zero)==4 and len(d3_unknown)==6 and d3_unknown=={yd_operations[k] for k in d3_u_names},
          {"four_distinct_P_children":sorted(d3_zero),
           "unresolved_operation_names":d3_u_names,"unresolved_children":[yd_operations[k] for k in d3_u_names],
           "D1_avoids_one_by_reply":True,"drop_fixed_value":2,
           "logical_conclusion":"G(Y_d)=1 iff all six avoid 1; otherwise G(Y_d)>=3; always G(Y_d) not in {0,2}"})
    row_reply = affine_step(yd_operations["D1"],"M",0)
    drop_d3 = tuple(c for c,k in yd_operations["Delete"])
    check("D3 fixed positive-value source applications",
          row_reply==(a_one,a_one,a_one,a_one,a_d) and a_d[0]>=1 and a_d[0]%2==1 and a_d[1]%2==0
          and conjugate_word(drop_d3)==conjugate_partition(drop_d3)==(1,1,1,2,1)
          and interface_value(conjugate_word(drop_d3))==2,
          {"D1_merge_target":row_reply,"row_domain":"every positive odd terminal coordinate; d>=3 is included",
           "row_value":1,"drop_target":drop_d3,"conjugate":conjugate_word(drop_d3),"drop_value":2,
           "dependencies":"fixed Four II and Interface only; no new endpoint/central input"})
    check("selected parent D3 is Y5",
          tuple(c+k for c,k in yd)==x["D3"],
          {"selected_d":5,"h":1,"actual_parent_D3":x["D3"],"witness_still_unproved":True})

    b6=(1,1,0,1,1,6)
    v=(2,0,1,1,6)
    b6_operations=immediate(b6)
    b6_unique=set(b6_operations.values())
    parsed_b6=[]
    for line in section(b6_proof,"## 2.","## 3.").splitlines():
        cols=[s.strip() for s in line.split("|")]
        if len(cols)>=5 and re.fullmatch(r"\d+",cols[3]):
            parsed_b6.append((parse_fixed_child(cols[2]),int(cols[3])))
    raw=list(b6_operations.items())
    duplicates=[(name,other) for i,(name,a) in enumerate(raw) for other,b in raw[i+1:] if a==b]
    check("B6 complete eleven-operation/ten-child table and states",
          len(b6_operations)==11 and len(b6_unique)==10 and len(parsed_b6)==10
          and {a for a,q in parsed_b6}==b6_unique and all(state(a)==q for a,q in parsed_b6)
          and duplicates==[("M23","M34")] and "D3" not in b6_operations,
          {"raw_count":11,"distinct_count":10,"duplicate_operations":duplicates,
           "operations":b6_operations,"parsed_children":[{"child":a,"state":state(a)} for a,q in parsed_b6]})
    check("B6 fixed theorem-domain statements",
          "G(H_c)=1\\ (c\\text{ odd})" in four
          and "C_c=(1,1,0,0,c)&1&2" in four and "All four hold for positive c." in four
          and "G(Z_c)=1\\quad(c\\ge2\\text{ even})" in four
          and "| (1,1,2,1) | decrement 2 to S4 |" in four,
          {"H_7":"Four II.2 (2.2), positive odd c=7, value 1",
           "C_7":"Four II (0.1), positive odd c=7, value 1",
           "Z_6":"Four II.2 (2.1), even c=6>=2, value 1",
           "A_5":"Four II, positive odd c=5, value 1",
           "A_6":"Four II, positive even c=6, value 2",
           "drop_conjugate":"fixed internal S5 row child (1,1,2,1), value >=3"})
    b6_reply_data=[
        ("D2","M",4,(1,0,0,1,7),"H"),
        ("D4","M",4,(1,1,0,0,7),"C"),
        ("D5","M",3,(1,1,0,1,6),"Z"),
        ("D6","M",1,(1,1,1,1,5),"A"),
        ("M45","D",3,(1,1,0,1,6),"Z"),
        ("M56","D",3,(1,1,0,0,7),"C")]
    b6_replied=set()
    for name,kind,index,target,family in b6_reply_data:
        actual=step(b6_operations[name],kind,index)
        c=target[-1]
        prefixes={"H":(1,0,0,1),"C":(1,1,0,0),"Z":(1,1,0,1),"A":(1,1,1,1)}
        domain = c>=2 and c%2==0 if family=="Z" else c>=1 and c%2==1
        check("B6 fixed SG1 reply from "+name,
              actual==target and target[:4]==prefixes[family] and len(target)==5 and domain,
              {"from":b6_operations[name],"operation":[kind,index+1],"actual_target":actual,
               "source_family":family,"parameter":c,"target_value":1,"source_domain_met":domain})
        b6_replied.add(b6_operations[name])
    b6_zero={a for a in b6_unique if state(a) in accepting}
    b6_drop=b6_operations["Delete"]
    b6_fixed_two=b6_operations["M23"]
    b6_resolved=b6_zero|b6_replied|{b6_drop,b6_fixed_two}
    check("B6 exact single-obligation mex reduction",
          b6_zero=={b6_operations["D1"]} and len(b6_replied)==6
          and row_value(b6_fixed_two)==2
          and conjugate_word(b6_drop)==conjugate_partition(b6_drop)==(1,1,2,1)
          and b6_unique-b6_resolved=={v} and b6_operations["M12"]==v,
          {"zero_child":b6_operations["D1"],"six_fixed_SG1_reply_rows":[r[0] for r in b6_reply_data],
           "SG2_child":b6_fixed_two,"drop_child":b6_drop,"drop_conjugate":conjugate_word(b6_drop),
           "drop_lower_bound":3,"only_unresolved_child":v,
           "logical_conclusion":"G(B6)=1 iff G(V)!=1; if G(V)=1 then G(B6)>=3",
           "V_moves_enumerated":False})
    check("B6/D3 frozen dependency and conditional consequences",
          D3_HASH in b6_proof and step(x["D3"],"M",5)==b6,
          {"Y5":x["D3"],"merge_final_pair":b6,"D3_frozen_hash":D3_HASH,
           "if_V_not_one":"B6=1 and Y5>=3, so Y5 cannot be the parent SG1 witness",
           "if_V_equals_one":"B6>=3; the other five D3 no-one obligations remain",
           "unconditional_positive_value_assigned":False})
    return {"scope":"independent verification of five frozen partial proofs; endpoint H=2 included",
            "fixed_head":HEAD,"old_ledger_checkpoint":OLD,"checks":EVIDENCE,
            "unproved":{"X5_6_0_value":True,"SG1_witness":True,"Y_value_1":True,
                        "parent_remaining_no_two":sorted(remaining_two),"central_remaining_no_one":sorted(remaining_one),
                        "direct_D3_remaining_no_one":[{"name":"U"+str(i+1),"operation":k,
                            "at_d5":[c+s for c,s in yd_operations[k]]} for i,k in enumerate(d3_u_names)],
                        "B6_value_or_one_obligation":True,"V_value_or_no_one":True,"V":v},
            "method_limits":["No SG recursion/evaluator","No game-tree expansion","No parameter grid",
                             "No old program/test/certificate/CI executed","No source theorem reproved",
                             "Ordinary Python verification, not a formal proof-assistant certificate"],
            "status":"all scoped checks passed"}

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo",required=True,type=Path)
    ap.add_argument("--ledger-proof",required=True,type=Path)
    ap.add_argument("--central-proof",required=True,type=Path)
    ap.add_argument("--endpoint-proof",required=True,type=Path)
    ap.add_argument("--d3-proof",required=True,type=Path)
    ap.add_argument("--b6-proof",required=True,type=Path)
    ap.add_argument("--output",required=True,type=Path)
    args = ap.parse_args()
    report = run_main(args)
    args.output.write_text(json.dumps(report,indent=2,ensure_ascii=False)+"\n")
    print(json.dumps({"status":report["status"],"checks":len(EVIDENCE),"output":str(args.output),
                      "parent_remaining_no_two":report["unproved"]["parent_remaining_no_two"],
                      "central_remaining_no_one":report["unproved"]["central_remaining_no_one"]},indent=2))

if __name__=="__main__":
    main()
