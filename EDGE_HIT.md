# Three seventh choices remain after one intersection

**Follow-up.** [EDGE_C2](EDGE_C2.md) excludes C2 as well,
leaving at most a fresh four-set or A2.

**Unreviewed computer-assisted research draft.** Continue
[EDGE_A3](EDGE_A3.md) under its earlier hypotheses. For the
six positive triples with just one intersection, AB1 fails.
The seventh choice is now at most **4, A2, C2**. In particular
it must use at least two fresh items. This conclusion does not
cover the six-disjoint-triple or four-set families.

## Backward implication

On (8,26) use the six masks 7,28,224,1792,14336,114688 with
17 further tests. Here is the chain of necessary choices on hits.

1. Suppose AB1, mask 131081, hits. [EDGE_AB1](EDGE_AB1.md)
   forces 786464 up to symmetry.
2. On its hit [EDGE_NINE](EDGE_NINE.md) and
   [EDGE_TEN](EDGE_TEN.md) force pair 320. Its miss actually
   fits, as the [explicit tree](EDGE_TREE.md) demonstrates.
3. Take the **hit** on 320. The rest of this draft rules out
   height 14. Thus the forced pair fails, then the forced eighth
   triple fails, then AB1 fails. Only one bad answer is needed
   at each step.

The seven-positive family of a triangle with three distinct
intersection items and four isolated triples is therefore itself
excluded at height 16. The eight-positive family of a triangle,
a separate edge and three isolates is excluded at height 15.
The latter statement also forbids closing the triangle after
C2 when this reproduces the same eight pools.

## The ninth hit

Require all nine masks positive:

    7,28,224,1792,14336,114688,131081,786464,320

There are 14,535 assignments. A split needs at least 6,343
and at most 8,192 misses. Pool 320 joins 224 to 1792. We may
permute the three triangle vertices and exchange isolated
triples 14336 and 114688. Swapping the ends of the separate
edge no longer preserves this family.

The [checker](test_edge_hit.cpp) screens all column representatives
through seven query levels on both children at height 13.
The 26 remaining masks fall into the following classes. The
last column gives a sufficient rejection depth from the child.
It suffices that either answer fails.

| Tenth mask | Class size | Depth |
|---:|---:|---:|
| 1048594 | 3 | 8 |
| 1048640 | 1 | 8 on hit |
| 15729152 | 1 | 8 |
| 7342080 | 2 | 8 |
| 3145858 | 3 | 9 |
| 2560 | 2 | 9 |
| 3146368 | 1 | 10 |
| 3408000 | 1 | 10 |
| 1310722 | 3 | 10 |
| 15728642 | 3 | 10 |
| 2050 | 6 | Miss below |

For 1048640 the miss removes item 64 and one fresh position.
This forces 256 defective by pool 320, discharging 1792 as
well. The result is the seven-pool problem of EDGE_TREE at
height 13 up to relabeling. It is important to use the hit.

## Linking the other component

Test 2050 joins a private triangle item to an isolate. Its miss
clears 2 and 2048. The surviving pair in 14336 is 4096,8192.
Apply the [isolated pair lemma](DRAFT.md), spending one test.
Fix 4096 defective and leave 8192 free. Omit the two goods
and fixed defective, moving the spare to zero-based index 16
and otherwise retaining increasing order. On (7,23) the masks
are now

    3,160,14,112,896,7168,8197,49168

The checker enumerates these 3,638 assignments independently
and compares them with the projection. At height 12 a screen
through eight child levels leaves seven tests. **Every one fails
on its miss.** Here are the sizes and heights after removing
forced singletons and contracting any isolated pair.

| Local mask | Assignments | Height |
|---:|---:|---:|
| 1032, 9216 | 889 | 10 |
| 1280 | 925 | 10 |
| 66304 | 1730 | 11 |
| 81928, 90112 | 1675 | 11 |
| 82176 | 1760 | 11 |

Ten more levels suffice for each rejection. These tests belong
to the contracted problem. The proof uses necessity of solving
that problem, without assuming any particular order in the
uncontracted tree.

## How to audit the computation

The C++ checker uses explicit assignments. For each item store
the set of assignments containing it as a bitmap. A query hits
the union of its item bitmaps. Skip constant columns and take
prefixes within equal pool-membership classes, which are
exchangeable. Stop extending a query when the hit exceeds
capacity or includes every assignment. No extension can improve
that side. Both answers of a nonconstant query are exact filters
of the parent list.

For a hit add the queried pool. For a miss clear its items
from the universe and pools. Delete redundant supersets before
contracting. The remaining family is always the full set of
fixed-weight assignments satisfying the remaining positive
pools. Consequently the height, live size, remaining weight
and full incidence matrix suffice as a cache key. Sorting rows
and columns twice only relabels the family. It can miss some
isomorphisms, but equal keys give the same problem. The hash
table compares the entire key.

A rejection follows by induction on the search depth. Capacity
failure is immediate. Otherwise every informative split must
have a rejected child. At the cutoff the checker makes no
rejection from a fitting count. Trying shallower depths first
and reusing a rejection at larger depth preserve this implication.
Passing the screen supplies no upper bound. The item swaps in
the table are checked against the original pool masks.

Compile with assertions enabled. The optional final argument
replays just the 2050 miss.

```sh
clang++ -std=c++17 -O3 -mpopcnt test_edge_hit.cpp -o verify_hit
./verify_hit
./verify_hit final
python -B -m unittest test_edge_tree
```

The new exclusions start at the ninth hit. The three preceding
drafts and their tests supply the earlier choices. This does
not establish the original M(9,27) identity.
