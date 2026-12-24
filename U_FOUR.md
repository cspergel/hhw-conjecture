# One residual family for the disjoint core

**Unreviewed computer-assisted research draft.** Assume the
prefix results through [U_FIVE](U_FIVE.md). Write U for the two
disjoint positive triples on (8,26) in [TRANSFER section 6](TRANSFER.md).

**Equivalence.** U can be solved in 21 further tests if and only
if the following family can be solved in 17 tests. There are
eight defectives on 23 items, four disjoint positive triples,
and a positive pair meeting exactly one triple in one item.
There are **70,209 assignments**. For physical labels use
7,56,448,3584 and 32769 positive, with 28672 cleared.

Together with the conditional exclusion of V in
[SIXTH_MISS](SIXTH_MISS.md), this reduces the remaining finite
core question to the indicated height decision. No claim of
feasibility or impossibility is made here. [U_TARGET](U_TARGET.md)
restricts the first query to two pair types.

## Necessity

Count the two given positive triples as tests one and two.
By U_FIVE the all-hit path starts with five disjoint triples.
Take the fifth miss. With 18 tests left, the positive masks
are 7,56,448,3584 with 28672 cleared and 120,447 assignments.

The [checker](test_u_four.cpp) uses the explicit search of
[EDGE_HIT](EDGE_HIT.md). After nine levels on each child
the survivors up to permutations of the triples are as follows.
Sizes count representatives within identical membership columns.

| Sixth mask | Size | Disposition |
|---:|---:|---|
| 9 | 6 | Hit below |
| 32769 | 4 | Forced type |
| 98305 | 4 | Hit by SIXTH_MISS |
| 98304 | 1 | Miss below |
| 229376 | 1 | Hit by U_FIVE |

The 98305 hit is five triples with one intersection on 23
items, with 84,492 assignments. The 229376 hit gives five
disjoint triples on 23 items with 74,358 assignments. The
incidence comparisons include the cleared positions.

A miss of 98304 leaves four disjoint triples on 21 items,
65,097 assignments at height 17. Screening both children
through eight levels leaves only 131073 and its three isolate
exchanges. A nine-level rejection of a child excludes this type.

A hit of 9 joins two triples by a pair. Among 81,827
assignments at height 17, the same eight-level screen leaves
only 32770,32784,32832,33280. Exchange the joined triples
and exchange the two isolated triples independently.

* On 32770 or 32784 use the miss. There are 38,620 assignments
  at height 16, rejected through nine levels.
* On 32832 or 33280 use the hit. There are 46,958 assignments
  at height 16, rejected through ten levels.

This forces 32769 up to symmetry. Its hit is precisely the
stated family.

## Sufficiency

Suppose the 17-test continuation is supplied. Start U with
7,56 positive. Test 448,3584,28672 in that order, stopping
after two misses if they come first. All cases below fit the
original budget of 21 further tests.

1. Two immediate misses leave eight defectives on 20 items.
   Test 19 individually and infer the last bit.
2. Three hits leave the 142,155 assignments solved in 18
   tests by U_FIVE.
3. Two hits and one miss leave four disjoint triples on 23
   positions. Exchange entire blocks to put the missed triple
   at 28672. Test 32769. On a hit use the assumed continuation.
   On a miss 7 shrinks to the isolated positive pair 2,4.
   Test 2 and use [the 29,142-leaf tree](u_29142.txt) in
   16 tests. This tree requires seven defectives and positives
   56,448,3584. Its universe omits 28672,32769 and 2.
4. One hit and two misses after three tests leave three disjoint
   triples on 20 positions. Put the hit at 448. Test 98304.
   Its miss leaves 18 items, solved by 17 individual tests.
   On a hit test 32768 and use [the 21,096-leaf tree](u_21096.txt)
   in 16 tests. This tree requires seven defectives and positives
   7,56,448. Its universe omits 3584,28672 and 32768.

For both positive pairs the singleton hit removes that defective
and leaves the partner free. A singleton miss removes the other
defective and uses a known zero in the partner slot. Omit this
zero from subsequent tests. These trees use the preorder encoding
of [PAIR_TREE](PAIR_TREE.md).

## Replay and scope

The [independent replay](test_u_four.py) enumerates all 707,617
initial assignments. It verifies 496,990 completed paths and
three distinct prefixes leading to exactly the same set of
70,209 remaining assignments after relabeling. It checks the
height budget at each prefix and every leaf of each new tree.
The three copies account for the other 210,627 inputs. The
sufficiency construction is independent of the prior lower bounds.

~~~sh
clang++ -O3 -std=c++17 -mpopcnt test_u_four.cpp -o verify_four
./verify_four
python -B -m unittest test_u_four test_u_five test_pair_tree
~~~

Compile with assertions enabled. The necessary direction relies
on the cited reductions and the stated computer-assisted checks.
