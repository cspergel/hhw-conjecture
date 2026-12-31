# The second query after a selectable hit

Unreviewed AI-assisted research draft. Assume the minimizing
excess-three setup and absence of tight excess four as in
[Weighted minimum](WEIGHTED_MIN.md), final section. Let the
opening Q have size u>=3, meeting each old pool at most once.
Write h=F(k,g), j=k-1 and f=h-3. That draft gives

    F(j,g-s)=f for s=0,1,2,
    D(j,g-s)=.596+Bs,  B=.3005-e,  a=.399.

After the hit let S be the next query. We claim

* If u>=4 then |S|>=3.
* If u=3 then |S|>=2. A pair must lie entirely in the union
  of the constrained pools including Q, avoiding shared labels.
  It can take two from the same pool only in the lone-five case.
  Its miss forces tight excess two at (j,g-2).

## Proof

There are q old pools. The remaining budget is h+q-1, one
above f+q+1. Call the old pools and Q the rows. Shared labels
each belong to Q and one old row. Fixing such a label defective
leaves q-1 disjoint old pools at base (k,g), needing at least
h+q-1 tests. Thus S avoids every shared label. The branch
cannot already be a leaf, as merging the shared labels by
[Star lift](STAR_LIFT.md) gives at least f+q+1 tests including
the projections.

After either answer to S, budget is f+q+1. Merging shared
labels one at a time costs one test per merger in the lower
bound, decreases row count by one and preserves total excess.
The resulting list has normalized budget f at base (j,g-s)
if s goods were removed. We use this only with rows of size
at least two and s<=2. Pairs may be contracted. All lists
fit by construction, with one designated defective per disjoint
row and j remaining defectives. If excess exceeds the comparison
target, shorten rows to reach it and contract pairs. Reserve
g-s-2j>=6 suffices through excess three. The minimum comparison
therefore forbids excess at least two at s=0 and at least three
at s=1,2, since .596<2a and .596+2B=3a-2e.

If S takes two labels of a row R, require their pair positive
on the hit. Replace R by this disjoint pair, releasing its
other labels from R only. Merge any remaining shared labels.
Excess is 3+(u-2)-(|R|-2), at least two unless R is an old
five and u=3. Even there three contacts would allow replacing
R by a triple and give excess two, impossible.

For |S|=s<=2 on the miss, every row retains at least two
labels by the preceding paragraph. If p labels were internal,
excess is 3+(u-2)-p, necessarily below three. Hence u=3 and
p=s=2. Equality of the normalized budget with F gives tightness.
Larger second queries, including fresh triples, remain open.

## A separate sufficient condition for a crossing pair

Consider two disjoint positive triples A+x and B+y with a
positive pair xy. Here A and B are disjoint two-sets. Replace
x,y by one unrestricted label z, reduce the defective count by
one and require A union B positive. The new problem has height
at most that of the linked problem if a solving tree for the
latter uses only outsiders before first touching x or y on
every path. Other constraints on outsiders are allowed.

Simulate the outsider prefix. If the first touch includes x,
test B union {z} instead. On a hit set x defective and copy z
to y. On a miss move the two A positions into B, set A and y
good and x defective. In each branch this injects the smaller
inputs into the old hit subtree, preserves the prefix and
satisfies both triples and the link. All future queries translate
by relabeling and constants. Exchange sides for a y touch.
If the prefix terminates before either touch, the same injections
have disjoint images (B or y positive versus both absent), so
there is at most one smaller input there. This argument does
not justify arbitrary prefixes meeting A or B.
