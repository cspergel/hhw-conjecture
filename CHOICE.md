# Two ways to certify the same answers

Unreviewed research draft. Sections 1–3 concern finite exact-count trees. Section 4 is an independent conditional improvement to [TRANSFER](TRANSFER.md). Neither proves HHW.

## 1. Two covers earn a test

Suppose two distinct r-subsets A and B of the n live positions each meet every required positive pool. With d defectives, $r\le d<n$, the remaining cost is at least
$$1+M(d-r,n-r).$$
More generally one may keep additional upward-closed requirements supported off their union, with the same requirements on the right, provided the restricted family is feasible. Here the two covers need only meet the other pools.

Fix the common part defective and restrict to assignments containing all of A or all of B. On the symmetric difference S this means all of one of two equal nonempty halves are defective. Take a minimum-height tree for this restriction with redundant queries removed. Every maximum-depth path must examine S. Otherwise its leaf must have S entirely defective, since at every smaller feasible weight on S there are at least two placements. Its sibling is also a leaf and must likewise have S full. Add to the first assignment an outside defective present only in the sibling and delete one member of S. The parent's earlier misses remain misses, all earlier hits persist and one full half remains. This makes a third candidate at the parent, impossible. At depth zero the same exchange uses any outside good if S is full.

Simulate this tree with one half fixed defective and the other free. At the first contact on each path choose the fixed half to include a queried position, mapping the free labels to the other half. This is consistent because no earlier query used S. Skip the certain hit. All original longest paths lose a test. This proves the bound by the same argument as the [isolated pair](DRAFT.md), even when the original clauses had no symmetry. One cannot repeat the saving just because many distinct covers exist.

## 2. Offset five through eight defectives

Assume the earlier-row identities of [ROOT](ROOT.md) for the rows used, in particular $M(k,3k+2)=3k$. Then
$$M(k,3k+5)\ge3k+1\quad(2\le k\le8).$$
For $3\le k\le8$ we prove simultaneously that **two specified positive four-sets meeting in at most one item** on this universe cost at least $3k-1$. These statements are conditional, and this proof does not need the row $k=8$ for the application to nine defectives.

At k=2 any first query of width at most three fails on its miss. A four-set hit has 34 candidates, above 32. Induct up from here. On a proved row l a specified positive four-set at offset five costs at least $3l$ by replay from the root, since a miss leaves offset one and costs $3l-1$ more.

On row k suppose the root budget is $3k$. The first query needs width at least four by its miss. Keep four items on its hit by restriction. Write $l=k-1$. A second query taking two from the first set costs at least $1+M(l,3l+7)$ on a hit by pair contraction, above $3k-2$. A miss of width at most three leaves a triple at offset at least two, costing at least $3k-1$ by [THREE](THREE.md). So it suffices to exclude two four-set hits at budget $3k-2$, which also establishes the simultaneous claim.

For k=3,4 count the two hits directly. Otherwise a third query using a shared point fixes it defective on a hit, leaving the unrestricted earlier row at offset seven. Taking two private points in one pool allows a pair contraction, retaining the other four-set. Both exceed $3k-3$. A miss of width at most three leaves two triples, possibly overlapping in one, at offset at least two. These cost at least $3k-2$ by [TRANSFER section 6](TRANSFER.md) on the core of size $3k+2$. Hence keep a third four-set on a hit. Count these three hits directly at k=5,6.

At k=7,8 the fourth query cannot use a shared point, since fixing it on a hit leaves a positive four-set costing at least $3l>3k-4$. Width at least four fails on a hit by counting. So does width three taking at least two private positions from previous pools. For the latter count retain two incidences, in the same pool or different pools, separating all other overlaps. Separation can only lower the count by [PLATEAU section 2](PLATEAU.md). The two retained positions are private, so the other repeated occurrences can be separated without disturbing them.

Consider a miss in the remaining cases. At width three at most one old position is lost. Width one or two loses at most two.

* If a pool shrinks to a pair, width is two. If the pair is isolated, contract it. The two other four-sets on row l at offset five cost at least $3l-1$, so the total exceeds $3k-4$. If the pair meets another pool, fix a shared defective and retain the untouched third four-set at offset five, also sufficient.
* Otherwise at least one four-set remains. Choose two disjoint triples in the other pools whenever possible. The only obstacle is two intersecting pools of size three. Then width was two and fixing their shared point again leaves a four-set at offset five.
* With disjoint triples and a four-set, restrict to offset two and replay as in PLATEAU section 2. Both intersections with the four-set have size at most one. This gives $3k-3$ further tests, a contradiction.

All counts are in [test_choice.py](test_choice.py) using inclusion-exclusion. Four disjoint four-sets fail the needed count at k=9. The proof uses offset five only on prior rows during induction. In particular k=1 would be false here.

## 3. Consequences at 26 items

At d=8 in the reduced budget 23, four hits with two distinct two-item covers are impossible. By section 1 they cost at least $1+M(6,24)\ge20$ further tests, using section 2 on the smaller universe of 23. Even a **single** two-item cover rules out a fifth query touching that cover or a singleton fifth query. Fix the cover on a hit through it, or after a singleton miss elsewhere. At least 23 items remain on row six and only 18 tests remain.

For example, take two disjoint positive triples and a third positive query meeting each once at x and y. The fourth query avoids x and y by [THREE section 4](THREE.md). It cannot take a fresh position from each of the original triples, even with extra padding. If these positions are a and b respectively, the hit has covers xb and ya. Nor can it take two private positions in one original triple, since either of them paired with the opposite shared position covers all four hits. Therefore the fourth query has width at least three by THREE. The same proof works for a path of three positive pools with endpoints of size at least three, disjoint endpoints and distinct single intersections with the middle pool. A small miss would leave an intact endpoint opposite a shared singleton, forbidden by THREE section 1.

This still permits a fresh fourth triple and one-sided tests. No conclusion about the full 26-item cost follows yet.

## 4. Arbitrarily delayed assignment of one child

Use exactly the comparison policy, pre-tail window, protections and .437 cutoff of TRANSFER. Retain all its transfer hypotheses. Ordinary attempts have weights 1 for A and $t=1.097$ for P, of total weight J. Assign an ordinary child predictably to at most one actual live padding source below, breaking ties in fixed order. No first-examination condition is imposed.

* Each ordinary hit block can supply one child. A P hit supplies only A.
* Each clean free descendant of an ordinary miss can supply one child of either type after an unprotected activating hit. This includes a free survivor after a wedge miss.
* A wedge from an ordinary miss can supply one child of either type through any of its positions after an unprotected activating hit. After an activating miss use only the free survivor rule.

Use only actual unprotected sources with no active successor at activation. A charge consumes the source. Retouches before assignment do not consume it. Count all unassigned attempts E including all Q discharges. Then
$$t\,\mathbb E E\ge .007\,\mathbb E J+.876\,\mathbb E Q-o(H).$$

For the free rule record the free bit on activation as in TRANSFER section 4. The supply of actual zeros surviving the hit is at most $.373$ per activation plus $.079$ per discharge in aggregate. This uses $1/1.235-.437<.373$ and the separate .358 minimum. At the selected child, a miss requires that label zero and the fresh recipient position zero. In the enlarged record drop all other padding. The fresh factor remains independent. In the public record the child miss probability is above .467 for A or .468 for P. Divide each type's aggregate by its own fresh zero probability. This charges at least .639 zero labels per unit weight since $.468/m(y)>.739>.639t$ and $.467/m(a)>.639$. Apply the two chain-rule estimates separately with total error $o(H)$ as in TRANSFER. The recorded label is charged only once, regardless of the intervening observations. Hence free supply costs at most $v=.373/.639$ per activation plus $.124$ per discharge.

For a wedge activation simply allow t on every unprotected hit, even when the center eventually supplies the child. A miss can create at most one free survivor, paid in the preceding aggregate. Thus the allowance per wedge is
$$w=.563t+.437v.$$
Indeed a regular unprotected activation misses with probability at least .437, protected hits supply nothing, and clean wedges cannot pad discharges. A never-activated wedge earns nothing. This avoids estimating any posterior of an examined wedge.

Summing by parent type gives
$$.533t+.467w<.993,\qquad .470+.530(2v)<.993t.$$
The endpoint directions follow from $t>w$ and $2v>1$. Therefore assigned weight is at most $.993\,\mathbb E J+.124\,\mathbb E Q+o(H)$. Unassigned ordinary weight is at most $t(E-Q)$, proving the claim. In the same low-fallback regime as TRANSFER this forces more than $.000370H$ expected exceptions for large H.

A useful variant lets P hits supply P too. For each such assignment pay an extra .097 on the right of the assigned-weight bound, equivalently add $.097\,\mathbb E N_{PP}$ to the left of the displayed exception inequality. The argument does not control this count, multiple children per source, outside sources or high fallback. The local tests check arithmetic and finite configurations, not the comparison lemmas.
