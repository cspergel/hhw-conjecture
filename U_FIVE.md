# The disjoint core reaches five triples, and that state fits

**Unreviewed computer-assisted research draft.** Continue
[SIXTH_MISS](SIXTH_MISS.md) under its prefix hypotheses. In a
height-21 solution for the disjoint core U on (8,26), the first
five positive pools must be disjoint triples. The two initial
positives count as tests one and two. At test six the only
remaining types are a fresh four-set or a triple using one old
item and two fresh items.

The second choice **works** at this state. The 142,155 possible
assignments require exactly 18 more tests. The tree is an
unconditional local upper bound. It says nothing by itself
about the earlier misses.

## Five disjoint triples on 23 items

Use masks 7,56,448,3584,28672 on 26 positions and clear 917504.
There are 74,358 assignments. At height 17 the [previous
check](test_sixth_miss.cpp) leaves just two query types.

* On a hit of 32769 the added pair meets one triple. This
  gives a pair and a triple meeting once, plus four isolated
  triples. These are precisely the 40,905 assignments of the
  [A2 miss](EDGE_MISSES.md) at height 16 up to permutation.
  The checker matches the full incidence columns with the
  three cleared items distinguished as an extra row.
* On a hit of 1146880 there are six disjoint triples and
  41,553 assignments. A nine-level rejection rules out
  height 16.

Thus five disjoint triples on (8,23) need at least 18 tests.
This immediately rules out both a fresh sixth triple after
five disjoint triples and the forced sixth contact after a
four-set among the first five. In the latter case a miss
deletes one member of the four-set and two fresh items,
leaving the same problem.

## Two more sixth exclusions

By [SIX_WIDTHS](SIX_WIDTHS.md) the alternatives after five
disjoint triples are fresh pools of size four or five, or a
single old position with two or three fresh ones. Write A
for the triple containing the old position.

**Four-set meeting A.** On a hit of 229377 there are 98,685
assignments with height 17. Shrink this four-set to a triple
by dropping any of its three private positions. Retain the
shared position. Each restriction gives the one-intersection
family of [EDGE_MISSES](EDGE_MISSES.md) with 86,805 assignments.

The first test of any proposed continuation must still split
each restriction. A constant answer would leave only 16 tests
for more than 65,536 assignments. It must therefore be a fresh
four-set on every restriction. Every old position occurs in at
least one restriction, so only positions outside the entire
original union can be used. Up to permutation the test is
3932160. Its miss leaves 44,955 assignments, its hit 53,730.
Both children fail at height 16 through nine levels.

**Fresh five-set.** On a hit of 1015808 there are 98,010
assignments with height 17. Screening both children through
eight levels leaves ten masks in two classes of five.

* Mask 32769 joins a triple to the five-set by a pair. The
  hit leaves 53,892 assignments and fails through nine levels
  at height 16.
* Mask 3145729 uses one triple position and two fresh items.
  On its hit reorder the positive requirements, putting the
  five-set last. The first six are triples with one intersection.
  A seventh fresh five-set hit is excluded by the hit check in
  [EDGE_TWO](EDGE_TWO.md). Only the hit transfers here.

## Explicit solution after five hits

Test 98305, joining 1 from 7 to 32768 and 65536. This gives
the following two subproblems.

* **Hit, 86,805 assignments.** Use [PAIR_TREE](PAIR_TREE.md)
  with labels permuted. Send 1,2,4 to 4,1,2 and the two fresh
  positions to 8,16. Shift bits 3 through 14 up two places
  and keep bits 17 through 25 fixed, numbering from zero.
* **Miss, 55,350 assignments.** Test 2 in the isolated pair
  2,4 left from 7. Remove one defective. On a hit keep 4 as
  a spare. On a miss 4 is defective, so simulate the spare
  as a known zero. The [new witness](u_30888.txt) on (7,22)
  omits the three cleared positions and 2. It has four positive
  triples 56,448,3584,28672 and distinguishes 30,888 assignments
  in 16 tests.

The witness uses the preorder encoding of PAIR_TREE. The
[replay](test_u_five.py) checks all leaf assignments and
routes every original input by physical answers. Its maximum
length is 18, optimal since the input count exceeds 131,072.
Thus the fresh four-set alternative is unnecessary for deciding
the core.

## Checks

~~~sh
clang++ -O3 -std=c++17 -mpopcnt test_u_five.cpp -o verify_five
./verify_five
python -B -m unittest test_u_five test_pair_tree
~~~

The [C++ checker](test_u_five.cpp) uses assertions and the
explicit fixed-weight search of EDGE_HIT. It checks incidence
transfers, relying on the cited lower bounds. The tree replay
is independent of that search.
