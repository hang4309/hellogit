# Named R56 simultaneous three-channel pool column

Status: independently reconstructed exact symbolic witness. This is a
single physical pool column, not a generic capacity illustration.

## Actual target

For every even e>=28, use the fixed R50+x graph and ordinary vertices
O={o0,...,o_(e+6)}. The selected induced core odd support is

    U=(0,1,2,3,4,5,6), with edges 01,12,23,34,45,56,60.

Its deletion matching at root 1 is D={06,23,45}. Retain the four
single-bridge C5 satellites. The four actual even circles in the target
column are

    R1=(o0,o1,o2,o3),
    R2=(o4,o5,o6,o7),
    R3=(o8,o9,o10,o11),
    L_e=(7,o12,8,o13,9,o14,10,o15,x,o16,...,o_(e+6)).

The singleton is root 1 and the target matching is exactly D. The
ordinary clique is joined to all core vertices in F, so every displayed
ordinary/core incidence used above is an F-edge. The ordinary vertices
also supply the consecutive edges in the three C4s. L_e has five core
vertices and e-5 ordinary vertices, hence length e. The ordinary count
is (12)+(e-5)=e+7, exactly O. This is a full actual target cover of
the fixed graph, of order n=e+39.

The R25 zero-domino source has the same U, four satellites, and the
three C4s plus L_e. The original R50 allocation at root 1 has aggregate
demand h=2/3 at this physical target. The original selector chooses U.

## All 24 actual qualified old inverse directions

For each physical circle Ri, choose one of its four adjacent two-vertex
blocks p. Delete p from Ri; the two remaining adjacent ordinary vertices
together with root 1 form an actual directed triangle Q. Restore p as
the fourth matching pair:

    M = {06,23,45} union {p}.

The two other C4s and L_e are retained as E, together with all four
satellite C5s. Thus each such old R21 source has residual even profile
{4,4,e}, the already-covered R55 old-source domain. It is NOT a second
new R56 source row.

There are four actual adjacent blocks p on each Ri and two orientations
of Q, hence exactly eight distinct old inverse directions per physical
circle and 24 total. For each:
- m=4;
- root 1 sees exactly 0 and 2 among D, and both endpoints of p, so d_M(1)=4;
- r=2m-d=4 and J=0;
- L=3, so D_I=4Lm-4r+2J=32;
- the complete source normalization is
  A3=Phi(two retained C4s + L_e)+ (L+1)/(2L)
     =2*(2/3)+e/[2(e-1)]+2/3
     =3*(2/3)+e/[2(e-1)];
- original K=W=(m+d)/(3A3)=8/(3A3)>1;
- every actual inverse edge has normalized weight 1/32.

The inverse identities are distinct by (actual circle, adjacent block,
Q orientation). Each is a genuine old source-to-this-target edge. All
24 are admitted by the ORIGINAL K gate and use COMPLETE W. There is no
pool-only exclusion applied to any of these receiving inverses.

## Three simultaneous positive-loss channels

The complete old column H includes all 24 short directions and all
2e long directions. In particular

    H >= 24/32 = 3/4.

The R25 demand at this one physical target is h=2/3. Its common
withdrawal fraction is

    rho=(H+h-1)/H = 1-1/(3H) >= 5/9.

For each physical C4 separately, its eight old inverse directions
contribute baseline 8/32=1/4 and lose

    8*(1/32)*rho = rho/4 >= 5/36 > 0.

Thus R1, R2 and R3 are THREE distinct actual short channels, all with
strictly positive old traffic withdrawn at the SAME physical target.
Their combined short withdrawal at this column is at least 5/12.
Long inverse traffic remains in H and can only increase H; it is not
discarded. This is an actual three-channel witness, not merely three
short baselines or one positive row plus two passive circles.

The 24 old source rows belong to the prior {4,4,e} old-I domain and
are retained in the original R55 table. The new source row is the
single {4,4,4,e} zero-domino R25 source. The source/target distinction
prevents double-counting or falsely calling the 24 ancestors newly
admitted R56 sources.

## Scope

This verifies one named full physical column and its three simultaneous
positive-loss channels for every even e>=28. It does not claim that every
R56 column has this exact incidence pattern, nor does it formalize the
global graph selector or all graph isomorphism/source reconstruction.
