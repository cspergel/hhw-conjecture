# A path alternative with unrestricted link trees

Unreviewed AI-assisted research draft. This extends
[Link clocks](LINK_CLOCKS.md) from a matching to forests of
arbitrary size. It uses the outward cleanup of [Subcubic
links](SUBCUBIC_LINKS.md) and a new fixed-weight estimate in
[Layer transfer](LAYER_TRANSFER.md). Neither alternative has
been ruled out.

## 1. Statement

Suppose the ordinary tree at d defectives and 2d goods has
height at most 3d-S, with S>=delta d for fixed delta>0.
For large d some path has one of these properties.

* At least 2.5S distinct positive links are created and
  then consumed in charged deletions. Each link joined
  two different link components at its creation.
* At a cut with m<2.5S charges, there are t positive rows,
  counting triples and links, with b>t/4 isolated triples.
  Here t>=.10K-O(1), K=Omega(delta d) remaining defectives.
  Some continuation has a matching of distinct mixed hits
  as in [Contact match](CONTACT_MATCH.md) with

      .842 J >= .270 b + .040(t-b) + S - .399m - O(log d).

  In particular J>.115t+(S-.399m)/.842 for large d.

This is a tradeoff. Crossings joining existing trees can now
be retained without paying for them immediately. A single
later query can consume many links and the late bound is
weaker. No lower bound on the number of distinct deletion
queries is implied.

## 2. State and moves

Start as in Link clocks with K=d, G=2d, t=m=0. Triple
occurrences are vertices. A positive pair joining private
positions in two different components becomes an edge,
called a link. The two labels become ports. A port is in
exactly one link and its triple. Other labels can be in
at most two triples. Direct intersections do not count as
link edges, even within a component. There are no cycles
of links and degrees are at most three. Isolated means a
triple shares no label with any other row, including links.

Use the following priority order, dropping fixed goods
and skipping tests hitting fixed defectives or empty after
simplification. A root deletion removes the indicated triple
and leaves its remaining incident links to be cleaned up.
Delete each link already satisfied by a fixed port first.

1. On a queried port or shared label, fix it defective and
   erase its two rows. This deletes one or two root triples.
2. At width at least three require any three queried labels
   positive and add their triple. This respects degree two.
3. Wholly free singleton and pair tests follow the independent
   cycles of [Short clocks](SHORT_CLOCKS.md).
4. For a pair private to one triple, require the pair positive
   and project it, erasing its triple as a root.
5. For a private singleton, possibly accompanied by one free
   label, take a miss. If its triple has a link, fix a port
   defective and erase the link and triple. Otherwise project
   its remaining pair if isolated, or fix a shared member
   defective and erase the two triples containing it.
6. A remaining test takes one private label from each of
   two triples. If their components differ, require this
   link positive and add it, even when the triples share
   another label. If adjacent in the link tree, take a hit
   and use the four-cycle move of Link clocks. The two ports
   and two private labels are isolated from all outside
   constraints even if the triples share their last label.
   Erase both triples and the intervening link. Otherwise
   they have distance at least two in one tree. Miss both
   private labels. At each end fix the port directed along
   the path defective. These belong to distinct links.
   Erase both links and the two end triples. Charge one of
   the two erased links.

All answer choices are restrictions of the original subtree.
Use ordinary pair and four-cycle projections with the lifting
conventions of Link clocks. A newly named slot is free and
outside all surviving rows.

### Cleanup

In each affected tree visit the remaining branches outward
from all deleted roots. Each edge to a fresh child is
satisfied by fixing the child port defective, erasing that
link and child triple. If two roots are in the same tree,
first set aside one edge on their connecting path. It
becomes an isolated positive pair once both sides have
been cleared. Contract it. At most one such edge is needed,
since there are at most two roots. All cleanup links use
distinct ports. Each cleanup edge incurs one charge. For
a base move of debt -.601 one may waive the first cleanup
charge, if any. Use this waiver throughout.

## 3. Accounting and stopping inside a large deletion

Maintain a height upper budget

    2.399K + .3005G - t - S + .399m + O(1).

For D defectives, E goods and h net rows removed, spending
c tests including projections, the debt is
2.399D+.3005E-h-c. Rule 1 and rule 4 cost -.601. Rule 2
and new links cost zero. The clocks have bounded partial
errors. Rule 5 costs at most zero, removing one defective
and at most two goods with h+c=3. A four-cycle costs -.202.
The distance-at-least-two miss costs .399 with D=2,E=2,
h=4,c=1. Every cleanup edge costs .399 with D=1,E=0 and
h+c=2, including the set-aside contraction. Charges thus
belong to distinct destroyed links. The clocks keep G>=2K-4
since all other moves weakly increase G-2K.

Stop on m>=2.5S or G>=4K, checking also after each individual
cleanup edge. Check the row threshold

    t >= 1.54K - .36G

on completed moves. The overshoot is bounded since each
cleanup edge to a new child lowers t by two and K by one,
and there is at most one set-aside contraction per move.
A threshold crossed only transiently need not stop the walk.

Throughout, before the two immediate stops, the nonnegative
remaining height and S-.399m>.0025S imply
3.601K>=.0025S-O(1). This estimate also applies to partially
cleared states, counting every pending edge in t. At each
step t<=.82K+O(1), including pending edges. One witness per
remaining row with arbitrary filling therefore proves
feasibility after any proposed bounded move or single cleanup
step. Equivalently, these estimates hold initially and
persist by induction, because each individual change is
bounded. No leaf intervenes. Each complete move spends depth
and every cleanup terminates.

If the charge stop occurs, complete any feasible path. If
the upper boundary occurs first inside a cleanup, use the
following order to keep the unfinished boundary small.
Process rooted branches depth first, smallest subtree first
at every branching. A pending sibling while descending means
the chosen subtree has at most half the parent's size. Thus
only O(log d) ancestors have pending siblings, each with
bounded degree. Include the other root, its unvisited branches
and the set-aside edge, still O(log d) frontier edges.
For each edge between a deleted root or visited vertex and
an unvisited vertex, fix the port on the deleted side defective
and drop just the edge. This port has no other remaining
constraint. Treat the set-aside edge the same way if either
endpoint has been deleted. If neither was deleted keep the
edge. At most O(log d) fixings restore a family of whole
trees, changing the counts and budget by O(log d). These
last fixings are only for the boundary contradiction.

## 4. Terminal comparisons

At the upper boundary G=4K+O(log d), t<=.10K+O(log d).
Use the ordinary certificate of Layer transfer at R=4 and
all isolated fractions. Interpolate in t/K down to zero at
each test probability, using the empty exponent at least
log2(3125/256)>3.601. The mode interval there still applies.
The resulting linear margin contradicts the remaining budget.

At the row stop set R=G/K clamped to [2,4]. Apply Layer
transfer at c=1.54-.36R. Its ordinary bound excludes b<=t/4.
Use the projected bound and [Slot mass](SLOT_MASS.md) with
p=.15 and gamma=.158 for the rest. Comparing to the height
budget gives the displayed matching inequality. Bounded
overshoot affects these comparisons by O(1) in the exponents.
The matching lifts to the original path as in Link clocks,
with eligibility measured from the cut. As before, individual
restricted pairs may be parts of wider actual tests.

Run python -B -m unittest test_forest_clocks. The checks cover
finite arithmetic, not the general strategy proof.
