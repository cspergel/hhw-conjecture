# Five positive answers force a forest at 26 items

**Unreviewed research draft, conditional on the earlier rows.** This is a necessary condition for either of the two cores in [TRANSFER §6](TRANSFER.md). It leaves fresh disjoint pools possible. It does not prove M(9,27).

Start with two specified positive triples, disjoint or overlapping once. Suppose their continuation has height at most 21 for eight defectives in 26 items. Use the normalizations of [THREE](THREE.md) and [REPLAY](REPLAY.md), numbering these hits 1 and 2. At depth t the remaining budget is 23−t. Assume the earlier rows used in [CHOICE](CHOICE.md), including M(k,3k+2)=3k through k=7. Work along the positive branch, deleting redundant tests.

**Claim.** Through the fifth query every item occurs in at most two pools, any pair of pools meets in at most one item, and the intersection graph on pools is a forest. Queries four and five have width at least two. Through four there is at most one size-two pool and it joins two previously separate components using one item in each. In particular a new query through step five can use at most one old item from each previously formed connected component, and that item must have been private.

## 1. Small inputs to the argument

Write H_j(k,n) for the cost of j disjoint positive triples. A positive pair isolated from other restrictions contracts for one test, removing one item and one defective. A chosen shared item fixed defective removes those same counts without a test. Both operations leave all irrelevant positions free.

* M(6,23) ≥ 19 and M(5,20) ≥ 16 by CHOICE §2. Thus M(5,23) ≥ 17. At budget 16 the first miss forces width at least four, but a four-set hit has 33,649−11,628 = 22,021 candidates, exceeding 16,384. Consequently H_1(6,24) ≥ 18 by retaining a pair. Also H_1(6,23) ≥ 17 by M(5,22) ≥ 16.
* H_2(7,23) ≥ 19, including the variant with intersection one, by [TRANSFER §6](TRANSFER.md). H_1(7,23) ≥ 20 by replay. Hence on 25 items two positive triples cost at least 19 even when they intersect once. A pair and triple there cost at least 19 too, by contraction if disjoint or fixing the intersection and using M(6,24) otherwise.
* Two auxiliary bounds are **H_2(6,24) ≥ 17 and H_3(7,24) ≥ 18**. [The small checker](test_forest_prefix.py) proves these by bounded case splits. It needs no table of earlier rows. At each node count by inclusion-exclusion, contract isolated pairs, remove forced singletons, and try one query per vector of counts in the item incidence classes. Exclude each query by a child above capacity or by applying the same argument to one child, with at most seven query levels in all. Once a partial query has too many hits or no misses its extensions need no consideration. On a miss erase its items from all pools and relabel the active positions. Only a true result certifies exclusion. Run `python -m unittest -v test_forest_prefix`.
* On seven defectives in 24 items the same checker gives at least 18 for the three additional shapes needed below. In set notation they are (012,034,567), (012,034,156), and (012,03,356). These represent an edge plus an isolate, a path of three triples, and a path with a middle pair. Larger pools can be restricted to these sizes while retaining their shared positions. Thus for a three-pool forest with at most one pair, that pair of degree two, the lower bound is 18 on 24 or more items.

## 2. Cycles

Here assume the prospective graph is simple and has no item in three pools. Cycle edges then give distinct items. No other pool uses those edge items.

A triangle can be certified by requiring at least two of its three edge items defective. This costs two contractions by [THREE §4](THREE.md). At step three the residual M(6,24) costs at least 19, so 21 exceeds 20. At step four the remaining pool costs at least 18 on the same row by H_1(6,24), or by 1+M(5,23) for a pair. At step five two remaining pools cost at least 17 by H_2(6,24) if disjoint of sizes at least three, or M(5,23) if they intersect. An old pair outside the triangle must meet the other remaining pool. Indeed both its items were already shared before step five. Otherwise its two neighbors would be the two old vertices of the triangle, forming an earlier triangle. The new pool belongs to any first cycle.

A four-cycle has two alternating two-item covers, giving one skip by CHOICE §1. At step four this gives 1+M(6,24) ≥ 20. At step five retain the remaining pool as well for at least 1+18.

A five-cycle earns **two skips with three fixed defectives**. Restrict its five edge bits to have no adjacent zeros. A longest path in a reduced optimal tree must touch these bits. At weights three and four there are multiple placements. If untouched they must be full at both sibling leaves, and replacing one cycle defective with an outside defective from the sibling creates a third candidate at the parent. At depth zero use any outside good instead. By rotation fix a queried cycle bit defective on first contact and skip that test, just as in CHOICE. The other four bits in path order must have no adjacent zeros. Either alternating pair of defectives suffices, so CHOICE earns another skip. The result is 2+M(5,23) ≥ 19, above 18.

## 3. Propagating the graph

The third-query restrictions of THREE give simplicity, no triple point, and only the cross pair as a possible width two. Section 2 excludes a triangle.

**Fourth hit.** A shared item would certify two old pools and the query, leaving one pool costing at least 20 on row seven by H_1(7,23). In this case the remaining pool cannot be a pair because an old pair is the middle of a three-vertex path. Two private items in one old pool give one contraction plus two remaining pools costing at least 19 by §1. Both exceed 19. Section 2 now rules out cycles.

**Fourth miss of width at most two.** If the old graph is a path with two edges, at least one endpoint is untouched since joining both makes a cycle. Fix the edge opposite that endpoint and keep its triple, costing at least 20. Otherwise all three old pools have size at least three. With at most one old position touched, retain an isolated pair and two triples whenever the shortened pool is isolated or there is no shortening. If there is an edge and the affected pool is incident to it, fix that edge instead and keep the opposite triple. For no shortening and one edge use the isolated pool for the pair. In each case §1 gives at least 20 after the miss. Therefore width two must join different components, and there is at most one pair through four.

**Fifth hit.** A shared item leaves two pools costing at least 19 on 25 items. Two private items in one pool give a contraction plus three remaining pools on 25. If they are disjoint all have size at least three, since an old pair had two neighbors and lost at most one. Otherwise fix an intersection, choosing one incident to the pair if present. The untouched pool has a triple. Either way this costs at least 1+18. Apply §2 to exclude cycles.

**Fifth singleton miss.** If the old graph has a matching of size two, fix both shared items for M(6,23) ≥ 19. If edgeless, contract a pair in the affected pool (any pool for an exterior miss) and keep three disjoint triples, costing at least 1+18. Otherwise the graph is a star with possible isolates. If the singleton touches a nonisolated pool, fix an incident edge and keep two intact triples on 24 items. This works also for an exterior singleton. Any old size-two pool is the star center, so disappears here. If an isolated pool is touched, contract its remaining pair. The other three pools on 24 items still have any old pair at degree two, so the extra shapes in §1 give 1+18, as required.

## 4. Scope

These conditions still allow three further fresh triples in either core. A first cycle of length six at step six is also excluded by the two alternating covers, since 1+M(5,23) exceeds 17. Shorter cycles first appearing at step six require checking the additional pools. The argument does not force a cycle, nor does it cover arbitrary later negative branches.
