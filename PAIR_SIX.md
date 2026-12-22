# The sixth query with earlier pairs

**Unreviewed research draft.** Assume [FOREST_PREFIX](FOREST_PREFIX.md), [SIXTH](SIXTH.md) and the same earlier-row identities. Count the two given positive triples on (8,26) as tests one and two. Take the all-positive branch through five hits, so test six leaves budget 17.

**Result.** In the overlapping core, even with earlier pairs, test six has width at least two, uses only private or fresh items and takes at most one item per earlier pool. The same holds in the disjoint core except possibly when the first four pools are mutually disjoint and the first pair comes fifth, either wholly fresh or touching one old pool. The shared-point prohibition holds even in those exceptions.

This gives a simple intersection graph through six hits in the covered cases. It does not exclude new cycles or establish the bound on the number of edges previously obtained for six pools of size at least three.

## The fifth miss

By FOREST_PREFIX the first five pools form a forest. Each edge represents a distinct shared item. Through four hits there is at most one pair and it has degree two. A fifth pool takes at most one private item per old component and cannot use a shared point.

Suppose the fifth test is a pair. Mark the old vertices it touches and the earlier pair if present. **No old edge can contain all the marks.** Otherwise on a miss fix that edge item defective. This is possible because test five avoids shared items. The other two pools are intact and have size at least three. Retain triples, intersecting in at most one position. On seven defectives in 23 items these cost at least 19 by [TRANSFER section 6](TRANSFER.md), exceeding the 18 remaining tests. This is a restriction of the miss family and does not require the proposed strategy to answer the fifth test negatively on any other assignments.

Consequently if a pair occurs and there are fewer than two edges, the first four pools must be disjoint. Indeed an earlier pair already brings two edges, and a fresh fifth pair with even one old edge violates the marked-edge test. If there are no pairs, SIXTH already gives the result.

## Eleven shapes suffice

Here are representatives for the remaining forests with pairs, forgetting time order. Write ij for an edge between vertices i and j, with labels 0 through 4.

| Pair vertices | Base edges | Additional edges, one choice per alternative |
|---|---|---|
| 1 | 01,12 | none or 23 or 34 or 23,34 or 23,24 or 23,04 |
| 1,4 | 01,12 | 34 or 23,34 |
| 1,3 | 01,12 | 23,34 |
| 1 | 01,23 | none or 34 |

For example, the last row is a fifth pair joined to one old vertex with no old neighbor. If its neighbor had an old incident edge, that edge would contain every mark. The other three vertices can form an edge and an isolate or a three-vertex path. The tests independently generate all time-labelled forests on five vertices, impose the necessary pair degrees and the fifth miss condition, then compare up to relabeling with this table. Allowing an earlier pair in any old slot only enlarges the check.

## Sixth query

SIXTH already prohibits a shared point. To rule out two private items from the same pool, take a hit and require this particular pair positive. It implies the query and the old pool, so those two requirements may be dropped. The pair is now isolated. Contracting it costs one and leaves four pools on (7,25) with budget 16. In the table every old pair already meets another pool and cannot supply two private items. For each nonpair vertex remove that vertex, preserving its former edge positions in the other pools. The 41 resulting tests of the budget all fail.

For a singleton take the miss. On (8,25) check the exterior miss and each possible private miss. A private miss in a pair forces its remaining shared item. A private miss in a larger pool leaves at least two positions, keeping every incident edge. These 56 tests of budget 17 also fail.

For both reductions use minimal widths, retaining all shared positions and enough private items for a triple in each unaffected nonpair, or a pair in a shortened nonpair. Degree can force greater width. There is no assumption that a vertex of degree two or more originally had no private positions. The smaller requirements define subfamilies of the original children.

[Run the tests](test_pair_six.py) with python -m unittest -v test_pair_six. The lower bounds use at most seven query levels in [the existing checker](test_forest_prefix.py). The forest enumeration checks coverage independently of the child exclusions. The two exceptions are gaps in this reduction, not upper strategies.
