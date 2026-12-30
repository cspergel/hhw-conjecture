# Forcing four units of excess near an isolated mark

Unreviewed AI-assisted research draft. We strengthen
[Cross or miss](CROSS_OR_MISS.md) under **additional** local
height equalities. The argument handles the three lists
(5), (4,3), (3,3,3) together by keeping the tests that
linked their pools. It does not prove the asymptotic cutoff.

## 1. Statement

Use F(k,g)=M(k,k+g). A list of q disjoint pools, each
required positive, at base (k,g) has k+q defectives and
g goods in total. The pools may contain multiple defectives.
Its excess is the sum of the pool sizes minus 2q. It is
tight if its height is F(k,g)+q. By the isolated-pair lemma
this is a lower bound. As in Cross or miss, a tight list
can be shortened to any lower nonnegative excess. Contract
resulting isolated pairs, removing one defective and spending
one test per pair.

Take d,g>=20, t=F(d,g). Write [b,r] for the base

    k=d-2b-r,   G=g-2b,   H=t-5b-2r.

Suppose for 0<=b<=4 and 0<=r<=6 we have

    F(k,G)=F(k,G-1)=H,
    F(k,G-2)=H     when r=0,1,
    F(k,G-2)=H-1   when r>=2.                              (1)

Thus at r>=2 a pair miss shifts the base to [b+1,r-2]
when those indices are in range. A hit followed by the
usual projections advances r by one. The array begins
with the six entries of a [grid mark](SAVING_GRID.md).
The large lower cutoffs on d,g are for convenience.

**Theorem.** At some [b,6], 0<=b<=4, one of

    (6), (5,3), (4,4), (4,3,3), (3,3,3,3)

is tight. No premise that many marks lie on a single
vertical line is needed. We do need (1), which has not
been derived from an isolated mark alone.

The proof also gives a local growth result. Any tight
list of excess three at [b,2], b<=3, forces excess at
least four at [b,6] or [b+1,6]. The two possible terminal
bases of Cross or miss have indices [0,4] and [1,2].
The proof below works back from the original mark to
handle the [0,4] possibility, keeping the earlier history.

## 2. Forest comparisons

Allow m positive pools of size at least two to form a forest
in the incidence graph, with no label in more than two pools.
The total is k+m defectives and G goods at [b,r].
A label shared by two pools can be deleted using
[Star lift](STAR_LIFT.md). Spend one test and one defective
and replace the two pools by the union of the remainders.
This preserves the forest, the base and the excess. Thus
the height is at least H+m. Equality gives a tight disjoint
list of the same excess by projection. The projection need
not keep the same next query.

Here is the root rule we use **before** projecting. Suppose
the forest is tight, and any matching in the graph joining
pools on shared labels has size at most r. A matching means
edges with no common pool. Then an optimal next query avoids
every shared label and meets each component in at most one
label.

Indeed if a shared label is queried, fix it defective. The
two incident pools disappear and the hit is certain. The
remaining forest has base [b,r-1] and m-2 pools, requiring
H+2+m-2 tests after the hit. This exceeds the budget.

If two queried labels lie in one component, their path
contains l-1 old pools. Require positive pairs around the
resulting cycle of length l including the query edge.
The m-l+1 off-path pools avoid the cycle labels because
the path endpoints are unshared and internal labels already
have degree two. They form a forest and can be contracted
at a cost of one per pool. Use the [cycle comparison](VERTICAL_FORESTS.md)
with c=ceil(l/2), including the single pair for l=2.
The base after these reductions is [b,r-a], where
a=l-1-c. This is available because the old path has
a matching of size floor((l-1)/2)>=a. The remaining cost
after the certain hit is at least

    m-l+1 + 1+(l mod 2) + H+2a = H+m.

Thus the root rule holds. In every use below, deleting
at most r distinguished pools leaves disjoint pools, so
each matching has size at most r.

If all pools have size at least three, a miss of one label
leaves the same lower bound by (1), so the query has size
at least two. At r=0,1 it has size at least three, since
a pair miss also leaves each pool with at least two labels.
The same size conclusions hold for an empty forest. When
some pools are pairs we obtain size bounds by restrictions
specified below, not by assuming their endpoints can miss
without forcing defectives.

For a query of size at least j>=2 select j of its labels
and impose that pool positive. The hit is fixed. By the
root rule this adds a forest edge in the sense of a new
pool vertex, with excess increment j-2, at [b,r+1].
Its lower bound H-2+m+1 matches the budget H+m-1.
This works whenever r+1 is available. In particular, a
tight disjoint list can carry its excess to larger r
through 6 by selecting pairs, projecting and dropping
isolated pairs between steps.

## 3. Retaining the actual pair hits

Suppose, for contradiction, that the theorem fails. By
carrying, no tight forest in the window has excess at
least four.

Start with a tight disjoint list of excess three at [b,r]
with r=2 or 3 and q<=3 pools, all of size at least three.
Take the actual hit as long as the query is a pair joining
two different current components through original pool
labels. Call these pairs links. After c links the full
base is [b,r+c]. The links form an ordinary forest on
the q original pools, so c<=q-1. No endpoint is reused
by the root rule. A query of size at least three would
immediately give excess four by a hit.

For each component choose any one original pool as its
representative. Root the component there. For each link
fix its endpoint in the child pool defective. The c fixed
defectives cover the c links and every nonrepresentative
pool. What remains is a disjoint list of q-c pools at
**the original [b,r]**, with exactly its lower-bound budget.
Indeed the total defectives and budget each decreased by c
from the start, counting the c answers in the budget.
No query before the links has to be simulated again.
The actual next test avoids the fixed labels and is an
optimal root under every such restriction. It has size
at least two. This explains why a pair chain cannot end
by querying a singleton.

Eventually the next pair meets at most one original pool.
Take its miss. It shortens at most one pool, never a link.
The full base becomes [b+1,r+c-2], with at least two
excess units. Drop a shortened isolated pair, if present,
by the pair lemma and choose a new optimal tree in that
case only. No link was lost. Choose any representative of size
at least three in each remaining component. Only one pool
was shortened, and any resulting isolated pair was dropped.
The same fixing argument now gives base [b+1,r-2] with
all representatives of size at least three. At least one
component remains because the full excess is positive.

**Case r=2, b<=3.** The representative restriction forces
a query of size at least three. In the full tree take a
selected triple hit S. The same restriction, retaining S,
is a tight forest at [b+1,1]. Indeed S avoids the fixed
labels and meets each component at most once. All its
pools have size at least three. The next query therefore
also has size at least three. In the full tree select a
triple hit again. The full excess has reached at least
four at [b+1,c+2]. In this reasoning the full matching
bound follows by deleting the c links and any newly added
triples. This proves local growth, including when a link
was already present and its hit continuation was supplied
at the tight budget. Only that continuation is used.

It follows that excess three is impossible at [b,2] for
b<=3. Two triple hits from [b,0] or one from [b,1] now
exclude even excess one at [b,0] and excess two at [b,1],
respectively, for b<=3.

**Case r=3, b<=1.** The miss above must follow at least
one link, since otherwise it gives excess two or more at
[b+1,1]. It must shorten one pool, for otherwise the
full excess stays three and the next forced triple hit
gives four. The representative restriction at [b+1,1]
forces that next triple hit S. After S the full excess
is three at [b+1,c+2]. The following actual query V
has at least two labels by the same representative
restriction at [b+1,2], and at most two by the full
excess bound.

In **every** such restriction, the miss of V goes to
[b+2,0]. It must erase all excess there. Each contact
removes only one unit, since the representative pools
and S have size at least three, and V avoids shared
labels. Thus each restriction must contain just one
representative, a triple, and V must meet both it and S.
If S intersects that representative the root rule already
forbids this. With two or more possible triple representatives
in the same component V would have to meet both in addition
to S, also impossible.

For clarity the possibilities are exhaustive. A five-pool
cannot have a link. For (4,3) the single link joins both
pools. Shortening the triple leaves a possible four-item
representative. Shortening the four-pool leaves two possible
triple representatives. For (3,3,3) at least two untouched
triples remain, either in distinct components or as alternative
representatives of the same component. This excludes excess
three at [b,3] for b<=1.

## 4. Returning to the opening

A single tight four-pool at [b,2] for b<=1 is now impossible.
A triple hit gives excess three at [b,3]. A pair miss
retains at least one excess at [b+1,0]. A tight five-pool
at [0,4] is likewise impossible. A triple hit gives four
excess units and a pair miss leaves at least a four-pool
at [1,2].

From the empty list at [0,0], take two selected triple
hits, projecting to disjoint pools between steps. This
gives excess two at [0,2], necessarily two triples.
The query cannot have size three or more by the [0,3]
exclusion. A pair must link the two triples or its miss
leaves excess at [1,0].

Take that link hit. The actual next query has size at least
two by fixing either link endpoint. If it is a pair, it
meets at most one old triple by the root rule. Fix the
endpoint in that triple (either endpoint if neither was
met). The untouched triple survives the miss at [1,0],
impossible. So take a selected triple hit. If it meets
the old component, Star lift projects to a tight five-pool
at [0,4]. Otherwise we have exactly three disjoint original
triples with one link already present, at the budget
of the r=2 argument after c=1 hits. That argument applies
directly and forces excess four. This final contradiction
proves the theorem.

## 5. Checks and limits

The synthetic table in Vertical forests has nine marks
through row 520 at C=1. Each satisfies (1). At each mark,
all 25 final candidate budgets still pass the ordinary leaf
count test. No realizable strategy is asserted for that table.

Small exact searches show why the three configurations
cannot simply be identified. Entries are actual heights,
with k=2. The tight budget is F plus the number of pools.

| g | F | (5) | (4,3) | (3,3,3) |
|---|---:|---:|---:|---:|
| 4 | 5 | 6 | 7 | 8 |
| 5 | 5 | 7 | 8 | 9 |
| 6 | 6 | 7 | 8 | 10 |

Run python -B -m unittest test_four_excess test_cross_or_miss
test_vertical_forests on one line. The exact search uses all
OR tests and asks whether the tight budget suffices. For the
negative cases individual testing gives the matching upper
bound one higher. These small instances do not satisfy (1).
The tests also check the synthetic windows, terminal counts
and representative choices for three triples. They are not
a formal verification of the theorem. No priority claim.
