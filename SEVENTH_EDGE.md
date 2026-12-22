# One path remains for shared contact at test seven

**Unreviewed computer-assisted research draft.** Assume the reductions and
earlier-row bounds in [SEVENTH_PAIRS](SEVENTH_PAIRS.md) for either (8,26)
core. This concerns the branch with six hits, counting the two given
positive triples. It does not settle M(9,27).

If test seven contains any shared item, the graph through six must be
the path 5-0-1-2-3-4 with pairs at 5,1,4 and triples at 0,2,3. Vertex 5
is the sixth test. The only possible queries here are the shared item
of 2 and 3 alone or together with one fresh item. Neither is certified
feasible.

## Boundary argument

Write x for the item of edge 23. By SEVENTH_PAIRS the first five form
0-1-2-3-4 and vertex 5 is a pair touching one of the sets below.
Keep every edge item and shrink nonpairs to triples, keeping all 26
positions in the universe. All degrees are at most three. Let F denote
a position outside these minimal pools. Check the following children
at budget 16, with the indicated sufficient query depths.

| Neighbors of 5 | Occupied positions | Hit on x plus any other occupied item | Hit on x plus two F | Miss on x plus one F |
|---|---:|---:|---:|---:|
| 2,3 | 9 | 7 | 8 | 9 |
| 0,3 | 9 | 7 | 8 | 9 |
| 0 | 10 | 8 | 8 | open |

Every numbered cell gives an exclusion. A hit on a subset implies
a hit on the proposed query. A miss on a superset implies a miss
on the proposed query, so the last column also excludes x alone in
the first two rows. In particular a fresh item added for the miss
can be chosen even if the actual query is a singleton.

If an extra queried item was originally private, choose the triples
to retain it whenever its vertex has degree below three. For a
degree-three vertex it may instead count as F under the restriction.
Either interpretation is covered in the first two rows. In the last
row every degree is at most two, so no extra occupied contact escapes.

## Widths in the last row

On the remaining path each nonpair has degree two. If one is larger
than three, retain four there and triples in the other nonpairs.
Take the **sixth miss**, removing the private item of 0 queried with
one fresh item. Pool 0 loses one position and the other four stay
intact. For the enlarged vertex 0, 2 or 3 respectively, the resulting
(8,24) family has 105,197, 99,757 or 95,389 assignments. All three
fail budget 17 at depth seven. This also covers simultaneous
enlargements by restriction. Thus every nonpair is exactly a triple.

In particular the overlapping core must start with 2 and 3. The
disjoint core must start with 0 and either 2 or 3. The degree-one
pair 4 must be fifth since an earlier pair has degree two at birth.

## Exact remaining families

With positions numbered from zero, a representative list of six
positive pools as integer bit masks in vertex order 0 through 5 is
(49,3,70,140,264,528). The two query masks are 4 and 1028. The
parent has 88,358 assignments. Hit and miss sizes are respectively
36,745 and 51,613 for the singleton, 47,781 and 40,577 for the pair.
Both children have budget 16. The projection example in SEVENTH_PAIRS
concerns a different sixth query and gives no strategy here.

[Research tests](test_seventh_edge.py) use the bounded checker from
[FOREST_PREFIX](FOREST_PREFIX.md). Run python -m unittest -v test_seventh_edge.
