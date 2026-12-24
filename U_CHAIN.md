# A forced pair and the two remaining linked triples

**Follow-up.** [The 25-test construction](COUNTEREXAMPLE.md) solves the 39,616-input problem via 163840 and 18.

**Unreviewed computer-assisted research draft.** Under the earlier
reductions through [U_FOUR](U_FOUR.md) and [U_TARGET](U_TARGET.md),
the disjoint core U admits height 21 if and only if **39,616**
assignments admit height 16. The new problem has eight defectives
on 23 positions. Two disjoint triples each meet their own positive
pair in one position. Two other positive triples are isolated.
In the original labeling clear 28672 and require positive masks
7,56,448,3584,32769,65544. The height is tight by counting if
attainable. Six possible first query types remain below.

## Why extending the first pair fails

On the 70,209-input family, U_TARGET leaves only 98304 and 65544
up to symmetry. Take 98304 positive. The two possible next
queries both fail on a miss.

* Missing 131080 shrinks 56 to the isolated pair 48.
  Contracting that pair leaves 10,692 assignments with 14 tests.
  The [checker](test_u_chain.cpp) rejects this state at depth 12.
* Missing 196608 forces 32768 defective, discharging 32769.
  This leaves four disjoint triples on (7,20) with 19,008
  assignments at height 15. A depth-seven screen on each child
  leaves just 262145 up to permutation of the four triples.
  Its hit gives 10,800 assignments at height 14. This is the
  obstruction of [AC_END](AC_END.md). The checker repeats the
  calculation here. Seven levels on each child leave 524296
  (three choices) and 3670016 (one choice). Their misses fail
  at depths 12 and 8 respectively.

Throughout, depths refer to the bounded rejection rule of
[EDGE_HIT](EDGE_HIT.md) with its singleton and isolated-pair
reductions. Exhaustion of a depth limit without rejection leaves
a query open.

## Why the other miss fits

The only possible first query is therefore 65544. A miss clears
8 and 65536 and leaves 30,593 assignments. Test 16 from the
remaining positive pair 48. On a hit remove 16. On a miss
remove the forced defective 32 and rename the known zero 16
to 32. Both branches embed in the same (7,20) problem with
7,32769,448,3584 positive, excluding 28672,65544 and 16.
The [17,524-leaf tree](u_17524.txt) takes at most 15 more tests.
The [independent replay](test_u_chain.py) checks distinct paths
on the whole miss family. Thus only the 65544 hit needs solving.

In the construction of U_FOUR there are three copies of this
decision under distinct prefixes. The already solved part now
accounts for $707617-3\cdot39616=588769$ assignments.

## Screening the 39,616 assignments

The [double component check](test_u_double.cpp) tries nine levels
on each child. Of the 16 surviving representatives within identical
membership columns, exchanging the linked components and exchanging
the isolated triples give these eight classes.

| Mask | Size | Result |
|---:|---:|---|
| 18 | 1 | Miss fails below |
| 66 | 4 | Open |
| 32770 | 2 | Miss fits |
| 65538 | 2 | Hit fails at depth 11 |
| 393218 | 2 | Open |
| 131136 | 2 | Open |
| 163840 | 2 | Miss fits |
| 917504 | 1 | Open |

For 32770 and 163840 a miss forces 1 and discharges 7. The
remaining linked component is 65544 with 56, alongside 448 and
3584. Map 8,16,32,65536 to 1,2,4,32768 respectively, keep the
isolates and match free positions in order. This gives the same
17,524-leaf tree. Each of these two hits has 22,092 assignments
at height 15.

## A feasible hit with an impossible miss

Mask 18 joins private positions of the two linked triples. Its
[20,991-leaf hit tree](u_20991.txt) fits height 15. Its miss
leaves 18,625 assignments at height 15 with positive pairs
5,40,32769,65544 and isolated triples 448,3584. Each of the
two paths of pairs can be reversed independently.

The [cross check](test_u_cross.cpp) screens eight levels on each
child. Among nine representatives, 32772 (size two) fails on
its miss at depth ten, 131076 (size four) fails at depth ten,
and 917504 (size one) at depth nine. Only 131136 (size two)
remains. Its hit attaches a pair to an isolated triple and leaves
10,736 assignments at height 14. Another eight-level screen
leaves the following exhaustive list. A dash allows either
answer in the checker.

| Query | Size | Failing answer | Sufficient depth |
|---:|---:|---|---:|
| 132 | 4 | - | 10 |
| 32772 | 2 | Miss | 9 |
| 262148 | 4 | - | 9 |
| 131200 | 1 | - | 9 |
| 262656 | 1 | Miss | 11 |
| 393216 | 1 | - | 9 |
| 1835008 | 1 | Miss | 11 |

This excludes 18. None of the six remaining classes is
certified on both answers. Neither the core decision nor
M(9,27) is settled by this reduction.

## Reproduction

Keep assertions enabled. The Python replay uses physical OR tests
and enumerates the assignments independently of the C++ search.

~~~sh
clang++ -O3 -std=c++17 -mpopcnt test_u_chain.cpp -o verify_chain
./verify_chain
clang++ -O3 -std=c++17 -mpopcnt test_u_double.cpp -o verify_double
./verify_double
clang++ -O3 -std=c++17 -mpopcnt test_u_cross.cpp -o verify_cross
./verify_cross
python -B -m unittest test_u_chain test_u_four
~~~
