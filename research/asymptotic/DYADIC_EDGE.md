# Ordered first-defective codes at a capacity edge

Unreviewed AI-assisted research draft. The method uses ordered
prefix codes as in [Two base defectives](TWO_BASE.md) section 5.
Kirkpatrick and Klawe's [Alphabetic Minimax Trees](https://epubs.siam.org/doi/10.1137/0214039)
studies the general objective of minimizing maximum depth plus
a prescribed leaf cost in fixed order. We use the elementary
aligned interval construction below. The group-testing conclusions
are derived here.

## 1. Width versus vertical drop

In [Capacity edge](CAPACITY_EDGE.md) let w be the width of the
ordinary plateau ending at G, t=F(d,G), i=d-1, f=F(i,G),
v=t-f and a=G-w. Then

    w >= 2^(v-1) - 1.

When F(i,G+1)=f the stronger bound w>=2^(v-1) holds.
Thus a drop of four requires at least seven columns, and a
drop of five at least fifteen.

The same proof works with arbitrary prior positive clauses
on a fixed outside set. Let n=x+w, x>d>=2. Take an optimal
opening of w>=2 fresh labels on n labels with prior rows P on
the x outsiders, cost t rising to t+1 on adding a free label.
Assume the prior rows feasible at weight d-1. Put

    f=H(P,d-1,n-1),    v=t-f,    u=H(P,d-1,n)-f in {0,1}.

Write B(r) for height at d on those x outsiders with P and a
disjoint positive r-pool. By [Restricted shadow](RESTRICTED_SHADOW.md),
B(w)=t-1 and B(w+1)=t. The ordinary case uses x=d+a and
empty P. The canonical width-w opening works by Capacity edge.

In B(w+1) locate the first defective in pool order. The first
position leaves continuation cost f+u. Every later position
costs at most f, by deleting the earlier goods and padding.
Allocate intervals of lengths 2^u,1,...,1 in units of 2^f.
All start at multiples of their lengths. If they fit in
2^(v-1) units, dyadic subdivision gives a tree of height at
most t-1 including continuations. Indeed each split asks a
prefix of the pool, and a block of length 2^b has depth at
most v-1-b before its continuation. Suppress empty branches.
Consequently w+2^u>2^(v-1), giving both claims.

## 2. Equality forces many exact heights

Let L=v-1>=2. At the smallest allowed width for the given u,

    w = 2^L + 1 - 2^u,

every 2<=r<=w satisfies B(r)=f+ceil(log2 r). The same is true
with between x and n-r outsiders, adding unconstrained labels.

For b=1,...,L-1 take r=2^b+1. If B(r)<=f+b, in the preceding
code retain the first w+1-r positions separately and group
the last r as one interval of length 2^b. Its continuation
is exactly B(r), since the earlier pool labels are good.
The lengths now sum to

    2^u + (w-r) + 2^b = 2^L.

The final interval is aligned since it ends at 2^L. This
contradicts B(w+1)=t. Thus B(r)>=f+b+1. Monotonicity in r
gives the lower bounds for all r>=3 through w and one-label
enlargement from 2 to 3 gives B(2)>=f+1. Extra outsiders
preserve the lower bound by padding. For the upper bound,
locate one defective by halving, remove it and ignore all
other answers. At most n-1 labels remain, with P intact.

In particular the cost on the outside problem with d-1
defectives is f throughout populations x+1 through n-1:
binary search on the positive pair would otherwise beat
B(2). This proves the flat interval without needing a
separate two-good extension. For width three and v=3,
u=1 is forced. For width four and v=3, the u=0 case also
attains the stated minimum.

## 3. A restriction at the earlier crossing

Use [Crossing pairs](CROSS_MIN.md) with j=k-1, F(j,g)=h-2,
a selectable follow-up U meeting R, and no tight excess four
nearby. In particular the desired four-pool at (j,g-2)
cannot have height at most h-2, by reassembly there.

The triple R at (k,g-2) opens with a touching pair or a
triple. A miss and shortening to a pair give F(k,g-5)<=h-2,
using padding if the query has size two. Also F(k,g-6)>=h-2
by the weighted comparison (a lower value gives -6e).
Thus both costs equal h-2. The two remaining cases are

* If F(k,g-4)=h-1 then F(k,g-1)=h. Otherwise the plateau of
  value h-1 has width four ending at g-1, so its opening
  supplies a positive four-pool at (j,g-1) in h-2 tests.
  Padding gives the forbidden height at g-2. Moreover R must
  open with a disjoint triple: a touching pair would lower
  F(k,g-4), and a touching triple hit would give the forbidden
  four-pool by projection. Hence its miss leaves a tight
  triple at (k,g-5) and its hit gives tight (3,3) at (j,g-2).
* If F(k,g-4)=h-2 then F(j,g-3)=h-3. Indeed at (k,g-4)
  the flat run forces an opening of at least three labels.
  Its hit supplies a tight triple at (j,g-4), where the
  ordinary cost is h-4 by transfer and two more items from
  there to (j,g-2). A cost h-4 also at (j,g-3) would give
  the forbidden four-pool by [two-good growth](POOL_GROWTH.md).

Neither case is eliminated. Run python -B -m unittest
test_restricted_shadow test_capacity_edge test_cross_min.
Finite checks include the code layouts and sampled widths.
They do not establish the infinite assertions on their own.
