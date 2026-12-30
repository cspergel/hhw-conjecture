# Mixed queries with the full exterior minimax height

Unreviewed AI-assisted research draft. This develops a
single-path alternative to [Swap margin](SWAP_MARGIN.md).
It requires a product restriction at entry. It gives a
specific way a strategy can defeat a mixing premium, with
a sharp small example. The asymptotic conjecture remains open.

## 1. Statement

At a feasible history suppose the candidates include a
product of m disjoint freely oriented pairs and an arbitrary
nonempty family S on disjoint exterior items. Each pair has
exactly one defective. Other fixed labels can be suppressed.
Write h(S) for the minimum worst-case number of adaptive OR
queries identifying a member of S. In particular for the full
layer of d out of n exterior items h(S)=M(d,n).

There is a continuation path of length L such that

    L >= m + h(S) + sum_k M_k log2(2 - 2^(1-k)) - E log2(3/2).   (1)

Here k >= 2 and M_k counts actual queries touching k pairs
for the first time. Count a pair once even if both endpoints
are in the query. Count from the product entry. E counts
only the exceptional steps described below, on the same path.
For two fresh pairs the gain is log2(3/2). In particular if
the remaining depth is at most m+h(S)+b, the path needs
at least sum M_k - b/log2(3/2) exceptions. With no exterior
uncertainty, E=0. The baseline alone always holds by the
alternative elementary strategy in section 3.

The action here is at a restricted history. Prefix costs
and the price of obtaining that restriction must be included
separately. For instance, if a strategy begins with m
disjoint two-item tests on a path of hits, restrict to one
defective per pair. Whenever 0 <= d-m <= n-2m the total
depth on a continuation is at least

    2m + M(d-m,n-2m) + log2(3/2) (sum M_k - E).

In this application first touches are counted **after**
the m opening tests. One cannot replace M(d-m,n-2m)
by n-2m-1 without a separate proof.

## 2. Product adversary

Maintain A x B inside the feasible family, initially the
binary m-cube times S. A is now an arbitrary set of orientations.
Use potential log2 |A| + h(B). The adversary may deliberately
discard candidates. No independence of actual posteriors is
asserted. Skip a known-hit query with full credit for its
real depth. Otherwise split the query into its parts on A
and B. Write p for the fraction of A hit by its part and
B+ and B- for the exterior hit and miss families. Define

    u = 2^(h(B+) - h(B)),    v = 2^(h(B-) - h(B)),

using zero for an empty child. Both are at most one by
restriction. At least one is at least 1/2 since one may
ask the exterior part first. An empty query part simply
misses. The following factors are two to the power of one
real test plus change of potential.

| Answer and retained product | Factor |
|---|---:|
| Hit, retain hit orientations times all B | 2p |
| Hit, retain all A times B+ | 2u |
| Miss, retain missing orientations times B- | 2(1-p)v |

Ignore zero factors and choose the largest. Every row
uses a subset of the actual child. Untouched orientations
remain free binary factors because restrictions on A use
only queried endpoints. Thus a first contact with k pairs
has p >= 1-2^(-k), even with other items in the query.
A skipped known hit pays at least this much in log units.

An exception means the **largest** factor is below one.
This requires

    0 < p < 1/2,    0 < u <= 1/4,    v = 1/2.

Indeed if u=0 then v=1. If u<1/2 it is at most 1/4 by
integrality, and v is either 1/2 or 1. In the exceptional
case the exterior miss has height h(B)-1 and the nonempty
hit has height at most h(B)-2. The largest factor is

    max(2p, 1-p) >= 2/3,

with equality only at p=1/3. In particular **no fresh pair**
can be involved. Thus an exception requires a later query
on a minority of the remaining orientations coupled to a
specific uneven exterior split. It need not actually take
the negative answer. Sum log factors to the identifying
leaf, where both product factors are singletons. This proves
(1). It also gives a sharper loss -log2 max(2p,1-p) per
exception when p is known.

## 3. Trading exceptional steps for actual goods

For each fixed t in [1,2] choose the same maximum after
multiplying the miss factor by t only at exceptions
(defined by the original factors). Let R count those
exceptions at which the chosen answer really is a miss.
For this path

    L >= m + h(S) + sum_k M_k log2(2 - 2^(1-k))
         - E log2((2+t)/(2t)) - R log2 t.                       (2)

Indeed max(2p,t(1-p)) >= 2t/(2+t) by intersecting the
two lines. Pay back the artificial factor t on actual
exceptional misses. Each such miss fixes at least one
previously ambiguous exterior item good because B+ is
nonempty. Those items are distinct and remain good in
the final exterior word. Also h(B) falls by one each time.
Thus R <= min(g,h(S)) if every exterior word has g goods.
At t=2 the E term vanishes. The other counts may change
with t. Taking the best terms from different paths is invalid.

For comparison the elementary baseline strategy fixes one
queried orientation to hit whenever possible, otherwise
follows a largest-height exterior child. It never loses
more than one unit of remaining potential per test and
keeps the unfixed orientations free. It need not earn
the premiums of (1) or (2).

## 4. Sharp cancellation on twenty inputs

Take two oriented pairs with designated endpoints x,y
and one defective i among five exterior items numbered
0 through 4. The baseline is 2+3=5, also the counting bound.
Start with x OR y. On a miss locate i in three tests.
On a hit the orientations are 01,10,11. Test the opposite
of x together with exterior item 0.

* Miss leaves x=1 and i in 1..4. Read y and locate i in
  two more tests after reading y.
* Hit leaves seven inputs. Ask whether i is in 1..4.
  If yes, the orientation is 01 and two tests locate i.
  Otherwise i=0 and two singleton tests suffice for the
  three orientations.

The largest-factor path can hit the first query (factor
3/2), then take either maximizing branch on the second
with p=1/3, u=1/4, v=1/2 (factor 2/3). The first premium
cancels exactly. Binary searches on one defective are OR
tests of the corresponding subsets. Every path has length
at most five. This refutes an unconditional positive bonus
per mixed first contact on arbitrary product families.
It does not exhibit a saving for any unrestricted
HHW layer.

## 5. Checks and remaining gap

Run python -B -m unittest test_mixed_rank test_swap_margin.
The first test independently computes minimax heights by
recursion on all nonempty subfamilies of each nontrivial
fixed-weight layer on five items. It combines the resulting
split types with all nonempty orientation subsets on three
pairs and all query masks. It checks the unweighted move
bound and four values of t. It also checks every prefix of
the twenty-input tree against actual OR masks.

[Witnesses](WITNESSES.md) gives a way of extracting free
orientations under its hypotheses. Their existence does
not imply they must first be touched together. Even when
they are, the example shows why an unrestricted continuation
argument needs to constrain later minority queries or
exploit additional candidates outside the product.
