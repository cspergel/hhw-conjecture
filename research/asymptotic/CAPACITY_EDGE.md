# Inverting the ordinary row at a cost increase

Unreviewed AI-assisted research draft. We translate an entire
constant interval of ordinary costs into two exact heights of
positive-pool problems. This restricts the three-test drop in
[Next rows](NEXT_ROWS.md). It does not eliminate general drops.

## 1. Exact inversion

Write F(d,g)=M(d,d+g). Let C(t) be the largest g>=0 with
F(d,g)<=t, for fixed d>=2 and nonnegative budget t. It exists
by counting. Let P(m,x) be the height for exactly d defectives
on m+x labels, with a designated positive m-set and x outsiders.
Multiple defectives in the pool are allowed. Increasing either
argument cannot decrease height, by padding a known good.

Take t such that a=C(t-1)>=1, G=C(t)>a, w=G-a>=2.
Restoration gives F(d,G)=t and F(d,G+1)=t+1. Then

    P(w,d+a)=t-1,        P(w+1,d+a)=t.

Indeed every optimal root at G tests at least w labels, since
a smaller pool could miss and leave more than a goods. Select
just w members and require them positive. The original hit
tree works, so P(w,d+a)<=t-1. At G+1, opening with w+1
labels leaves at most t-1 on a miss. Hence P(w+1,d+a)>=t.
By [horizontal augmentation](LIST_TRANSFER.md), growing
a positive pool by one costs at most one. Both equalities follow.

Equivalently, keeping d+a outsiders fixed, w is the largest
positive pool searchable within t-1. Thus the inverse ordinary
row can be recovered one increment at a time from constrained
capacities. Also every optimal root at G has a hit subtree
using the full remaining budget even on the restriction to
any w selected members. At G+1 a (w+1)-opening is optimal.

## 2. The vertical drop

Let i=d-1, v=t-F(i,G). Since w>=2, individual testing saves
at least one test at G relative to the d+G-1 benchmark
(use F(d,a+1)=t). Downward transfer gives v>=2.
Locating a defective in the positive pool by halving and
forgetting additional information gives

    v <= 1+ceil(log2 w),
    t-F(i,G+1) <= ceil(log2(w+1)).

In particular width two forces v=2. If w=3 and v=3 then

    F(i,G-2)=F(i,G-1)=F(i,G)=t-3,    F(i,G+1)=t-2.

To see this, the second bound and restoration force the rise
at G+1. The positive triple at G costs t-1, one above tight.
So F(i,G-1)=t-3, since a rise at G would produce a tight
triple by growing a positive pair. Nor can a triple be tight
at G-1: by [two-good enlargement](POOL_GROWTH.md) it would
give a tight four-pool at G+1, of cost t-1 instead of t.
Consequently there was no rise at G-1 either. Here F(i,G-1)
saves by transfer and the displayed values. Pair insertion
has room since G>=4.

When w=3 and v=3 a four-label opening is also optimal at
G. Its miss leaves at most a goods, and halving the known
positive four-pool costs at most 2+F(i,G)=t-1 on the hit.
Thus the plateau does not force unique opening size.

## 3. Applying the test to a crossing

Use the selectable follow-up of [Next rows](NEXT_ROWS.md)
with d=k-1, i=k-2, f=h-2=F(d,g) and F(i,g)=f-3.
There F(d,g-2)=f-1. Let G be the last column with value f.
If G=g then width is at most two, impossible by section 2
(the width is at least two by two more items at the preceding
saving cell). Thus F(d,g+1)=f. If G=g+1 and the rise to f
occurred at g-1, width is three. Either F(i,g+1)=f-2 or the
two flat triples of section 2 line up, with no tight triple at
(i,g) or (i,g+1). In the latter case F(i,g-1)=f-3 also.

For the first conclusion there is a direct check. If G=g,
two more items force F(d,g-1)=f. An opening triple at g+1
can miss into g-2 at cost f-1. Its hit costs at most f-1 by
enlarging a positive pair at (i,g), since F(i,g)=f-3.
This would solve (d,g+1) in f.

## 4. Many positive pools at once

Here is a version for a family of tests, even overlapping.
At (d,g) of ordinary cost t choose a sequence of l tests
with sizes at least g-C(t-1-s) at positions s=1,...,l,
where l<t. On a first miss at s one may forget all prior
hits and finish in t-1-s further tests. Impossible misses
need no continuation. Thus the all-hit family is nonempty
and has height at least t-l. Otherwise this sequence would
solve the ordinary problem in t-1. The bound only uses sizes,
so rows can be chosen to give a desired incidence pattern.

## Checks and limits

Run python -B -m unittest test_capacity_edge. The tests check
eight ordinary endpoints, selected independent labelled
replays, two-pool bounds and the artificial costs from
[Triple prefix model](TRIPLE_PREFIX_MODEL.md). At d=2 and
G=13 the width is five, t=7 and v=3. At G=29 the width is
nine, t=9 and v=4. These are ordinary examples, not examples
satisfying all the hypotheses of the weighted minimum.

The artificial costs retain three-test drops at starts of
width-three plateaus. They pass the two new height identities
at the sampled ends. An argument ruling out only drops at the
last column cannot exclude this pattern.
