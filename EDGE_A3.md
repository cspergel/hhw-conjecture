# Excluding a four-set at the end of a three-pool path

**Unreviewed computer-assisted research draft.** Continue
[EDGE_23](EDGE_23.md) with the same hypotheses. On six positive
triples with exactly one intersection, test seven cannot take one
private item from an intersecting triple and three fresh items.
The list is now at most **4, A2, C2, AB1**. Thus any seventh
four-set in this family must be entirely fresh. This four-choice list
does not apply to six disjoint triples or six pools with a four-set.

## The hit obstruction

Use masks 7,28,224,1792,14336,114688 on (8,26), and take the
hit on 917505 (A3). This leaves 54,027 assignments and 16 tests.
The path 28,7,917505 has a four-set at one end. The other four
triples are interchangeable. Since only the hit is used, the same
seven-pool state is excluded regardless of the order of its hits.

Enumerate eighth splits up to identical membership columns. Screen
each child through five levels at height 15 using the
[checker](test_pair_seventh.js). These are all 22 survivors.
M denotes miss and H hit. Direct rows fail at depth seven.

| Mask | Equivalent masks | Answer | Reason |
|---|---|---|---|
| 1048586 | | M | Direct |
| 1179650 | | M | Direct |
| 7340034 | | M | Direct |
| 40 | 264,2056,16392 | H | Direct |
| 131080 | | M | Direct |
| 393216 | | H | Direct |
| 34 | 258,2050,16386 | H | Reorder |
| 131104 | 131328,133120,147456 | M | Contract |
| 7471104 | | M | Four ninth masks |
| 3145760 | 3145984,3147776,3162112 | M | Nine ninth masks |

The hit on 34 produces a central triple joined to a four-set,
a triple and a pair, with another triple attached to the pair.
The three remaining triples are isolated. These are exactly the
28,242 assignments of the four-item hit in
[AC_TRIPLE_ONLY](AC_TRIPLE_ONLY.md) up to permutation, at the
same height 15. The test checks the entire incidence structure.

On 131104 M contract the isolated positive pair for one test.
The masks on (7,23) are 7,28,224,1792,14336,49153 at height 14.
This is the 13,284-assignment path obstruction in the C1 proof
of [EDGE_NO_PAIR](EDGE_NO_PAIR.md).

## Two ninth-query checks

Use six child levels for each split below and eight levels on
the selected answer. Labels are local after compression.

* On 7471104 M the four-set becomes a triple and the state has
  24,678 possibilities on (8,22) at height 15. The only ninth
  masks are 34,258,2050,16386. They are equivalent on M, which
  fails at height 14.
* On 3145760 M contract the isolated positive pair. The state
  on (7,22) has masks 7,28,224,1792,14336,114689 and 13,419
  possibilities at height 14. The nine masks are 34,258,2050
  (H), 16392 (M), 393224 (M), 16416,16640,18432 (H), and
  1966080 (H). Each parenthesized answer applies to the whole
  preceding group and fails at height 13.

## Two further histories

The same hit also excludes a seventh triple in either of these
situations, whenever the indicated six-pool state is under study.

* A four-set already intersects one triple, with four isolated
  triples. Extend the intersecting triple by one private member
  and two fresh items.
* A four-set and five triples are disjoint. Take one member of
  the four-set, one of a triple and one fresh item.

In both cases the three-pool path and four isolated triples above
are exactly recovered. This uses no converse inference from a miss.

Run [test_edge_a3.js](test_edge_a3.js) with Node. For the two
reused states see [test_ac_quad.js](test_ac_quad.js) and
[test_edge_c1.js](test_edge_c1.js). The four remaining choices
are necessary conditions only. Both starting cores remain open.
