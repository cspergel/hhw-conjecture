# Two overlaps among six hits must share a pool

**Unreviewed research draft, conditional on the earlier rows and [SIXTH](SIXTH.md).** Use either (8,26) core, a hypothetical continuation of height 21, and number its two specified triples 1 and 2. Work on the positive branch. Throughout this note the first six pools have size at least three. The remaining budget is 17 after six hits and 16 after seven. No assertion here disposes of an earlier size-two query.

## 1. Result

[SIXTH](SIXTH.md) leaves at most two intersections, with distinct shared items and at most one item per intersection. The two intersections cannot be on four different pools. If there are two, the first six pools must all be triples. Three of them form a path with two edges and the other three are isolated.

In that path case the seventh test is reduced to **four shapes** up to relabeling.

* One private endpoint item and two fresh items.
* The private middle item and one member of an isolated triple.
* The private middle item and two fresh items.
* Four fresh items.

The shapes are necessary possibilities only. For the overlapping core the original edge must be in the path if a second overlap occurs. The disjoint core can also remain disjoint.

## 2. Why the seventh test needs only binary incidence flags

A seventh hit using a shared item fixes that item defective. Four intact old pools remain on (7,25), costing at least 17 by SIXTH §2. Thus every old item used is private.

A hit using two private items in one pool contracts that pair for one test and leaves five intact pools on (7,25). If any two meet, retain one intersection and separate other incidences for **counting only** by the argument of [PLATEAU §2](PLATEAU.md). Five triples with one edge have 33,966 assignments, greater than 32,768. For five disjoint triples there are only 25,920 assignments, but the bounded checker excludes budget 15 in eight further levels. Either way the contraction gives at least 17, again impossible. This also applies when there are fewer than two old intersections.

For two edges on four pools, first restrict each pool to a triple preserving its intersections. This suffices for a lower bound on the entire six-hit family. The seventh query is now that of a reduced tree on the restriction, without any assumption that a seventh query on a larger family is unchanged. For adjacent edges we need the actual pool sizes to use the menu. Retain four positions in a putative larger pool and three elsewhere, preserving all incidences. In order of endpoint, middle and isolate, these restrictions have 117,693, 109,647 and 123,693 candidates. The checker excludes budget 17 in six, seven and four levels respectively.

## 3. The case split

For two disjoint edges label the pools AB, CD, E, F, with AB and CD denoting intersecting pairs. For a path use A–B–C, D, E, F. Choose at most one private position per selected pool. The flag string in [test_seventh.py](test_seventh.py) follows alphabetical order with trailing zeros dropped. A dash means only fresh positions. Fresh positions are interchangeable. Quotient by interchanging matched pairs and their ends, or reversing the path, and by permuting isolates.

Count the assignments on each side of each width and flag vector. For a miss, delete every queried item from the universe and from each pool. The hit count is the original count minus the miss count. Each side must fit 65,536 leaves.

| Previous graph | Assignments | Types passing that split | Types left after child checks |
|---|---:|---:|---:|
| AB and CD | 107,920 | 10 | 0 |
| A–B–C | 101,088 | 17 | 4 |

The two tables in the test give one failing child per excluded type. H7, for example, means the positive child at budget 16 fails within seven further levels. The procedure uses inclusion-exclusion, isolated pair contractions and incidence classes as in FOREST_PREFIX. The only shared certificate across the two tables is the seven-triple graph consisting of a three-vertex path, a separate edge and two isolates. Its degree sequence, simplicity, and absence of a triple point determine the family up to permutation. The checker confirms both encodings and reuses the H7 proof for one of them.

For example the path query using a private member of an isolate and two fresh positions has 60,291 hits. On the other graph a private member of a matched pool plus two fresh positions gives exactly the same positive family. A common count alone would not justify this identification.

Run `python -m unittest -v test_seventh` in this repository. A failed attempt to find an exclusion is never a strategy certificate. This approach gives neither cost 22 for the two starting cores nor a general asymptotic result.
