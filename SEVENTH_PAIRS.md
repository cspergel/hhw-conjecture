# Shared items in the seventh query of either core

**Unreviewed computer-assisted research draft.** Assume the earlier-row bounds
and isolated-pair identity of [PAIR_SIX](PAIR_SIX.md) and
[THREE_TRIPLE_CHAIN](THREE_TRIPLE_CHAIN.md). Count the two given positive
triples on (8,26) as tests one and two. On six hits a hypothetical
21-test continuation has 17 tests left. This gives necessary conditions
only and does not settle M(9,27).

## One possible shared item

If query seven takes an item in two old pools, the first five pools must
form the path 0-1-2-3-4 up to relabeling, with pairs at 1 and 4.
The shared item must be edge 23. Pool six must be a pair touching
**0 and a fresh position, 0 and 3, or 2 and 3**. Labels are graph
vertices, not test times.

By THREE_TRIPLE_CHAIN the graph through six is simple with distinct edge
items. The first five form a forest. On a seventh hit fix the queried
shared item defective. Delete its endpoints u,v and keep the induced
four pools on (7,25) with budget 16. Other former edge items remain in
their surviving pools. Throughout, retain all induced edges and complete
each nonpair to size at least three, using the minimum possible size.
This restricts assignments while keeping unused positions available.

* No surviving pairs. Four disjoint triples already fail on (7,24)
  by [SIXTH section 2](SIXTH.md). Otherwise fix another edge, leaving
  two triples on (6,24) costing at least 17 by [FOREST_PREFIX](FOREST_PREFIX.md)
  or, if they meet, by fixing the intersection and using M(5,23) >= 17.
* One surviving pair. If it meets another pool, fix their edge and use
  the preceding two-triple bound. Otherwise contract the pair for one
  test. Three triples on (6,24) exceed budget 15. For disjoint triples
  use THREE_TRIPLE_CHAIN, for a path or edge and isolate use
  [the projection checks](test_sixth.py), and for a triangle there are
  34,636 assignments.
* Two surviving pairs. At least one still has a neighbor. A surviving
  pair from the first four had two neighbors there and deleting both
  would require an old triangle. Otherwise the pairs are fifth and sixth
  and u,v are among the first four. If the fifth is now isolated, edge
  uv contained all its touches and any earlier pair, violating the
  fifth-miss argument in PAIR_SIX. Of 21 nonempty graph types with two
  marked pairs, only the single edge between nonpairs has both pairs
  isolated. The other 20 fail budget 16 in the accompanying tests.
* Three surviving pairs. There can be at most one pair through four,
  so the sixth is a pair and uv joins two nonpairs among the first five.
  In the two-pair rows of PAIR_SIX the only such edge is 23 on the
  stated path.

In the last case, if the sixth touches 4, fix both 01 and the edge from
4 to the sixth after fixing 23. This leaves unrestricted M(5,23).
Vertex 1 has no private position. On a sixth miss the old path remains
on (8,24) with budget 17. Each touched nonpair retains at least two
positions and all its edges. The tests exclude touching none, just 2,
or just 3. Touching 0 and 2 closes a four-cycle on the hit branch.
Its two alternating covers give one skip by [CHOICE](CHOICE.md),
leaving pools 3 and 4 on (6,24). Fix their edge for M(5,23), giving
at least 18 against 17. This leaves exactly the three listed patterns
as exceptions to this argument.

There is a real limitation here. With sixth touches 2 and 3, fixing 23
leaves two isolated pairs and a pair meeting a triple at minimal widths.
After two contractions the last family on (5,23) has 9,424 assignments.
It is the positive child of the first query in the one-triple strategy
of test_sixth. Replaying that child separates every assignment in 14
tests, and counting requires 14. Thus the restricted family costs
exactly 16. This gives no upper strategy for the unrestricted child.

## Two private items with exactly one old pair

Discard constant queries. If query seven takes two private items in
one old pool, that pool cannot itself be the pair. Require the two
items positive as a pair, implying both the hit and the old pool.
Contract them for one test. The remaining five pools on (7,25) with
one marked pair must fit 15 tests. All 58 nonempty graph types fail.
Thus every earlier edge must meet the deleted vertex. In particular
a pair of degree two precludes this query.

Contract the remaining isolated pair for one more test. Four disjoint
nonpairs on (6,24) must fit 14. Widths 3,3,3,5 and 3,3,4,4 both fail,
so all are triples except possibly one four-set. This statement about
two private items assumes exactly one pair through six.

Run python -m unittest -v test_seventh_pairs test_sixth test_pair_six.
[The new tests](test_seventh_pairs.py) enumerate graphs modulo
permutations within width classes and use at most ten further query
levels in [the bounded checker](test_forest_prefix.py).
