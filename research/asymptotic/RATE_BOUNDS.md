# Rate bounds from missing pool configurations

Unreviewed AI-assisted research draft. We give a quantitative
alternative to the additional assumption for larger targets in
[Descent, section 5](DESCENT.md). The result does not guarantee
all targets unconditionally.

Write F(d,g)=M(d,d+g), s_d=3d-1-F(d,2d) and
lambda=limsup s_d/d. Failure of the fixed-ratio cutoff is equivalent
to lambda>0 by [Records](RECORDS.md). In this note R denotes goods
per defective, so the population ratio is R+1. All logs use base two.

## 1. Upper bounds across ratios

Fix N>=3, a=1/(N-1), A=2+a, B=(1-a)/2. Assume lambda>0.
Suppose for some K no disjoint positive list of excess N at any
base (k,G), k>=K, has height at most F(k,G)+q+1, where q is
its number of pools. Then for every fixed R>2,

    liminf F(k,floor(Rk))/k <= A + (B-lambda/2) R.           (1)

In fact for any fixed upper ratio a single descending sequence
of instances from each large diagonal record supplies the bounds
at all intermediate ratios up to a vanishing error. This is an
existence statement about ordinary costs, not a construction of
the strategies. The improvement over the earlier threshold is
lambda R/2.

### Local step

Let L be a large integer and X=2L+2N+6. Start at (d,g) with
g>=2d, d>K+10X and saving at least three. There exist integers
1<=i<=X, 0<=z<=2i with

    F(d-i,g-z) <= F(d,g)-Ai-Bz+z/L.                        (2)

Otherwise all these comparisons are strict in the other
direction. At i=1,z=2 this forces cost at least F(d,g)-2.
Transfer at (d,g-2), still saving, forces F(d,g-2)=F(d,g).
The initial test therefore contains at least three labels.

Use [Descent, sections 3-4](DESCENT.md) up to E=N. At a
representative check after T>=1 triple hits and b misses,
the gap below the representative budget is strictly less than

    a(T-b)-2b/L,

since z<=2b and B-1/L>0. Thus b=T is impossible and for E<N
the gap is below one, even at E=N-1. The same root restrictions
and transitions apply. Before the stop b<L/2 and T<=b+N-1,
and link additions are at most T. Thus X covers all comparisons
including the first proposed exit. At the stop the number of
effective links is at most N-2 after pruning. The projected
gap is strictly less than a(2N-2)=2, contradicting the assumed
absence. The strict inequalities here permit the endpoint
a=1/(N-1).

### Iterate the step

Take d0 tending to infinity with s_d0/d0 tending to lambda.
Set L=ceil(sqrt(d0)). Begin at (d0,2d0) and apply (2) until
the ratio g/d reaches or exceeds a fixed R>2. The ratios are
nondecreasing since z<=2i. At each visited (k,G), telescoping
gives

    F(k,G) <= Ak+BG-1-s_d0+(2d0-G)/L,

since A+2B=3. The saving is at least s_d0-2d0/L because
G>=2k. Before crossing, k+G<=(1+R)k, so the saving bound
forces k to remain at least a positive multiple of d0. Thus
the local step remains available, and k strictly decreases,
ensuring a crossing.

At first crossing, k is still linear in d0, G-Rk<=RX and
k<=2d0/R. By monotonicity in goods,

    F(k,floor(Rk)) <= (A+BR)k - s_d0 + O_{R,N}(sqrt(d0)).

This proves (1). The estimates are uniform for intermediate
ratios up to a fixed upper ratio by stopping at each first
crossing along the same path.

Counting and Stirling give the opposite bound
(1+R)log(1+R)-R log R on the limiting cost per defective.
At R=2^A-1 we obtain the necessary condition

    lambda <= 1-a + 2 log(1-2^(-A)).

This follows by substitution since log(1+R)=A. In particular
a larger lambda forces lists within one test of excess N.
At N=5 the threshold is about .0690. No such diagonal saving
rate is assumed or established here.

## 2. A lower bound in the absence of tight excess three

For a separate finite implication, suppose no tight excess-three
list occurs at base weights >=K. Put S_d=max_{1<=j<=d} s_j,
R0=2^(5/2)-1 and b=-log(1-2^(-5/2)). For 2d<=g<=R0 d,

    F(d,g) >= min(7d/3+g/3-S_d, 5d/2+b g) - O_K(log(d+1)).

Indeed follow the five ordinary rows in Descent while the weight
k is at least K+10 and the goods G satisfy 2k+3<=G<R0 k.
Every step reduces k+G and neither of the two differences

    F(k,G)-7k/3-G/3,       F(k,G)-5k/2-b G

increases. This is checked on the five rows using b<.3.
At exit through the lower boundary G>=2k by the step sizes,
so the first difference is at least -S_d-O(1) by monotonicity.
At the upper exit the overshoot G-R0 k is at most 2R0.
Counting gives the second difference at least -O(log(d+1)),
since the binomial entropy rate at R0 equals 5/2+b R0.
At bounded k the remaining G is also bounded. This proves
the estimate by comparing with the initial differences.

By [Removing the extra test](LINK_SPLICE.md), absence at
all large weights already implies lambda=0, hence S_d=o(d).
The finite comparison also works locally if absence is known
only in the region visited by the descent.

Run python -B -m unittest test_restart test_descent. These
checks cover the local comparisons and constants, not the
asymptotic limits.
