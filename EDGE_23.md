# A 23-item obstruction rules out a fresh seventh triple

**Unreviewed computer-assisted research draft.** Continue
[EDGE_NO_PAIR](EDGE_NO_PAIR.md) under its earlier hypotheses.
When six triples meet in exactly one item in total, the seventh
list is now at most **4, A2, A3, C2, AB1** in the notation of
[TRIPLE_MENU](TRIPLE_MENU.md). The only entirely fresh choice
left in this list is a four-set.

## Local claim

On 23 items with eight defectives, require six specified triples
positive, two sharing one item and all other intersections empty.
At least 17 additional tests are necessary under the isolated-pair
contraction used by the [checker](test_pair_seventh.js).

Use masks 7,28,224,1792,14336,114688. There are 49,221 assignments.
At height 16 the first split needs at least 16,453 and at most
32,768 misses. Enumerate by counts in identical membership columns.
Apply the capacity and contraction tests with five levels of
lookahead on each child at height 15. Only mask 9 survives. It
takes one private member from each of the two intersecting triples.

On a hit those two triples and the new pair form a triangle with
three distinct intersection items. There are 26,460 assignments.
At height 15 no split survives checking both children at height 14
through six levels. This suffices regardless of the miss on 9.
The [test](test_edge_23.js) checks both complete lists with no
restriction on later shared contacts. Run with Node alongside the
checker.

## Transfer and limits

Count the two given positives as tests one and two. A seventh
miss has budget 16. Testing three fresh items and missing leaves
exactly the 23-item obstruction, so no such seventh query works.

More generally the same argument excludes any seventh query
whose miss leaves at least 23 positions and six positive pools
containing the specified triple pattern on those positions.
Choose the six triples, keep their 17 occupied positions and six
others, and declare all remaining positions good. Every assignment
in the smaller problem satisfies the larger restrictions. Tests
of the larger tree can be simulated by discarding the fixed goods.

In particular this covers six pools of size at least three with
only one intersection of size one, even if a pool is larger.
Keep the common item and two private members of each incident
pool. A seventh query of width at most three avoiding the common
item must therefore shrink some pool below three on a miss.
For example, where a four-set is present, taking one private
member of that four-set and two fresh items fails as well.

This argument uses a miss. It does not exclude the corresponding
seven-hit state obtained by reordering queries. It does not handle
six disjoint pools or decide either initial core.
