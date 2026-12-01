from functools import lru_cache
from itertools import combinations

def counts(n, edges):
    adj = [set() for _ in range(n)]
    for a,b in edges:
        adj[a].add(b); adj[b].add(a)
    h = [0] * (1 << n)
    h[0] = 1
    dp = [[0]*n for _ in range(1 << n)]
    for v in range(n): dp[1 << v][v] = 1
    for s in range(1,1 << n):
        for v in range(n):
            if (s >> v) & 1:
                if s != 1 << v:
                    dp[s][v] = sum(dp[s ^ (1 << v)][w] for w in adj[v] if (s >> w)&1)
        h[s] = sum(dp[s])
    c = [0]*(1 << n)
    c[0] = 1
    for s in range(1,1 << n):
        vertices=[v for v in range(n) if (s>>v)&1]
        @lru_cache(None)
        def rec(row, used):
            if row == len(vertices): return 1
            v = vertices[row]
            return sum(rec(row+1, used | (1<<w)) for w in vertices
                       if not ((used>>w)&1) and (w==v or w in adj[v]))
        c[s] = rec(0,0)
    return h,c

def add(a,b): return [x+y for x,y in zip(a,b)]
def sub(a,b): return [x-y for x,y in zip(a,b)]
def mul(a,b):
    out=[0]*len(a)
    for s,av in enumerate(a):
        if not av: continue
        for t,bv in enumerate(b):
            if bv and not(s&t): out[s|t] += av*bv
    return out

def embed(a,offset,total):
    out=[0]*(1 << total)
    for s,v in enumerate(a): out[s << offset]=v
    return out

def trial(name, n1,e1,n2,e2):
    n=n1+n2
    h1,c1=counts(n1,e1); h2,c2=counts(n2,e2)
    p1=embed(h1,0,n); p1[0]=0
    p2=embed(h2,n1,n); p2[0]=0
    z1=embed(c1,0,n); z2=embed(c2,n1,n)
    one=[0]*(1<<n); one[0]=1
    q=mul(p1,p2)
    denom=sub(one,q)
    base=e1+[(a+n1,b+n1) for a,b in e2]
    joined=base+[(a,b+n1) for a in range(n1) for b in range(n2)]
    hj,cj=counts(n,joined)
    hu,cu=counts(n,base)
    assertions={
        'join_path': mul(hj,denom)==mul(add(one,p1),add(one,p2)),
        'join_cover': mul(cj,denom)==mul(z1,z2),
        'union_path': hu==add(add(one,p1),p2),
        'union_cover': cu==mul(z1,z2),
    }
    assert all(assertions.values()), (name,assertions)
    print(name, assertions, 'join_full', {'H':hj[-1],'C':cj[-1]}, 'coefficients_checked',1<<n)

if __name__=='__main__':
    trial('K1 join K1',1,[],1,[])
    trial('I2 join I2',2,[],2,[])
    trial('P3 join P3',3,[(0,1),(1,2)],3,[(0,1),(1,2)])
    trial('P3 join C4',3,[(0,1),(1,2)],4,[(0,1),(1,2),(2,3),(3,0)])
    trial('I2 join C5',2,[],5,[(0,1),(1,2),(2,3),(3,4),(4,0)])
