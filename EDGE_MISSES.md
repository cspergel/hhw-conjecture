# A fresh four-set is forced at test seven

**Follow-ups.** [FRESH_SEVEN](FRESH_SEVEN.md) reduces the
four-set hit list to ten candidates. [PAIR_TREE](PAIR_TREE.md)
verifies a height-17 solution for this six-hit family.

**Unreviewed computer-assisted research draft.** Under the earlier
reductions in [EDGE_C2](EDGE_C2.md), consider six positive triples
on (8,26) with a single intersection and 17 tests left. The A2
query fails on its **miss**, regardless of its hit strategy.
Consequently the only remaining seventh type is a fresh four-set.
On its miss the eighth test must be a pair consisting of a member
of an isolated triple and a fresh position.

The result is local to this six-pool family. It gives no strategy
and does not settle M(9,27).

## The A2 miss

Start with 7,28,224,1792,14336,114688. A miss on 393217
clears 1 and two fresh positions. This leaves 40,905 assignments
on (8,23) with 16 tests. The positive pair 6 still meets 28,
so it cannot be contracted as an isolated pair.

The [checker](test_edge_misses.cpp) uses [EDGE_HIT](EDGE_HIT.md)
and its [explicit assignment search](edge_search.hpp). At each
state below enumerate all informative queries up to identical
membership columns and screen both children through eight levels.
The tables partition the remaining masks by permutations of the
isolates and, where indicated, exchanges within the other component.
The final column gives a sufficient depth from a child. One failing
answer suffices. All masks keep their original bit positions.

| Eighth mask | Class size | Rejection |
|---:|---:|---|
| 288 | 6 | 9 |
| 3670016 | 1 | 9 |
| 40 | 4 | 10 |
| 10 | 1 | 11 |
| 524320 | 4 | 11 |
| 524290 | 1 | 12 |
| 1572872 | 1 | Hit below |

Mask 1572872 extends the triple end by one private item and two
fresh items. Its hit leaves 23,436 assignments at height 15.
The only surviving ninth mask is **6815744**. It extends the path
again by taking 524288 from the new triple and two fresh items.

On the ninth **miss**, however, the new triple shrinks to a pair.
There are 10,368 assignments on (8,20) at height 14. The path
6,28,1048584 now has interchangeable ends. Its middle triple has
one private position, 16. The remaining four triples are isolated.

| Tenth mask | Class size | Rejection |
|---:|---:|---:|
| 48 | 4 | 10 |
| 8388640 | 4 | 9 |

Each test takes a position of an isolate and either the middle
private position or a fresh item. Both fail. This rules out the
ninth test, the eighth extension and finally A2. In particular
none of the [A2 hit continuations](EDGE_A2.md) need to be solved
for this reduction.

## The fresh four-set miss

Clear 1966080 instead. The six original triples remain on (8,22)
with 39,555 assignments and 16 tests. Exchange the intersecting
triples and permute the four isolates.

| Eighth mask | Class size | Rejection |
|---:|---:|---|
| 9 | 1 | 11 |
| 33 | 8 | 9 |
| 2097153 | 2 | 9 |
| 14680064 | 1 | 9 |
| 2097184 | 4 | Open |

The remaining pair consists of 32 from 224 and fresh 2097152.
Its miss leaves an isolated positive pair 64,128. Use the
[isolated pair reduction](DRAFT.md) to spend one test and fix
64 defective. This leaves 10,260 assignments on (7,19) at
height 14. Only 384,2176,16512 survive the same screen.
They pair a member of an isolate with a free item, represented
by the spare 128. This necessity is for the **contracted** problem.
It does not prescribe the next physical test in the original tree.

The pair hit and the [four-set hit](FOUR_MENU.md) are separate
questions. A necessary choice on a miss cannot be transferred
to a hit just by reordering the pools.

## The fresh four-set hit

On the other answer there are 47,250 assignments at height 16.
The [hit checker](test_fresh_hit.cpp) applies the same eight-level
child screen, with independent permutations of the isolates and
exchange of the two intersecting triples. The 47 representatives
reduce to 17 types in the notation of [FOUR_MENU](FOUR_MENU.md).
A,B denote the intersecting triples, C,D isolates and G the
fresh four-set. A lowercase a adds a second private item from A.
The digit counts fresh items.

| Types | Masks in order | Class sizes |
|---|---|---|
| 5, G3 | 65011712, 14811136 | 1, 1 |
| C2, C3, CG0, CG1, CD0 | 6291488, 14680096, 131104, 2228256, 288 | 4, 4, 4, 4, 6 |
| A3, AG0, AG1, AC0 | 14680065, 131073, 2228225, 33 | 2, 2, 2, 8 |
| AB1, AB2, ABG0 | 2097161, 6291465, 131081 | 1, 1, 1 |
| Aa0, Aa1, AaB0 | 3, 2097155, 11 | 2, 2, 2 |

Thus G2, G4, A4, AG2, AC1, AB0 and ABC0 drop out of the
earlier 24-type list. No surviving type is certified feasible.

## Replay

~~~sh
clang++ -O3 -mpopcnt -std=c++17 test_edge_misses.cpp -o verify_misses
./verify_misses
clang++ -O3 -mpopcnt -std=c++17 test_fresh_hit.cpp -o verify_fresh
./verify_fresh
python -B -m unittest test_miss_counts
~~~

The [independent count test](test_miss_counts.py) uses inclusion-exclusion
and checks the fresh hit labels and capacities.
Keep assertions enabled. The [orbit checker](edge_orbits.hpp)
matches complete membership columns after row permutations.
The zero column maps to itself in increasing order, so even
cleared positions are fixed. A zero rejection depth in the input
table means the state is followed separately or left open.
