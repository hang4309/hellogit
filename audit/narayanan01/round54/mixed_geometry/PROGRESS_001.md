# R54 mixed-core progress 001: exact short-row formulas

Drafter derivation only; independent review outstanding. Fixed input HEAD
0431d35c9c40e7db2587a9b116de8cc653c66a8b. Exact R50+x graph, original R21 K,
complete W, original R25 pool tests and allocation, R36 one-row loss.

Let Q=(x,y,z), with x,y adjacent core and z ordinary; M has m pairs.
Let a=d_M(x), b=d_M(y), T=sum_{pq in M}(xp*yq+xq*yp), where adjacency
indicators refer to actual F edges. Then the root counts are 2b at x,
2a at y and 2T at z, including both output directions. Hence

    r=4m-a-b, J=2m-a-b+T,
    original K=max(0,a+b-m)/(3A), complete W=(a+b+T)/(6A),
    c=beta4/W=1/[2(a+b+T)], A=(7e-4)/[6(e-1)].

The four satellite channels have zero actual degree and zero positive K
term. These values are complete. For even e>=28 the original gate is
exactly a+b>=m+4, since 7/2<3A<4 and a+b-m is integral.

Mixed borrowed pair: M=D union {co}, o ordinary, D an induced deletion
path matching at x. Write d=d_D(y), t=T_D(x,y), u=xc, v=yc. Since
x sees exactly the two endpoints of D,

    a=3+u, b=d+1+v, T=t+u+v,
    J=2m-d-4+t,
    K=max(0,d+4+u+v-m)/(3A),
    W=(d+4+t+2u+2v)/(6A),
    original gate: d+u+v>=m.

Only roots x,y borrowing the unique mixed pair can reach core R25 pools.
Root x supplies 2(1+v) such outputs when D+x passes all support tests.
Root y supplies 2(1+u) when D+y passes all tests. The latter closure forces
d=2 and t=0. Both possibilities belong to the SAME original directed row;
its one loss is the sum of every physical pool edge with its actual rho.
No one-core type-B receiving-column constants have been imported.

All-core M: degree bounds in the exact twelve-core show a+b<=7 for
adjacent x,y (only 0 and 5 have degree five and they are nonadjacent).
The gate therefore forces m=3 and a+b=7. This is a necessary reduction,
not yet a proof that all such rows can or cannot reach an actual pool.
A fixed-core incidence control will classify those remaining possibilities.
