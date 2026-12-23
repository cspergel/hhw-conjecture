# Every eighth test must reuse an item

**Follow-up.** [PAIR_TREE](PAIR_TREE.md) verifies a solution using
AC0 after the four-set hit. [SIXTH_MISS](SIXTH_MISS.md) excludes
the overlapping core earlier.

**Unreviewed computer-assisted research draft.** Assume the
[seventh-test reduction](EDGE_MISSES.md) for the one-intersection
triple family. After the forced fresh four-set hits, at most ten
eighth types remain. After a miss the earlier forced pair already
uses an old item. Thus on **either answer**, test eight must touch
one of the seven tested pools, and its width is between two and
four. This concerns only this family on (8,26).

## After a hit

The seven masks are 7,28,224,1792,14336,114688,1966080.
There are 47,250 assignments and 16 tests. As in
[FOUR_MENU](FOUR_MENU.md), A,B are the intersecting triples,
C,D stand for isolates and G for the four-set. Lowercase a
denotes the second private item from A. The digit is the number
of fresh items.

| Width | Remaining types | Masks in order |
|---:|---|---|
| 2 | AG0, AC0, CG0 | 131073, 33, 131104 |
| 3 | AG1, C2, Aa1 | 2228225, 6291488, 2097155 |
| 4 | G3, C3, A3, AB2 | 14811136, 14680096, 14680065, 6291465 |

In particular a pair must join two different groups among the
intersecting component, the isolates and G. No pair joins two
isolates. Every surviving test uses at least one private position.
No surviving type is certified feasible.

## Seven exclusions

Start with the [17-type coverage test](test_fresh_hit.cpp).
For each new exclusion the table specifies the answer to take,
its assignment count and a sufficient rejection depth starting
at the child, with 15 tests left.

| Type | Query | Answer | Assignments | Depth |
|---|---:|---|---:|---:|
| 5 | 65011712 | Miss | 22,140 | 9 |
| Aa0 | 3 | Miss | 23,922 | 9 |
| AB1 | 2097161 | Miss | 23,274 | 9 |
| AaB0 | 11 | Hit | 27,054 | 10 |
| ABG0 | 131081 | Hit | 28,377 | 9 |
| CD0 | 288 | Hit | 28,830 | 9 |
| CG1 | 2228256 | Hit | 29,214 | 9 |

The first miss removes all five unused positions. It gives a
standalone obstruction on (8,21) with the same seven pools.
On the Aa0 miss the shared position 4 is forced defective,
discharging both intersecting triples. This yields another
obstruction on (7,23) with four disjoint triples and a disjoint
four-set. This avoids deciding the larger five-triple and
four-set restriction on the Aa0 hit.

The AaB0 hit matters because AaB0 and Aa1 have equal counts on
both answers. Their misses each force 4 defective, leaving
four isolated triples and the four-set on (7,22). The checker
compares their full reduced keys. Their hits differ by the
singleton count invariant of FOUR_MENU. The AaB0 hit rejection
therefore gives no direct exclusion for Aa1.

## Verification

The [checker](test_fresh_seven.cpp) starts from all weight-eight
assignments satisfying the original six triples, filters on the
seventh hit and takes the indicated eighth answer. The search
and isolated-pair rule are those of [EDGE_HIT](EDGE_HIT.md).
[Independent counts](test_miss_counts.py) use inclusion-exclusion.

~~~sh
clang++ -O3 -std=c++17 -mpopcnt test_fresh_seven.cpp -o verify_seven
./verify_seven
python -B -m unittest test_miss_counts
~~~

Keep assertions enabled. The checks are conditional on the earlier
coverage and reductions. Neither the seven-pool problem nor the
full M(9,27) identity is settled.
