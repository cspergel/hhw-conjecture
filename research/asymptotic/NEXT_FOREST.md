# A forest through the fourth hit

Unreviewed AI-assisted research draft. This covers all five
contact types in the early-rise exception of [Early four](EARLY_FOUR.md).
It does not exclude the wholly fresh continuation.

## 1. Result

Keep all hypotheses and notation there. After the positive
answers xy, U=azw and S the six positive rows are

    X=xab, Y=ycd, Z=zeu, L=xy, U=azw, S=s123.

Here 1,2,3 are fresh and up to symmetry s is b,c,e,w or
a fourth fresh label 4. The total is k+3 defectives. Set
j=k-1, i=k-2, f=h-2. By [Next rows](NEXT_ROWS.md) and
the crossing assumptions,

    F(j,g)=h-2, F(i,g)=h-5, F(k-3,g)=h-7.

The row graph joins rows sharing a label. It is a forest
with one shared label per edge, no label in three rows.
The next query V exists. For internal s use Early four,
and for s=w,4 fix x,z defective to leave disjoint Y,S
at (j,g), needing at least h tests, the whole budget.

**V avoids every shared label and takes at most one private
label per component.** In particular the row graph remains
a forest after the fourth hit. For s=b,c,e the query has
four or five labels by Early four, hence at least three new
ones. For s=w it has at most one old contact. For s=4 it
can take one in S and one in the other component.

## 2. Cycle and matching proof

Fixing a shared label defective removes both incident rows.
Among the four remaining rows in every case there is another
adjacent pair (checked below). Fix its shared label defective.
Two rows remain at base j. They require at least f+2=h
tests by pair contraction if disjoint, or by projecting
their shared label and then contracting a pair if adjacent.
Thus V cannot include the original shared label, since its
hit would leave only h-1 tests.

Suppose V takes two private labels in one component. The
unique row path between them, including both end rows, and
the two-label part of V make a cycle of length c, one more
than the number of path rows. For c=2 require their pair
positive. Otherwise require all consecutive cycle pairs
positive. This implies the V hit and the path rows. None
of the selected labels occurs in the remaining rows. The
[cycle rule](VERTICAL_FORESTS.md) reserves ceil(c/2)
defectives and costs 1+(c mod 2) tests, also valid for c=2.

Among the remaining 7-c rows choose a matching of m edges.
Fix those m shared labels defective. In the untouched forest
merge every edge by [Star lift](STAR_LIFT.md). Each merger
costs a test, removes a defective and one row, and preserves
excess. No new intersections arise except the inherited
forest edges. All restrictions fit since the number of rows
is bounded and both counts are large.

Put l=floor(c/2)+m, and let E be the sum of size minus two
on rows outside the path and matching. Before mergers there
are 7-c-2m such rows. After subtracting one test per surviving
row the base and normalized upper budget are

    k-4+l,    h-9+2l.

For l=3 the budget h-3 is below F(j,g). Larger l cannot
occur. For l=2 it is exactly F(i,g), so E>=3 is impossible
by D(i,g)=.995<3a and the ample reserve in [Weighted minimum](WEIGHTED_MIN.md).
For l=1 it is exactly F(k-3,g), so E>=4 contradicts absence
of tight excess four. Higher excess can always be shortened
and pairs contracted.

The following counts are unordered pairs of private labels.
For every pair in a single component at least one matching
passes one of the three exclusions. To reproduce, remove
the path and recursively take a remaining row, either leaving
it unmatched or pairing it with each available neighbor.

| s | c=2 | 3 | 4 | 5 | 6 | 7 | distinct components |
|---|---|---|---|---|---|---|---|
| b | 5 | 2 | 3 | 14 | 4 | 0 | 0 |
| c | 4 | 6 | 3 | 4 | 5 | 6 | 0 |
| e | 4 | 5 | 6 | 5 | 2 | 6 | 0 |
| w | 5 | 0 | 13 | 0 | 10 | 0 | 0 |
| 4 | 8 | 3 | 4 | 2 | 4 | 0 | 24 |

For example with s=c and V taking b,w, impose the triangle
a,b,w on X,V,U. Leave Y,L,Z,S unmatched. Their excess is
four. Merging along c and y gives (5,3) at k-3, impossible.

## 3. Short queries in the two remaining types

For s=4,w fix x,z to leave Y and S. If |V|<=3 and V
avoids S, on its miss shorten Y to a pair and contract it.
The four-pool at j,g-|V| now costs at most h-2, impossible
by the four-pool bound at g-3 in Early four. Therefore V
takes exactly one label in S, necessarily one of its fresh
members. A singleton miss leaves two triples at j,g-1
which need f+2=h, impossible. Thus a short V has size
two or three. If s=w all its other labels must be new.

For s=w and |V|=3, the miss additionally forces tight (3,3,3)
at (j,g-3). Fix w defective after this miss, removing U,S
and leaving X,Y,Z with link xy in h-1 tests. To solve the
unlinked triples open xy. Its miss leaves two pairs and a
triple at (j,g-5). By [Shift link](SHIFT_LINK.md) section 5,
that triple costs f-1, so the miss fits h-1 as well. The
total h equals F(j,g-3)+3 since the early rise gives
F(j,g-4)=F(j,g-2)=f-1.

This rules out tight (3,3) at (i,g-1) in that subcase.
Otherwise build (4,3,3) at (j,g-1) by adding one member
to a triple of the preceding tight (3,3,3) and a free label.
Test these two labels. A miss costs h more. On a hit test
the free label. If good remove both and use the tight (3,3)
at (j,g-2), of height f+1. If defective remove it, locate
one defective inside the four-pool using two tests, and
use the proposed (3,3) at (i,g-1). That costs f-1 by
[Next rows](NEXT_ROWS.md), since F(i,g-1)=f-3.
Thus the total is at most f+3, giving forbidden tight
excess four since F(j,g-1)=f.

Run python -B -m unittest test_next_forest. The finite check
verifies the combinatorial cover, not the prior infinite lemmas.
