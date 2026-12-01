from itertools import permutations
from functools import lru_cache

def analyze(n, edges, odd_cycles):
    F = {frozenset(e) for e in edges}
    def fedge(a,b): return a != b and frozenset((a,b)) in F
    def gedge(a,b): return a != b and not fedge(a,b)
    vertex_to_cycle = {}
    canonical = []
    for cyc in odd_cycles:
        c = list(cyc)
        k = c.index(min(c)); c=c[k:]+c[:k]
        if c[1] > c[-1]: c=[c[0]]+list(reversed(c[1:]))
        c=tuple(c); canonical.append(c)
        for v in c:
            assert v not in vertex_to_cycle
            vertex_to_cycle[v]=c
        assert len(c)%2==1 and all(fedge(c[i],c[(i+1)%len(c)]) for i in range(len(c)))
    @lru_cache(None)
    def hwords(S):
        return tuple(p for p in permutations(S) if all(gedge(p[i],p[i+1]) for i in range(len(p)-1)))
    def cycs(p):
        seen=set(); out=[]
        for v in range(n):
            if v in seen: continue
            c=[]; w=v
            while w not in seen:
                seen.add(w); c.append(w); w=p[w]
            if len(c)>1: out.append(tuple(c))
        return out
    pos = set(); neg=[]; right=0
    for p in permutations(range(n)):
        if not all(p[i]==i or fedge(i,p[i]) for i in range(n)): continue
        S=tuple(i for i in range(n) if p[i]==i)
        s=n-len(S)
        ws=hwords(S)
        right+=(-1)**s*len(ws)
        if s:
            if s%2:
                neg.extend((p,w) for w in ws)
            else:
                pos.update((p,w) for w in ws)
    images={}
    for p,w in neg:
        oc=[c for c in cycs(p) if len(c)%2]
        chosen=min(oc, key=lambda c:min(c))
        Q=vertex_to_cycle[min(chosen)]
        assert set(Q)==set(chosen)
        orientation=0 if p[Q[0]]==Q[1] else 1
        candidates=[v for v in sorted(Q) if not w or gedge(v,w[0])]
        assert len(candidates)>=2
        v=candidates[orientation]
        q=list(p)
        for x in Q:q[x]=x
        k=Q.index(v); order=Q[k+1:]+Q[:k]
        for a,b in zip(order[::2],order[1::2]):q[a]=b;q[b]=a
        image=(tuple(q),(v,)+w)
        assert image in pos
        assert image not in images, (images.get(image),(p,w),image)
        # Explicit inverse, without using the stored input.
        q2, wp=image; v2=wp[0]; rest=wp[1:]
        Q2=vertex_to_cycle[v2]
        candidates2=[x for x in sorted(Q2) if not rest or gedge(x,rest[0])]
        orientation2=candidates2.index(v2)
        assert orientation2 in (0,1)
        recover=list(q2)
        direction=Q2 if orientation2==0 else (Q2[0],)+tuple(reversed(Q2[1:]))
        for a,b in zip(direction,direction[1:]+direction[:1]):recover[a]=b
        assert (tuple(recover),rest)==(p,w)
        images[image]=(p,w)
    per=sum(all(p[i]==i or gedge(i,p[i]) for i in range(n)) for p in permutations(range(n)))
    h=len(hwords(tuple(range(n))))
    assert per==right
    assert per-h==len(pos)-len(neg)
    assert per>=h
    return dict(n=n,per=per,H=h,positive_nonempty=len(pos),negative=len(neg),injective_images=len(images),gap=per-h)

cases=[
    ('empty_F_n0',0,[],[]),
    ('empty_F_n1',1,[],[]),
    ('F_triangle',3,[(0,1),(1,2),(2,0)],[(0,1,2)]),
    ('F_C5',5,[(i,(i+1)%5) for i in range(5)],[(0,1,2,3,4)]),
    ('F_two_triangles_bridge',6,[(0,1),(1,2),(2,0),(3,4),(4,5),(5,3),(2,3)],[(0,1,2),(3,4,5)]),
    ('F_triangle_C4_shared_vertex',6,[(0,1),(1,2),(2,0),(2,3),(3,4),(4,5),(5,2)],[(0,1,2)]),
    ('F_K23',5,[(a,b) for a in (0,1) for b in (2,3,4)],[]),
]
for name,n,edges,cycles in cases:
    print(name,analyze(n,edges,cycles))
