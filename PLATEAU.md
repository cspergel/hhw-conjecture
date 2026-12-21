# Finite obstruction at offset six

Unreviewed continuation of [REPLAY §§1–4](REPLAY.md). On the earlier rows of the first-failure reduction $M(k,3k+2)=3k$. The following excludes $M(k,3k+6)=3k$ for those rows **through $k=12$**. This concerns one plateau, not the whole conjecture through 12. By [THREE §4](THREE.md), for $d\le14$ it excludes all three third-query types that hit opposite private sides of two overlapping triples in the reduced opening.

Suppose $k$ is the first such row, $n=3k+6$, with budget $3k$. Binary search excludes $k=1$. REPLAY §4 excludes $2\le k\le7$ by two-hit counting. Hence $k\ge8$, and for $l=k-1$ we have $M(l,3l+6)\ge3l+1$.


## 1. Forcing the first three pools

Keep a positive subset of five queried items on each hit once the width is at least five. No assumption about a miss on a shrunken test is necessary. The first two pools have size at least five and intersect in at most one position by REPLAY §4.

One positive **five-set** at $l$ and offset six costs at least $3l$. Indeed replay the five-set from the unrestricted root. A miss leaves $3l+1$ items, affordable in $3l-1$ further tests. As $M(l,3l+6)\ge3l+1$, the hit needs at least $3l$. This argument does not replace a positive five-set with a smaller pool for an upper bound.

A third query containing a shared item can fix it defective on a hit, leaving at least $3l+6$ items unrestricted. This exceeds the remaining $3k-3=3l$ tests. If the third query takes two private items of the same pool, contract their positive pair on a hit, leaving the other five-set. This costs at least $1+3l$, again impossible. Thus a third query of size at most four would leave two pools of size at least four on a miss, from which we can select two disjoint triples. At $k$ and offset two these cost at least $3k-2$ by replay, more than the remaining budget. Hence we obtain three positive five-sets with pairwise intersections at most one and no item common to all three.

## 2. Fourth query

For $8\le k\le12$ four disjoint positive pools of sizes $5,5,5,4$ have more than $2^{3k-4}$ assignments. So do three of sizes $3,5,5$. The checks use
$$\sum_{J\subseteq [r]}(-1)^{|J|}\binom{3k+6-\sum_{j\in J}s_j}{k}.$$
Disjointness minimizes the count. Replace one occurrence of a shared item by an unused one, conditioning on all other bits. For one defective between the two bits, the old requirements can only need the shared bit, whereas the new requirements can need both bits. At weights zero or two there is no change. Iterate, using the ample unused positions.

Thus a fourth query of width at least four is impossible on a hit. So is one containing three items of one earlier pool, by retaining just those three as a positive triple and keeping the other two five-sets. Nor can the query contain a shared bit, since fixing it defective leaves the other five-set at $l$ and at least offset six, costing $3l>3k-4$.

On a miss of width at most three, each previous pool loses at most two private items, at most three in total. Hence the smallest remaining pool has at least three members and the other two have at least four. Select a triple from the smallest, a disjoint triple from the next, and a four-set from the last. The four-set meets either triple in at most one position. Restrict the universe to $3k+2$ items retaining these sets.

Replay the three pools in that order. The first two miss branches are affordable within $3k-1$ total tests by REPLAY §3. The third miss leaves $3k-2$ items. According as zero, one or two triples are shortened, the remaining cost is at most
$$ H_2(k,3k-2),\qquad 1+H(k-1,3k-3),\qquad 2+M(k-2,3k-4). $$
Each is at most $3k-4$ by REPLAY §1 and the earlier rows. Since $M(k,3k+2)=3k$, all three hits need at least $3k-3$ more tests. That exceeds the fourth-query miss budget $3k-4$, completing the exclusion.

The size-four counting inequality fails at $k=13$. Replaying three positive triples directly at offset six would not fix this. Even the first miss at offset three is not shown affordable at the required budget.

## 3. A separate small case at the original boundary

The reduced row $d=4$ has 14 items, four defectives and budget 11. Count both children of the third query in the normalized REPLAY menu. Only disjoint triples of widths 3,3,3 survive the child capacity 256. A third miss requires $H_2(4,11)\le8$.

For clarity, a split is count-admissible if each child fits half the leaf capacity. [test_plateau.py](test_plateau.py) verifies the following lists by inclusion-exclusion on pool intersections, without searching decision trees.

* $H(3,7)>5$. Only a triple singleton is count-admissible. Its miss costs $1+M(2,5)=5$ more. Also $H(3,9)\ge1+M(2,8)=7$ by pair restriction, and $H_2(3,8)>5$ by 36 candidates.
* $H_2(4,8)>6$. Only a triple singleton fits. Its hit leaves $H(3,7)$.
* $H_2(4,9)>7$. An exterior singleton misses to $H_2(4,8)$, an exterior pair hits to $1+H_2(3,8)$, and a triple singleton misses to $1+H(3,7)$. These exhaust the splits.
* At $H_2(4,11)$ an exterior pair fails on a miss and a triple singleton misses to $1+H(3,9)$. The remaining split is xy with x in xab and y exterior. Its hit leaves xab, xy, cde positive with budget seven. Only y alone or a wing a with a fresh f can split. A y miss forces x and leaves $H(3,9)$. An af miss leaves xb, xy, cde on nine items with six tests. Only b, y or c up to symmetry can split. Either of the first two misses forces x and leaves $H(3,7)$. A c miss requires contracting de, leaving xb, xy with 19 candidates on seven items and four remaining tests.

Thus the reduced row is excluded, which together with REPLAY excludes a first failure at defective count five or below. These are internal finite arguments, with no claim of improving published finite coverage.
