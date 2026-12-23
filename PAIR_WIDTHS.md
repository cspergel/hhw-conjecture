# Exact sizes for both remaining graphs with pairs

**Unreviewed computer-assisted research draft.** Assume the two-core
reductions of [PAIR_ORDERS](PAIR_ORDERS.md), including the earlier-row
bounds and isolated-pair contraction. Count the two given triples as
tests one and two. Through six hits, if there is any pair then every
other pool that is not a pair has size exactly three.

| Graph | Pair vertices | Masks in vertex order | Assignments | Unused items |
|---|---|---|---:|---:|
| 0102 | 0 | 3,13,50,448,3584,28672 | 91125 | 11 |
| 02031424 | 0 and 1 | 3,20,41,194,268,3584 | 98618 | 14 |

These are restrictions on hypothetical solutions. Neither state has
been shown to admit a continuation at height 17.

## One pair

The two neighbors must already exist when the pair is tested.
Indeed through four this is the forest rule, at five it follows from
[FIFTH_NEIGHBOR](FIFTH_NEIGHBOR.md), and at six both edges already
have their other endpoints. All five nonpairs are disjoint.

Suppose one neighbor has size at least four. The pair cannot be third
because the two initial pools are triples. On the miss at test t
retain a triple in this larger neighbor, a pair in the other and a
triple in every remaining old pool. Contract the isolated pair.
On (7,23) we need t-2 disjoint positive triples within 22-t tests.

| t | Triples | Budget | Required |
|---|---:|---:|---:|
| 4 | 2 | 18 | 19 by TRANSFER section 6 |
| 5 | 3 | 17 | 18 by JOINED_HITS |
| 6 | 4 | 16 | 17 by JOINED_HITS |

Thus both neighbors are triples. An isolated pool of width at least
four is ruled out by row A below.

## Two pairs

Only vertex 5 can come sixth, and vertex 1 is fifth. The older
vertices are 0,2,3,4 with pair 0 joining 2 and 3. The remaining
edge is 24. Vertices 2 and 3 must precede 0.

If 2 has width at least four, the given triples have to be 3 and 4.
Thus 2 comes third and 0 fourth. On the fourth miss contract the
isolated remaining pair in 3. Retain a triple in 2 including its
edge with 4. The resulting two intersecting triples on (7,23)
require 19 tests by [TRANSFER](TRANSFER.md) section 6, against 18.

For vertex 5 use row B and for vertex 3 use row C. For vertex 4
use the fifth miss. Pair 1 takes just one item of 4 and one fresh
item. If 4 had at least four items, retain a triple after that miss,
preserving edge 24. Keep triples in 2 and 3 and the pair 0. This
is row D, on 24 items with 18 tests left. In particular this argument
does not require the strategy to choose a particular sixth test on
the fifth miss.

## Local checks

Retain all edges, shrink other nonpairs to triples and retain four
items in the indicated larger pool before the relevant answer.
Surplus items are free. For each row screen all informative splits
up to permutations of identical positions, using capacity followed
by six query levels on the children. For each mask left, the listed
answer has no surviving split under the same screen one test later.

| Row | Masks | Assignments | Masks left and answer |
|---|---|---:|---|
| A | 3,13,50,33216,3584,28672 | 111321 | None |
| B | 3,20,41,194,268,7680 | 119283 | None |
| C | 3,20,41,4290,268,3584 | 111008 | 8208 hit, 57344 miss |
| D | 3,13,50,196 | 184025 | 272 miss, 320 hit |

Rows A to C are on (8,26) at budget 17. Row D lists masks after
the fifth miss, in order 0,2,3,4 up to exchanging the two ends
of the central pair. Here 196 intersects 13 in bit 2.

Run node test_pair_widths.js for the [standalone replay](test_pair_widths.js).
The [three- and four-triple bounds](JOINED_HITS.md) remain separate inputs.

## Overlapping start

The prescribed triples must be 2 and 4 in the two-pair graph,
because theirs is the only edge between nonpairs. Thus the entire
order is forced up to relabeling. After the given triples, take a
fresh triple, a pair joining that new triple to one initial triple,
a pair joining the other initial triple to a fresh item, then a
fresh triple. The only other case in this core is four fresh triples
by [ISOLATED_FOUR](ISOLATED_FOUR.md). The disjoint start still has
four graph types. This argument narrows their widths without
eliminating a whole graph.
