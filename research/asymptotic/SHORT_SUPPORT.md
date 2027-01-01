# Distinct labels in small probes of an arbitrary tree

Unreviewed AI-assisted research draft. The asymptotic HHW question
remains open. This is an unconditional path property. We do not
require [grouped hits](OVERLAP_BUDGET.md), a prescribed prefix or
any bound on the widths of other queries.

## Result

Take any correct deterministic adaptive OR tree for exactly d
defectives among n items with worst depth H=n-S, S>=0. At each
query delete the union of earlier negative pools on its path.
Let U_j be the number of distinct physical labels in queries of
remaining width at most j, counted over a single input path.
For all sufficiently large n we obtain the following.

* If 1/3 <= d/n <= 1/2, some path has
  U_3 >= .4757 n + 4S.
* In that same density range, on a possibly different path,
  U_3 + 5.64 U_2 >= .519 n + 9.63 S.
* For .343 <= d/n <= 1/2, some path has
  U_2 >= .340 n + 3S. If d/n >= .35 in this range,
  replace .340 by .544.

In each assertion the counts already hold on a prefix with no
miss wider than the indicated maximum width (three for the first
two assertions, two for the third). Thus on the first prefix,
either misses expose at least .23785 n + 2S goods, or there
are at least (.23785 n + 2S)/3 hits of width at most three.
Indeed the union counted by U_3 is covered by those two types
of probes.

In particular the first bound at n=3d requires at least
(.4757 n + 4S)/3 actual small queries. The last result includes
singletons. If only s labels occur in reduced singletons, at
least U_2-s labels must occur in reduced pairs. The first bound
concerns distinct labels, including those that occurred before
in large probes. It is different from counting first contacts
in queries of unrestricted width.

The approach combines virtual constraints from
[Virtual rows](VIRTUAL_ROWS.md), the release idea in
[Pending openings](PENDING_OPENINGS.md) and fixed-weight splitting
from [Linear triples](LINEAR_TRIPLES.md).

## Reserving future positive pools

Fix b=3 or 4, k initially disjoint virtual positive b-sets,
and one additional virtual good. Count all weight-d words satisfying
these conditions. Initially the count is

    C0 = [x^d] ((1+x)^b-1)^k (1+x)^(n-bk-1).

Require bk+1<=n and put G=k+log2 C0-n. We will have G>0.
At subsequent steps maintain actual restrictions consisting of
positive clauses and goods fixed by negative tests. Mark each
physical label used in an actual restriction and keep all marks,
even after a constraint becomes redundant. All unmarked labels
are interchangeable for these restrictions, even if they appeared
in padding on earlier hits. Keep r virtual positive b-sets and
the virtual good on distinct unmarked labels. Their locations
can be changed by permutation. Let C denote the count with both
kinds of restrictions. With t tests used, track

    V = t + r + log2 C.

Every counted word realizes the actual prefix. Only the actual
restrictions need persist. While r>0, a defective in a virtual
positive set can be swapped with the virtual good, so at least
two words realize the prefix even when C=1. Thus we cannot
hit an identification leaf prematurely. Stop when r=0.
Counting then gives H>=V, even with the virtual good retained.
Finiteness of the tree forces this stop.

The number of spare slots is the number of unmarked labels
minus br+1 (that is, subtract both br and one). Initially

    L=n-bk-1.

Use reduced queries as in the statement, so no queried item
is fixed good. In any wide query (width at least b) select
exactly b items, preferring marked ones. Discharge a virtual set,
report a hit and impose positivity of this selection. Mark the
selection. If j selected items were already marked, this adds
j spare slots. The count C cannot fall. Before discharge place
the unmarked selected items in the discharged set, using further
unmarked labels to fill it. To compare after discharge, split
the selected occurrences of the j marked items onto these
j vacated filler labels. This gives exactly the old count.

For clarity, at each split the old actual clauses continue to
use the marked label and the new clause alone uses the copy.
With all other bits fixed, the only change is at weight one
on the two labels. If both families need that bit, splitting
reduces the count by one, otherwise the count is unchanged.
No fixed-good condition is split. This proves the comparison
even with arbitrary overlaps. V does not decrease.

## Small queries

For width less than b let f be the number of unmarked query
items. When there are at least f spares, put all virtual
conditions outside the query. Take the more numerous answer
in the virtual count, impose its actual restriction and mark all
queried labels. This includes empty probes. V cannot decrease.

If there are fewer than f spares, release one virtual b-set,
decreasing r by one. This always provides enough room.
Remove its condition, place the remaining virtual conditions
outside the query, and take a more numerous branch. The count
before choosing the branch has not decreased, so V loses at
most one bit. Mark all queried labels.

For b=4 and a release at width three, use a sharper rule.
Impose the hit on those three labels. By the same splitting
argument the new count is at least the count obtained by
requiring a designated triple inside the released four-set to
hit, dropping its old condition. With i>=1 defective positions
in that four-set, a uniform i-subset meets that triple with
probability at least 3/4. The four positions before release
were unmarked, so this comparison holds at each exterior word.
Thus V loses at most c=log2(4/3). The argument permits fewer
than three unmarked queried items.

Let D count releases at small probes. We have D>=G+S>0.
For b=4, if P of them occur at width one or two, then

    c D + (1-c)P >= G+S,      P <= U_2.

Indeed every such release marks at least one previously
unmarked label. Consider the prefix ending at the last small
release. The spare count immediately afterwards is at most
b-1. If B labels were newly marked by small queries and J
counts previously marked selections in wide probes through
that point, with multiplicity, this count is exactly

    L + b D + J - B.

Consequently U_(b-1) >= B >= n-bk+bD+J-b. The endpoint is
important since later wide probes may add spare slots. One
may add to B the number of labels first marked by wide probes
and subsequently appearing in any small query on this path.
The bounds using B and P already hold through the last small
release. Every wide probe through that point hits. All lower
bounds persist on extending the actual prefix to a leaf.

## Initial count and constants

Set k=floor(alpha n). Here are lower bounds G>=margin times n
for all sufficiently large n and all p=d/n in [p0,1/2].

| b | p0 | alpha | margin |
|---|---|---|---|
| 4 | 1/3 | .131075 | .000008 |
| 4 | 1/3 | .19 | .02896 |
| 3 | .343 | .22 | .00007 |
| 3 | .35 | .152 | .00001 |

For the second result use c<.41504 and D>=P to replace c by
.41504 in the release inequality. Substitution in the bound
for B gives the stated coefficients after rounding outwards.
In all four rows a strictly positive linear remainder absorbs
the constant b.

The asymptotic rate G/n up to o(1) is the minimum over x>0 of

    log2(1+x) - p log2 x + alpha log2(2-2/(1+x)^b) - 1.

To justify this, the two polynomial factors in C0 have
log-concave coefficients with no internal zeros. Convolution
preserves this property by the Toeplitz minor argument in
[Overlap budget](OVERLAP_BUDGET.md). Tilt by x so that the
term at d is largest, using the ratios to its two neighbors.
Thus the coefficient differs by at most a factor n+1 from
the minimum of the polynomial divided by x^d. The floor
and reserved good change log values by O(1) on compact
positive x intervals. The minimizing x for the exact and
limiting polynomials stay in such an interval uniformly,
since alpha<p0, p<=1/2, and the logarithmic derivative
before subtracting p increases from alpha to 1 in the limit,
with convergence at every fixed x. This increase also follows
from the positive variance under the tilt.

At x=1 the limiting derivative before subtracting p is
strictly above 1/2. Hence the minimum is attained below
one and the rate is nondecreasing in p on this range.
The accompanying test brackets each minimizer at p0 by
rational bisection and uses the series for twice atanh
of (x-1)/(x+1) to bound natural logs with geometric tails.
Each certified rate strictly exceeds the listed margin.

## A limit at the conjectured boundary

For b=3 evaluate the rate at x=2^(1/3)-1. The multiplier of
alpha vanishes. At p=1/3 the resulting upper bound is negative
since x>1/4. Thus a positive margin by simply reserving
triples is impossible at one third. This is a limitation of
the initial count, not evidence for an improved testing strategy.
The theorem does not yet control how the items seen in small
tests are used later.

Run python -B -m unittest test_short_support. The tests check
numerical inequalities, local ratios and small splitting examples.
They do not verify the general adversary proof.
