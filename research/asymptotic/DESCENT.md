# Exact excess three or excess four within one test

Unreviewed AI-assisted research draft. This strengthens
[Forcing excess three](AFFINE.md) by a descent on ordinary costs.
The asymptotic cutoff remains open.

Write F(d,g)=M(d,d+g). A disjoint list of q positive pools at
(k,G) means k+q defectives and G goods, with each pool required
to contain a defective. All listed sizes are at least three
after contracting isolated pairs. Excess is the sum of sizes
minus 2q. The height is at least F(k,G)+q by requiring a pair
positive per pool and contracting. Call equality tight. A tight
list can be shortened to any smaller nonnegative excess, by
restricting pools and contracting resulting pairs.

**Theorem.** If the fixed-ratio cutoff fails, then at arbitrarily
large instances at bounded offsets from the affine minimizers
below, either

* some list of excess three is tight, or
* some disjoint list of excess four has height F(k,G)+q+1.

In the second alternative we can also require two triples joined
by a positive pair immediately before the excess-three step of
the original affine argument. We do not show these alternatives
are impossible. The bounds concern bases in the comparison region,
which can be above the diagonal.

## 1. Five ordinary comparisons

Unless there is a tight list of excess three at one of the
resulting bases, for h=F(k,G) at least one row holds:

| i | z | c | conclusion |
|---|---|---|---|
| 0 | 3 | 1 | F(k,G-3) <= h-1 |
| 1 | 1 | 3 | F(k-1,G-1) <= h-3 |
| 2 | 0 | 5 | F(k-2,G) <= h-5 |
| 1 | 5 | 4 | F(k-1,G-5) <= h-4 |
| 2 | 2 | 6 | F(k-2,G-2) <= h-6 |

Here k,G>=8 suffice. The possible tight lists occur at (k-2,G)
or (k-2,G-2).

If the first row fails, the ordinary cost stays h after deleting
three goods. A query of size at most three could miss, so require
a four-subset of the opening positive. This leaves a four-pool
at (k-1,G) in h-1 tests. Consider its next query.

* If it touches two pool members require their pair positive.
  The hit and pair contraction give F(k-1,G)<=h-3, hence row two.
  Otherwise a singleton miss retains at least three members and
  gives row two by the pool lower bound.
* If it has size at least three with at most one contact, require
  a triple positive. This gives disjoint sizes (4,3), or a five-pool
  after [Star lift](STAR_LIFT.md) at the contact. At (k-2,G)
  the budget is h-4+q with q the resulting pool count. Unless
  tight, this gives row three.
* Otherwise a pair miss leaves at least a triple at (k-1,G-2)
  in h-2 tests. Restrict to a triple. If the next query meets it
  twice, require that pair positive. This gives F(k-1,G-2)<=h-4
  and hence row four. With at most one contact, a miss of at
  most three labels preserves a pair, again giving row four
  by monotonicity. For a larger test require a four-subset
  positive. As above this gives excess three at (k-2,G-2)
  in h-5+q tests, yielding tightness or row five.

These restrictions are feasible with the stated counts. They do
not assume the four-pool or intermediate triple is tight. We use
the [project paper](../../paper/HHW.typ) for pair contraction.

## 2. Descent and rounding

Use exactly the minimizers (d,g), cost t, A=2.4 and B=.3-e of
[Affine, section 1](AFFINE.md), where 0<e<.01 is fixed. In the
absence of an exact excess-three outcome we claim, for every
bounded x>=1 and 0<=y<=2x,

    F(d-x,g-y) >= t-3x+floor((2x-y)/3)+1.                 (1)

All indices are integers. More precisely, for any fixed bound on
x, a violation gives an exact outcome within a larger fixed bound
for all sufficiently large chosen instances.

Put r=2x-y and define

    D = F(d-x,g-y)-t+Ax+By,
    W = F(d-x,g-y)-t+3x-floor(r/3).

Affine support gives D>=0. If r<=2, then W>=2ex+Br>0.
Suppose W<=0. Thus r>=3. Apply section 1 and increase (x,y)
by the chosen (i,z), unless already finished with tightness.
Every row has 2i-z>=-3, so r stays nonnegative. The changes obey

    change in D <= Ai+Bz-c <= -1/10,
    change in W <= 3i-c-floor((2i-z)/3) <= 0.

These five arithmetic checks also work for negative floor
arguments. W cannot reach the region r<=2. Since initially
D<=floor(r/3)-Br-2ex<=2x/3, at most floor(20x/3)+1 steps
would make D negative. For starting x<=X, affine support out
to X+2(floor(20X/3)+1) suffices. This proves (1) or produces
a tight excess-three list. In particular F(d-3,g)=t-6 under
(1), using downward transfer for the upper bound.

**The five-pool issue.** In the unlinked one-test gap of
[Affine](AFFINE.md), x=T=b+3, y=2b and
F(d-x,g-y)=t-2x-b-1. This is W=0, so the descent forces
exact excess three somewhere nearby, even for the opening with
two inside labels and one outsider. This does not rule out that
opening at its original base. More directly, in its previously
unclassified case F(k,G-3)=h-1, F(k,G-2)=h, a tight triple
at (k,G-2) already follows by pair insertion and
[horizontal augmentation](LIST_TRANSFER.md).

For any terminal one-test gap using x=T+J in Affine, (1)
requires x-b>=4, since y<=2b and
floor(2u/3)+1>=u for u=1,2,3. Thus x-b=4, J=1 and y=2b
(if y<2b the floor is at least three). The link arose from
two triples. In particular no unlinked gap survives this argument.

## 3. Run the forest one step farther

Assume (1) throughout the bounded region needed below and no
tight excess-three list there. Use the forest of
[Excess induction](EXCESS_INDUCTION.md), with V disjoint cores
of sizes at least two, and J links, each a positive pair joining
two cores. Link endpoints are all distinct and the graph on
cores is a forest. Write m=V+J and E for total core excess.
Keep two-item cores of degree two. Immediately contract isolated
pairs. For a two-item core of degree one fix its link endpoint
defective, deleting the core and link. Repeat as necessary.

Start empty. Count selected triple hits by T, misses by b and
goods removed by misses by y. Maintain the following parameters
and height budget, stopping at E=4:

    i=T+J,   base (d-i,g-y),   y<=2b,   E>=T-b,
    budget t-2i-b+m.                                      (2)

The degree-one cleanup decreases i and J by one and m by two,
costing no test. Other isolated-pair cleanup decreases m by one
and spends one test. Neither changes E.

Choose one representative core per component, root there and
fix the endpoint in each child of its parent link defective.
These J labels cover the links and all nonrepresentative cores.
The remaining disjoint cores have base (d-T,g-y) and budget

    t-2T-b+(m-2J).

Thus F(d-T,g-y)<=t-2T-b. Initially the first query must
contain three labels by Affine. Subsequently b<T since the
first arrival at b=T>0 contradicts (1). Before E=4, put
u=T-b in {1,2,3}. Then (1) gives

    F(d-T,g-y) >= t-3T+floor(2u/3)+1 = t-2T-b.

Every representative restriction is therefore tight, even
when the original forest might have slack.

**Root rule.** The next query cannot use a link endpoint,
since that endpoint can be fixed in a representative restriction.
Nor can it meet one core twice, by keeping that core and
requiring the contacted pair positive. In both cases the hit
would cost a test with the whole budget still required.

If two contacts lie in different cores of one component, take
the path of l>=2 cores between them. Fix child endpoints for
links off the path, rooting branches toward the path and keeping
one representative in every other component. Require the cycle
of 2l pairs formed by the l-1 links, the queried contact pair
and a pair inside each path core joining its two path labels.
This forces a hit. There are V-J-1 other disjoint representatives.
Contract them and use the [even cycle bound](VERTICAL_FORESTS.md)
for the cycle, reserving a test and removing l defectives.
In total the index is T since the number of removed defectives
is (J-l+1)+(V-J-1)+l=V. The remaining height after the hit
is at least F(d-T,g-y)+V-J, the full budget. This contradiction
proves the rule.

**Transitions.** On a query of size at least three require
a triple positive. Merge through its p contacts using Star lift.
They are private endpoints in distinct components. The new
core has size three plus the sum of the contacted excesses,
inheriting their links. Now T and E rise by one and m increases
by 1-p. The hit and p projections spend 1+p tests as required.
For a pair joining components take its hit, increasing J and m
by one. Otherwise a singleton or pair can miss, shortening at
most one core since there are no shared contacts. No two-item
core has a private label after cleanup. Increase b and y by
one and the query size respectively, then clean up. This proves
(2) and all restrictions have ample labels for fixed offsets.

Before the stop, affine support at the representatives requires

    0 <= .4(T-b)-2eb <= 1.2-2eb.

Thus b<=.6/e, T<=b+3. Only triple hits can add components,
so the number of link additions is at most T. Every step
increases T, b or the number of additions. This proves termination
and justifies using (1) with, for example, X=2 ceil(.6/e)+12,
including the stopping step. For the first proposed violation
of the bounds the same fixed region suffices.

## 4. Limit the surviving links

At E=4 the last move was a triple hit. Just before it at most
three cores had positive excess. Each component contains such a
core, since a finite tree of two-item cores cannot have minimum
degree two. Call these cores large. The sum over components of
(number of large cores minus one) was at most two. All contacts
of the last triple were on large cores. If p components are
joined through p contacts, the number of large cores and the
number of components both change by 1-p, so the sum remains
at most two.

Root each component at a large core. For every two-item core
fix its child-side endpoint on the parent link defective.
Each deletes one link and one core as in (2), with distinct
fixed labels. Some remaining links now have a free endpoint
where a parent was deleted. Every remaining link has a large
child, and there are J'<=2 such links by the preceding sum.
Eliminate each by Star lift on its shared endpoints, once for
a dangling link, twice for a link still joining large cores.
This preserves excess and the base after the fixings. The
resulting disjoint list at x=T+J', y<=2b has q pools and
height at most t-2x-b+q.

Now 1<=u=x-b<=6. By (1) the gap above F(d-x,g-y)+q
is at most u-floor(2u/3)-1<=1. A gap of zero would give
exact excess three by shortening. This proves the theorem.

## 5. A sufficient condition for larger targets

The same forest gives a quantitative alternative for any fixed
integer N>=3. Continue to assume cutoff failure. Suppose for
some fixed real R>2 one can prove the additional lower bound

    liminf F(d,floor(Rd))/d >= 2+R/2-(R/2-1)/(N-1).        (3)

Then at arbitrarily large bases there is a disjoint list of
excess N within **one test** of its lower bound. Here R counts
goods per defective, so the population ratio is 1+R. For
example N=4, R=4 would require 11/3 per defective. The counting
bound log2(3125/256) at that ratio is smaller. This section
does not assume (3) for the theorem above.

Choose e as in Affine and 0<eta<1/(N-1) so small that
eta(R/2-1)<eR. Set

    a=1/(N-1)-eta,   A=2+a,   B=(1-a)/2-e.

Minimize the same affine difference on 2d<=g<=floor(Rd),
1<=d<=D. The diagonal still gives unbounded negative minima.
By (3), the difference at the upper boundary is eventually
positive by a linear margin since A+BR is strictly below the
right hand side. Restoration gives linear distance to that
boundary, so bounded comparison offsets with 0<=y<=2x retain
affine support. The first query has size at least three as in
Affine, since A+2B<3 and the ordinary saving is linear.

Run section 3 to E=N instead of four. No descent or (1) is
needed. At the representatives, when b<=T the slack is at most

    a(T-b)-2eb <= aE-2eb.

This rules out b=T>0, and is below one before the stop. Thus
the root rule and all transitions hold with b<=a(N-1)/(2e)
before stopping. Prune as in section 4. Just before the final
hit there are at most N-1 large cores, so J'<=N-2 after pruning.
The final slack is at most a(N+J')<=a(2N-2)<2 as claimed.

Equivalently, if cutoff failure occurs and such lists of excess
N are absent beyond some base weight, the liminf in (3) must be
strictly below its right hand side at **every** fixed R>2.
This is a conditional constraint, not an algorithm attaining
those rates.

## 6. Related approaches and checks

[Allemann, section 3.3](https://publications.rwth-aachen.de/record/59084/files/59084.pdf?version=1#page=30)
studies simultaneous positive triples. His five-test subalgorithm
has an exceptional all-positive outcome that leaves two triples
unchanged. His first-split obstruction for five triples is an
earlier instance of the counting test in [Ternary runs](TERNARY_RUNS.md).
Indeed among the 243 exactly-one assignments a first miss counts
a product of five integers between zero and three. None is in
[115,128], the interval required for depth eight. An independent
exterior changes this calculation.

[Scheidweiler and Triesch, Theorem 3.1](https://arxiv.org/pdf/2012.02630#page=11)
charge tests to later defectives in a competitive setting. Their
adversary can determine the final defective count as play unfolds.
We cannot import that lower bound for a prescribed count. Neither
source is a premise of the descent.

Run python -B -m unittest test_descent test_affine. The finite
checks cover arithmetic, forest operations and small ordinary
costs and the five-triple count. The forest checks allow up to
three misses at targets four through six. They do not certify the unbounded argument.
