# Two seventh choices remain after one intersection

**Follow-up.** [EDGE_MISSES](EDGE_MISSES.md) excludes A2 on its
miss, leaving only the fresh four-set.

**Unreviewed computer-assisted research draft.** Assume the earlier
reductions of [EDGE_HIT](EDGE_HIT.md). In the (8,26) family with
six positive triples and just one intersection, **C2 fails**.
At height 17 this leaves at most the following two choices.

* Test four fresh items.
* Test one private item of an intersecting triple and two fresh
  items (A2).

In particular no seventh query can touch any of the four isolated
triples. Neither remaining choice is certified feasible. This
does not settle the other six-pool families or M(9,27).

## Three obstructions in reverse order

Draw a vertex for each positive triple. Each edge below denotes
one common item, with distinct items for different edges and
no further intersections. On eight defectives in 26 positions,
the following families cannot be solved within the listed heights.

| Positive triples | Shape | Assignments | Height |
|---:|---|---:|---:|
| 9 | Five-vertex path, one edge, two isolates | 14,991 | 14 |
| 8 | Three separate edges, two isolates | 28,080 | 15 |
| 7 | Two separate edges, three isolates | 50,625 | 16 |

The proof works down the table. At each step one remaining
query type has a hit equal to the preceding obstruction.
The shape determines the full family up to permutation because
each edge specifies one shared item and each vertex takes enough
private items to reach three. The unused positions fill out 26.
Consequently order is immaterial. The lower bounds also hold if
each required pool is enlarged, by restricting to the original
assignments.

## Masks and verification rule

Start with 7,28,224,1792,14336,114688 and append, in order,
393248 (C2), 1573120 and 2097217, taking hits. The respective
prefixes of length seven, eight and nine realize the table.
The [test](test_edge_c2.cpp) uses the [same explicit assignment
search](edge_search.hpp) as EDGE_HIT, including its isolated
pair contraction. Enumerate queries by prefixes within identical
membership columns. Screen both children through seven levels.
Each table below exhausts the survivors. Sizes count column
representatives. A numerical depth means a sufficient rejection
depth starting at a child, with either answer sufficient.

The checker permutes rows, matches positions of identical column
patterns in increasing order, and checks that the resulting orbits
partition the surviving queries. This also accounts for unused
positions. A pass at any limited depth gives no strategy.

## Nine positives

The path is 28,7,2097217,224,393248. Its middle triple has
one private item, 2097152. The separate edge is 1792,1573120.
All six survivors use the middle private item. Reverse the path,
reverse the edge and exchange the isolates independently.

| Tenth query | Size | Miss assignments after reduction | Height | Depth |
|---:|---:|---:|---:|---:|
| 2097666 | 4 | 7,209 | 13 | 9 |
| 2099200 | 2 | 3,846 | 12 | 8 |

The first query adds the private item 2 of a neighboring triple
and 512 from the separate edge. The second adds 2048 from an
isolate. Its miss leaves an isolated positive pair in 14336,
accounting for the extra height reduction. Both misses fail.

## Eight positives

Permute the edges, reverse any edge and exchange the isolates.

| Ninth query | Size | Rejection |
|---:|---:|---|
| 2097161 | 3 | 8 |
| 2097217 | 12 | Hit gives the five-vertex path above |
| 2049 | 12 | 9 |
| 14680065 | 6 | 9 |
| 6293504 | 2 | 8 |
| 65011712 | 1 | 8 |

The linking triple 2097217 takes private items 1 and 64 from
different edges and one fresh item. Its hit joins the edges to
make the path. Thus all 36 representatives fail.

## Seven positives

Exchange the two edges, reverse either and permute the isolates.

| Eighth query | Size | Rejection |
|---:|---:|---|
| 524297 | 2 | Hit by EDGE_HIT |
| 257 | 12 | Hit by AC_CLOSE |
| 65 | 4 | 9 on miss |
| 524353 | 4 | 9 on hit |
| 1572865 | 4 | 8 |
| 3670017 | 4 | 9 on hit |
| 1573120 | 3 | Hit gives three edges above |
| 7864320 | 1 | 8 |
| 16252928 | 1 | 8 |

For 524297 the triangle 7,28,524297 has three distinct shared
items. Together with the other edge and three isolates this is
the eight-pool obstruction in [EDGE_HIT](EDGE_HIT.md). For 257
the path 1792,257,7,28 has a pair in second position. It maps
to 50,3,13,98308 in [AC_CLOSE](AC_CLOSE.md), with 224,393248
mapping to 448,393280. Both transfers check the entire incidence
matrix at height 15 and rely on the cited exclusions.

The last structural case 1573120 uses 256 from 1792 and two
fresh positions to make the third edge. This finishes all 35
representatives. The C2 hit is therefore impossible.

## Replay

Compile with assertions enabled on a CPU supporting POPCNT.

~~~sh
clang++ -O3 -std=c++17 -mpopcnt test_edge_c2.cpp -o verify_c2
./verify_c2
~~~

The two transferred results have separate tests and dependencies
in the linked drafts. The new checker verifies their applicability.
