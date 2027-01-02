# A uniform comparison for chains of positive pairs

Unreviewed AI-assisted research draft. See [exact checks](test_path_chains.py).
The asymptotic cutoff remains open.

## Statement

Extend [Packet cuts](PACKET_CUTS.md) with one optional representation.
Keep L=2.091, R=1.0224, x=y³, u=1+x and w=Ly. A chain consists of n
ordinary vertices with consecutive pairs known positive and no other
incident constraints. It is isolated in the clause system, not necessarily
independent after imposing the global defective count. Allow n=1.

Pay at most **1.017 once per chain** to enter. Thereafter, whenever
the query consists of either endpoint and one free slot, the sum of
comparison coefficients is at most one. The chain can grow and shrink
without a length cap. It may be left alone through unrelated tests.
Dropping the representation is free, including before any other type
of contact. Entry is free at lengths 1 through 4 and 6. In particular
a raw isolated pair can start this process with no premium.

This replaces a possible factor 1.058 per ordinary mixed pair query.
It does not cover a branching positive graph or pay for arbitrarily
many new entries at other lengths. The factors are in the recursion
of [Recursive cost](RECURSIVE_COST.md), not real test counts.

## Prices and short lengths

Write P_n for the sum of x^(number defective) over chain words. Then

    P_0=1, P_1=u, P_n=x(P_{n-1}+P_{n-2}) for n>=2.

Condition on the endpoint. If good, its neighbor is defective.
Use price P_n/(R^n D_n), with 1 <= D_n <= 1.017. Relative to ordinary
pricing this gives the entry and exit costs above. Keep the extra
scalar on the actual words in the finite weight. No change to the lift,
support or terminal bound is needed. Entry and exit are bookkeeping
at query boundaries, with no recursion through cost-free cycles.

Set D_0=D_1=D_3=1. For n=1 book the pair on hit and remove it on
miss, using half on each. With B=Lxw check R(1+B) >= 2yu.

For n=3 denote the chain by abc and the query by ae. Use

* .514 on miss, fixing b defective and returning c as a free slot,
* .088 on hit, extending to the four-vertex chain,
* .346 on hit, fixing b defective, booking ae and freeing c.

The last exit restricts the hit family. These are alternative
comparisons even when the underlying answers agree. Since D_4=1,
the check is

    R³ xw (.514+.346 B) + .088 P_4/R >= y P_3.

For 2 and 4 through 15 use the table in test_path_chains.py.
Its rows give n, 100000 b, 100000 c, 1000000 D_n. They certify

    b R² x P_{n-2} + c P_{n+1}/R >= y P_n,
    b D_{n-2} + c D_{n+1} <= D_n.

Use miss and hit coefficients b D_{n-2}/D_n and c D_{n+1}/D_n.
A miss removes two goods (the endpoint and the fresh label) and
fixes the neighbor defective. A hit appends the fresh label.
All checks are rational, using D_16 <= 1.016.

## Tail normalization

Let λ>0 solve λ(1+λ)=R³, put ρ=1/(1+λ), a=λ²/(1+λ),
y0=a^(1/3). Thus λ=Ry0. For n>=16 use

    D_n = 1.016 (1-(-ρ)^(n+2)).

Indeed P_n(a)/λ^n=(1-(-ρ)^(n+2))/(1-ρ²) by the initial values and
recurrence. Hence up to a common constant the price is
y0^n P_n(x)/P_n(a). The table uses smaller D at 14,15 than this
tail formula, which only improves the miss exit. The bounds on D
follow from ρ<.61 and the table.

Fix n>=16. Set f(x)=xP_{n-2}(x)/P_n(x), the fraction with endpoint
good, F=f(a), p=-a f'(a). Write z=y/y0 and s=z³=x/a. Define

    d=(1-2a)/(3(aF+(1+a)p)),    C=(1+dF)/(1+a).

Use miss coefficient (C-d)F and hit coefficient C(1+a-F).
They sum to one and are nonnegative by the bounds below.
The normalized child to parent ratios after canceling y0 are
f(x)/F and (1+x-f(x))/(1+a-F), respectively. Thus we need

    C(1+x)-d f(x) >= z.

Value and slope in s match at 1. We need more than tangency, and
a separate multiplier for each n would not give the required uniformity.

## Two fixed comparisons suffice

The good positions form an independent set on the chain, equivalently
a matching on a path of n+1 vertices. For background see
[Leake and Ryder](https://www.numdam.org/article/ALCO_2019__2_5_781_0.pdf).
Here is the needed spectral calculation. Let A be the adjacency matrix
of that longer path. Expanding the tridiagonal determinant, or summing
over matching transpositions, gives

    det(I+iA/sqrt(x))=P_n(x)/x^n.

The first diagonal entry of the inverse is xP_{n-1}/P_n=1-f(x)
by the endpoint minor. Take real parts in an orthonormal eigenbasis.
For squared eigenvalues θ and weights μ given by squared first
coordinates this gives

    f(x)=sum_{θ>0} μ θ/(θ+x).

The nonzero eigenvalues come in opposite pairs by changing signs on
alternate vertices. Consequently P=P_n(x) is a monomial times a
product of factors x+θ, one per pair. For t=a/(a+θ), define

    H=P sum_{θ>0} μ (1-t)t²/(1-t+ts).

This is a polynomial with nonnegative coefficients since each
denominator divides P up to a constant. Exact division gives

    P f(x)=P(F-p(s-1))+(s-1)² H.

Coefficientwise (1+s)H <= (f(0)-F)P, using
(1+s)(1-t)t² <= t(1-t+ts) coefficientwise before multiplying by
the remaining factors. Here f(0) is the right limit.

We have 3d(f(0)-F) <= .62. For details, start at n=1 with
F=1/(1+a), p=a/(1+a)² and iterate, writing h=1-F,

    F_next=h/(a+h),   p_next=a(h-p)/(a+h)².

These follow by differentiating the chain recurrence. At n=12 the
pair belongs to [.605,.608] times [.14,.157]. The rectangle is
invariant. Both expressions increase in h there (a-h+2p>0), and
the second decreases in p. Substituting the endpoints with
.2550196938 < a < .2550196940 proves the bound using f(0)<=1,
and gives C>d>0. The test uses rational interval arithmetic.
For its optional checks at smaller lengths, f(0)=1 for odd n and
n/(n+2) for even n by the lowest terms in the recurrence.

Now put V=3dH/.62, U=P-(1+s)V, both coefficientwise nonnegative.
Exactly

    3P[C(1+x)-d f(x)-z]
      = U (s+2-3z)
        + V ((1+s)(s+2)-.62(s-1)²-3z(1+s)).

The first gap is (z-1)²(z+2). The second is (z-1)² times
(z+2)(1+z³)-.62(1+z+z²)², strictly positive after removing
the square as checked by rational subdivision. The left side of
the second comparison before subtracting 3z(1+s) is
.38s²+4.24s+1.38, with nonnegative coefficients.

Apply the [common multiplier](FINITE_KERNEL.md) to the two fixed
comparisons in y, together with the short table and the preexisting
menus. Multiply coefficientwise inequalities by convolution with
U and V and add. The right sides sum to 3Pz, and the left sides
sum to exactly the scaled child expression. Thus the relative loss
is still 1+O(m^(-2)), uniformly in n. Other words can be frozen
before this calculation. This is why unbounded chains do not require
a longer kernel.

## Remaining issue

A positive pair touching a constrained interior vertex can create a
branch. The determinant argument used the matching interpretation of
a path. The good positions of an arbitrary positive graph need not
have this interpretation. Also, repeated entries after such contacts
can still have exponential total cost. Neither issue is resolved here.
