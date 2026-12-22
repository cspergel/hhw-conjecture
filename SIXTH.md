# Six positive pools with no pairs have at most two intersections

**Unreviewed research draft.** Use the earlier-row hypotheses and normalizations of [FOREST_PREFIX](FOREST_PREFIX.md). Number the two positive triples of either (8,26) core as tests 1 and 2. A hypothetical 21-test continuation has budget 23−t after t positive answers. This note studies necessary conditions only. It does not prove M(9,27).

## 1. Reduction

* Even with earlier pairs, query six cannot use a position already in two pools.
* If all five earlier pools have size at least three, query six has width at least two and takes at most one item from each earlier pool.
* If all **six** sizes are at least three, their intersection graph is a forest with **at most two edges**. Thus at least four connected components remain. In the overlapping core one edge is already spent.
* With five sizes at least three but a sixth pair, the only cycle still permitted here is a triangle with at most one additional edge. With a pair among the first five, only the first bullet is claimed in general.

All references below to the checker mean [test_sixth.py](test_sixth.py), importing the bounded exclusion procedure in [test_forest_prefix.py](test_forest_prefix.py). The case splits run at most seven further query levels. Positive restrictions only shrink the candidate set. In a simple graph with no triple point, retain each edge item and just enough private items to reach the indicated minimum size, keeping higher degree when necessary. The test function shape implements this restriction. Unused items stay in the universe.

## 2. Shared items, repeat visits and singleton tests

A sixth hit through a shared point fixes it defective and leaves three pools on 25 items with seven defectives. If two intersect, fix that intersection and keep the third pool. A triple costs at least 18 on (6,24), as does a pair by 1+M(5,23). If disjoint there is at most one pair. Indeed, with two pairs one is from the first four, hence has two neighbors. Removing the two pools of the shared point cannot delete both neighbors while leaving that pair, since that would create a triangle in the old forest. Three disjoint triples cost at least 18 by FOREST_PREFIX. One pair and two triples cost at least 1+17 by contraction and the same note. All exceed 17.

Now assume no earlier pairs. Four positive pools of size at least three in the old forest cost at least 17 on (7,24) or larger. For disjoint pools the checker uses six levels at (7,24). Otherwise fix an intersection. On (6,23) the other two triples have at least 35,803 candidates if disjoint, or fixing their shared item gives M(5,22) ≥ 16. In the latter case the fixed item certifies both, leaving an unrestricted problem.

Consequently a hit on two private items in one pool contracts that pair for one test and leaves four pools on (7,25) costing at least 17. A singleton miss in an isolated pool, or outside all pools, contracts a remaining pair in an isolated pool and uses the same bound on (7,24). If the singleton is exterior and there is no isolate, or if it touches a nonisolated pool, fix an incident edge, choosing any edge in the exterior case. Three intact pools remain on (7,24) and cost at least 18 by FOREST_PREFIX.

## 3. First cycles at step six

A six-cycle has two alternating covers, giving 1+M(5,23) ≥ 18 by [CHOICE](CHOICE.md). A four-cycle gives one skip and leaves two positive pools on (6,24), costing at least 17 by FOREST_PREFIX or by fixing their intersection. Cycle edges never occur in the remaining pools.

**Five-cycle.** Restrict its five edge items to no adjacent zeros. Use the rotation and first-touch proof of FOREST_PREFIX §2 for just the first skip. Retain all three positive pairs on the remaining four path positions, together with an outside positive triple. This is the family (01,12,23,456) on (7,25). The checker gives cost at least 17 in seven levels, hence at least 18 with the skip. Keeping the path is important, as §5 shows.

**Triangle.** Two contractions leave three other pools on (6,24). If those have an edge, retain just three triples preserving their incidence. They form a path or an edge and isolate. The checker gives at least 16 in both cases. Otherwise they are mutually disjoint. Each can attach to at most one triangle vertex, since two attachments give a four-cycle.

When all six sizes are at least three, two or more attachments already exceed 131,072 candidates. Retain two incidences and separate additional overlaps for counting as in [PLATEAU §2](PLATEAU.md). The minima with the two attachments at the same or different vertices are 144,262 and 141,630. With one or zero attachments use the checker directly on all six pools, needing respectively three and seven levels.

If the new pool is a pair it cannot carry any attachments outside the triangle. Three attachments would make the first five pools connected, excluded in §4. Two attachments at the same or different old vertices fail in five or six levels respectively. Zero and one remain open for this pair case.

## 4. Small forest list

On five vertices with no pairs the three connected trees are the star, the path and the tree with degrees 3,2,1,1,1. The minimal families have 232,641, 247,676 and 240,305 candidates. The checker excludes them at budget 18 in five, five and six levels respectively. A three-vertex path plus a disjoint edge also fails in seven levels.

On six vertices with no pairs and at least three edges there are only sixteen forests up to isomorphism.

| Components by size | Shapes | Excluded by count alone | Maximum additional levels |
|---|---:|---:|---:|
| 6 | 6 | 6 | 0 |
| 5+1 | 3 | 2 | 3 |
| 4+2 | 2 | 2 | 0 |
| 3+3 | 1 | 1 | 0 |
| 4+1+1 | 2 | 0 | 7 |
| 3+2+1 | 1 | 0 | 4 |
| 2+2+2 | 1 | 1 | 0 |

For the connected row, classify by maximum degree. Degrees five, four and two give one each. Degree three gives two branching vertices or one branching vertex with arm lengths 3,1,1 or 2,2,1. The smallest connected count is the star at 131,555. Three disjoint edges give 131,198, just 126 above capacity. For the disconnected rows take the indicated products of tree shapes. The sixteen representatives are listed in test_six_forests. This leaves six disjoint triples and the one- and two-edge cases unexcluded.

## 5. A failed shortcut with an explicit upper strategy

Let H_1(5,23) denote the exact-count cost with one specified positive triple. In fact **H_1(5,23) = 15**. There are 18,145 assignments, giving the lower bound. The checker constructs a deterministic height-15 strategy and replays it on every assignment, checking that all answer strings are distinct and prefix-free. Its first query uses one triple member and one outsider, splitting 8,721 misses from 9,424 hits. On a miss it resolves the remaining positive pair. On a hit it tests a second triple member with that same outsider.

The generator uses the lower checker to suggest splits. The upper certificate is the independent replay of actual answers with queries chosen only from the public state. For an isolated pair it asks one member. If that member misses, the partner is defective and the known zero can serve as a dummy in the unrestricted smaller problem. Forced singletons need no query. The replay does not infer feasibility from a failed exclusion.

Thus taking two skips immediately on a five-cycle and retaining only the outside triple gives 2+15 = 17, exactly the allowable budget. This cannot certify the contradiction obtained by keeping the path in §3.

Run `python -m unittest -v test_forest_prefix test_sixth`. No large decision tree for either original core is constructed.
