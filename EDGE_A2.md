# The eighth test after A2

**Follow-up.** [EDGE_MISSES](EDGE_MISSES.md) rules out the A2
miss. This hit analysis is no longer needed to exclude A2.

**Unreviewed computer-assisted research draft.** Continue
[EDGE_C2](EDGE_C2.md) on the one-intersection triple family.
Take a hit on 393217, a private item of 7 and two fresh items.
The path 28,7,393217 and isolates 224,1792,14336,114688 leave
45,900 assignments on (8,26) at height 16.

## Necessary menu

Write M for the private item of the middle triple, E for a
private item of an end and C for an item of an isolate. Repeated
letters refer to different pools. The digit counts fresh items.
Up to reversing the path and permuting isolates, the following
14 types are an upper list.

| Type | Representative | Class size |
|---|---:|---:|
| ME1 | 524298 | 2 |
| ME2 | 1572874 | 2 |
| MC0 | 34 | 4 |
| MC1 | 524322 | 4 |
| M3 | 3670018 | 1 |
| M4 | 7864322 | 1 |
| EC0 | 40 | 8 |
| EE0 | 131080 | 1 |
| E2 | 1572872 | 2 |
| E3 | 3670024 | 2 |
| CC0 | 288 | 6 |
| C2 | 1572896 | 4 |
| C3 | 3670048 | 4 |
| 5 | 16252928 | 1 |

Here C2 is an **eighth** test after A2. The seventh C2
obstruction has a different input family. In particular any
wholly fresh eighth test here must take five items, exactly as
in the [fresh four-set branch](FOUR_MENU.md).

## Coverage and exclusions

The [checker](test_edge_a2.cpp) starts from all assignments,
using the [EDGE_HIT](EDGE_HIT.md) rules. Screening each child
through seven levels leaves 58 query representatives after
permutations within identical item columns. The path reversal
and isolate exchanges partition them into the 42 representatives
above and the 16 below. The final column gives sufficient depth
from a child.

| Type | Representative | Class size | Rejection |
|---|---:|---:|---|
| Shared singleton | 1 | 2 | 8 on hit |
| 4 | 7864320 | 1 | 8 on miss |
| EE1 | 655368 | 1 | 8 |
| EC1 | 524328 | 8 | 9 |
| C1 | 524320 | 4 | 9 |

A hit on 1 discharges two path vertices. The five triples left
are disjoint, with 25,920 assignments on (7,25) at height 15.
This recovers the shared-item obstruction of [TRIPLE_MENU](TRIPLE_MENU.md).

A miss on four fresh items leaves the path and four isolates on
22 items at height 15, with 24,678 assignments. This is also the
7471104 miss in [EDGE_A3](EDGE_A3.md). In that labeling the
end 917505 loses 131072, leaving a triple, and three unused
items disappear. Both obstructions are recomputed directly.

The class checker verifies permutations using complete membership
columns. Zero in the test's depth field means no further exclusion
is claimed. None of the listed candidates is proved feasible.

~~~sh
clang++ -O3 -std=c++17 -mpopcnt test_edge_a2.cpp -o verify_a2
./verify_a2
~~~
