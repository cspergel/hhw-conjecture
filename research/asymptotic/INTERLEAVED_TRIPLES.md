# A crossing limit with interleaved fresh triples

Unreviewed AI-assisted research draft. This is a lower bound
for a restricted prefix. It does not imply that the ordered
returns of [Star returns](STAR_RETURNS.md) occur in this form.

## Why a single favorable path can mislead

Partition 3d labels into d triples (a_i,b_i,c_i). If all
triples test positive, each has exactly one defective.
Test consecutive pairs (a_i,b_{i+1}) for 1<=i<d. If these
also all hit, the possible words are

    a^j b^(d-j) or a^j c b^(d-j-1).

Indeed after a non-a the next symbol must be b. Code a,c,b
by 2,1,0 respectively. The sums give each integer from 0
through 2d once. Testing a_i asks if the sum is at least
2i, and b_i asks if it is at most 2i-2. Thus binary search
meets the counting bound of ceil(log2(2d+1)) more queries.
On the all-a word the d-1 returns even give an identity
matrix on the corresponding a witnesses. The substantial
saving along this branch says little about the worst case.

## A different branch

For d defectives among 3d items use the following responses
while the strategy stays within these two moves, in any order.

* A query containing three fresh items opens a triple. Use
  exactly those three as a disjoint block. Answer hit for
  the first floor(d/2) openings, then alternate miss and hit.
  On a miss the entire query must consist of that fresh
  triple and any already certified goods. For simplicity one
  may require every opening to have this form.
* A query containing one item from each of two previously
  positive blocks may be answered hit by requiring this
  crossing pair positive. Its edge must join different
  components of the graph on positive blocks and the
  resulting maximum degree must be at most three. Physical
  items may be reused even at the same vertex. Extra labels
  in the hit query are harmless.

Here fresh means outside every previously selected block.
Additional padding on a hit does not constrain the padding
items because the selected subpool already guarantees that
hit. Goods certified by earlier opening misses are excluded
from fresh items.

If the strategy takes enough such steps to reach

    number of crossings + .09 (number of openings) >= .38 d,

its worst-case height is at least 3.001 d - O(log d).
In particular after opening a full partition, on this
branch even .29 d forest crossings are too many for large d.
The conclusion allows adaptive ordering and choice of edges.
A strategy can escape the hypothesis by using other tests.

## Counting the branch

Write r,k,e,v for the numbers of openings, positive blocks,
edges, and nonisolated vertices, all divided by d. At the
first threshold crossing, up to O(1/d),

    k=min(r,.25+.5r),    e=.38-.09r,
    38/109 <= r <= 1,    e <= v <= min(2e,k).

The lower endpoint follows from e<=k<=r. There are
(3-3r+3k)d available items. Every prefix is feasible.
Root each tree, choose at each nonroot the item used on
its edge to the parent and one arbitrary item at each root.
This meets all positives with kd defectives. Fill to d
arbitrarily, since at least (2.25-o(1))d items remain.

For counting, replace repeated ports by different members
of their block, making all incident endpoints distinct at
each vertex. This cannot increase the fixed-weight count.
Condition on the other items and the number of defectives
in this block. Each incident edge whose far end is good
requires its local label defective. The number of distinct
required labels can only increase after splitting, so the
number of completions can only fall. The triple itself
still requires a nonzero count. Repeat one block at a time.
This reduction is for counting only.

Now apply [Layer transfer](LAYER_TRANSFER.md) section 1 to
the split family. Every item belongs to at most two rows.
The coefficient at weight d is interior since k<=.75+o(1).
A mode parameter p can be chosen at most .7 for large d
by the upper mode bound. For p<.005 put z=p/(1-p). The
generating polynomial has at least one term at weight kd.
Thus the log count divided by d plus r+e is at least

    (1-k)log2 199 + r+e - O(log d/d)
      >= .25 log2 199 + 1.29 - O(log d/d).

For the last inequality minimize the piecewise affine
expression at r=1 (it decreases on both pieces).

For other p use intervals [l,h] in [.005,.7]. At l put
q=1-l, f=1-q^2, g=1-q^3, H=1-q^3/(1+q). Define log
probabilities in bits, without query credits,

    u(i) = (i/2) log2 f
           + log2(1-q^3 / ((1+q)^i H^(i-1))),
    A = log2(g^2-q^2 f^2),
    D = min(u(2),(u(1)+u(3))/2).

For any nontrivial component of size n the log probability
of satisfying its triples and links is at least A+(n-2)D.
Indeed the rooted argument of Layer transfer section 2
with no attached leaves gives the u terms for nonroots.
Pair the root leaf with one other leaf. Their combined
probability factor is at least

    f H (1-q^3/((1+q)H)) = g^2-q^2 f^2.

Pair every degree-three vertex with a remaining leaf and
use the degree-two terms individually. There are (v-e)d
nontrivial components, so by independence the product log
probability per d is at least

    (k-v) log2 g + (v-e) A + (2e-v) D.

The actual success probability is increasing, allowing
evaluation at l. Add the population terms and the tests
already spent. The certificate checks

    r+e - log2 h - (2-3r+3k) log2 q
        + (k-v) log2 g + (v-e) A + (2e-v) D > 3.001.

For each interval this is affine on each segment with v
at either endpoint. The breakpoints are 38/109, 1/2, 3/4
and 1, including the switch 2e=k. Bounded rounding in the
counts is harmless on this compact p interval. Mode transfer
loses O(log d) bits. Counting the leaves still needed below
the prefix now proves the height bound.

Run python -B -m unittest test_interleaved_triples. This
checks 798 rational intervals, the chain through eight
blocks and selected small split forests. The unrestricted
problem still permits arbitrary departures from the prefix.
