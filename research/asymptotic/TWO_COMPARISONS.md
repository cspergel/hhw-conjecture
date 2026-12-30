# Two cost comparisons force arbitrary excess

Unreviewed AI-assisted research draft. This gives an alternative
to the growing array in [Excess induction](EXCESS_INDUCTION.md).
It requires a sufficiently large initial saving and only two
comparisons to the starting cost. Section 5 gives a limitation
on converting the conclusion to a contradiction. The asymptotic
question remains open.

## 1. Statement

Write F(d,g)=M(d,d+g) with g good items. Choose N>=2, d>4N,
g>=2N+2. Put t=F(d,g) and s=d+g-1-t. Assume s>=N+1 and

    F(d-4N,g)                >= t-8N,                       (A)
    F(d-(2N-1),g-2N)         >  t-2(2N-1)-N.                (B)

**Theorem.** For some integers 0<=b<N, 0<=a<=min(1,b),
N<=i<=4N, at the base

    k=d-i,    G=g-2b+a,    F(k,G)=t-2i-b,

there is a tight list of q disjoint positive pools, all sizes
at least three, of excess exactly N. Here 1<=q<=N. This
means that on k+q defectives and G goods, with the given
pools each required to hit, the optimal height is F(k,G)+q.
The sum of the pool sizes is N+2q.

By downward transfer (A) must be equality. In words the cost
drops by exactly two for each defective removed along a run.
Comparison (B) asks for at least one unit more than the cost
obtained by deducting a further test for each two goods removed
at the indicated intermediate point. Neither condition has
been deduced from a failure of the cutoff.

## 2. Lower bounds away from the starting point

For 0<=i<=4N and 0<=z<=2N,

    F(d-i,g-z) >= t-2i-ceil(z/2).                            (2)

First F(d-i,g)=t-2i by (A) and downward transfer. If (2)
fails, the smaller problem has a saving since s>=N+1.
Add goods two at a time at cost at most one per pair, restoring
a last single good at cost at most one. The saving persists
through the pair steps. This contradicts the equality at g.
These are the restoration and two-more-items rules of the
[project paper](../../paper/HHW.typ).

Also for 0<=i<=2N-1,

    F(d-i,g-2N) > t-2i-N.                                    (3)

Otherwise the saving there is at least s+i-N>=1, so downward
transfer contradicts (B). This is the reason for the initial
saving hypothesis. All instances used are nontrivial.

## 3. Follow the forest, allowing a singleton

Use the core and link forest of [Excess induction, sections
2-3](EXCESS_INDUCTION.md). We recall the details relevant to
the changed hypotheses. There are V disjoint positive cores
of size at least two and J positive links joining pairs of
cores. Each link uses one private endpoint from each, never
reused. The graph on cores is a forest. An isolated pair is
contracted immediately. Put m=V+J. At base (d-i,g-z) the
full family has d-i+m defectives and g-z goods. By Star lift
and isolated-pair contraction it needs at least

    F(d-i,g-z)+m

tests. The excess E is the sum over cores of size minus two.

Start with the empty forest. Count selected triple hits by T,
new link hits by P, misses by b, and singleton misses by a.
We maintain the following upper budget and identities.

    t-2i-b+m,     i=T+J,     z=2b-a.

By (2) the lower bound is at least this budget, since
ceil(z/2)=b-floor(a/2). Thus reachable states are tight,
and a second singleton miss is impossible.

For clarity, the root rule still applies. Any matching in
the pool adjacency graph has size at most J<=i. In the
[forest proof](FOUR_EXCESS.md), fixing a shared endpoint
or contracting a cycle uses a lower bound at (d-i+l,g-z)
for 0<=l<=J. By (2) this is at least t-2i-b+2l.
That is exactly the direction of comparison needed in
both contradictions. The root therefore avoids all link
endpoints and meets each component at most once. We do
not use the old width hypotheses to exclude singleton tests.

Choose an optimal tree on the current family. Use these
transitions, starting a fresh optimal tree after a projection
if necessary.

* On a query of size at least three require any three of its
  labels positive as a pool. Merge through p private contacts
  by Star lift. This costs one hit and p projected tests.
  The new m is m+1-p, i and T increase by one, and E rises
  by one. Different contacted cores lie in distinct components.
* On a pair joining two components take its hit. Add a link,
  increasing J, P, i and m by one, leaving E unchanged.
* On any other pair **or singleton**, take a miss. At most
  one core is contacted. Increase b by one and z by the
  query size. A contact on a core of size at least three
  shortens it by one. A private contact on a two-item core
  forces its other label defective. Remove that core and
  its one link and fix the forced label, decreasing i and J
  by one and m by two. With no contact the pools are unchanged.

These changes give precisely the stated upper budget before
isolated-pair cleanup. Each cleanup spends one test, removes
one defective and one pool, leaving i unchanged. The misses
are feasible since the surviving positive pools fit on the
remaining labels and we can fill to the prescribed weight.
In the forced case the neighboring core retains its member
of the removed link. The hit projections likewise have
positive goods and enough defectives. The bounds on the
indices used here are checked next.

## 4. Why the misses must stop

Before or on the first arrival at E=N or b=N we have

    E >= T-b,     J<=P<=max(0,T-1).

A miss costs at most one excess unit. Only triple hits
can add components, at most one per hit, and each new link
joins two. Thus T<=2N, i<=4N and z<=2N even at the proposed
stopping step. The lower bounds used above are available.

If b reaches N first, E<=N-1 and hence T<=2N-1.
Root each component arbitrarily. Fix the child-side endpoint
of each link defective. These J labels cover J links and
J nonroot cores. The remaining disjoint cores give the lower
bound

    F(d-i+J,g-z)+m-2J = F(d-T,g-z)+m-2J
                      > t-2T-N+m-2J = t-2i-b+m

by monotonicity in goods and (3). This is impossible. It
is important that the index for (3) is T, not T+J.

Every nonterminal state has a next query. The bounded
counters T,P,b increase in sum at every step. Thus E must
reach N. Project and contract to disjoint pools as in Excess
induction. The identities yield the claimed coordinates
since i>=T>=E and the budget is tight. This proves the theorem.

## 5. What a leaf count can and cannot do

For fixed k,G,N and q, the fewest possible inputs among
all listed pool sizes occur for

    (N-q+3, 3, ..., 3).

Indeed at weight D=k+q on n=D+G labels the input count
is the coefficient of x^D in

    (1+x)^(n-N-2q) product over sizes r of ((1+x)^r-1).

With A=1+x and 4<=u<=v, replacing u,v by u-1,v+1
decreases the polynomial coefficientwise. Old minus new
on those two factors is (A-1)(A^v-A^(u-1)). Iterate.
This reduces a necessary counting test to at most N lists
per base. It says nothing about ordering their actual heights.

**Barrier.** If g<=2d, t>=2.9d and N<=d/100, every possible
terminal list passes the leaf count, even if all its pool
constraints are ignored. Indeed n<=3d+N, D<=d+N, and

    binom(n,D) <= (3/2)^n 2^D < 2^(2.8d)
                 < 2^(t-9N) <= 2^(t-2i-b+q).

For the strict numerical bound use log2(3/2)<.59
(equivalently 3^100<2^159) and .59 times 3.01 plus
1.01 is less than 2.8. This rules out an argument solely
by counting the remaining inputs in this range. It leaves
open bounds based on which splits OR tests actually realize.

## 6. Numerical examples and tests

Let Q=4N+2, d=(N+2)Q, g=2d. On the compared entries consider
the synthetic saving at base (k,G) given by

    floor((Q/2+1)G/Q)-k-1.

At the start this gives s=2N+3. At i removed defectives
it increases by i, giving (A). Removing 2N goods from
there decreases it by N+1, giving (B). Already removing
two defectives and two goods from the start leaves the
saving unchanged, so the cost drops by four rather than
the five required in the previous array. These local
numbers illustrate the difference in the assumptions.
No actual strategy or globally correct cost table is claimed.

Run python -B -m unittest test_two_comparisons test_excess_induction
on one line. Tests explore abstract transitions through
target four including the new singleton cases, check (2)
and (3) on numerical examples and compare the extremal
count with all partitions through ten. These are not a
formal verification of the proof. The open implications
are from a cutoff failure to suitable cost comparisons,
and from tightness to a stronger obstruction than counting.
