# No seventh pair after six triples with one intersection

**Unreviewed computer-assisted research draft.** Continue
[EDGE_TWO](EDGE_TWO.md) under its earlier hypotheses. Two more
seventh masks fail on misses. Together with [AC_CLOSE](AC_CLOSE.md),
[CD_BRANCH](CD_BRANCH.md) and [TRIPLE_MENU](TRIPLE_MENU.md), this leaves
only **3, 4, A2, A3, C2, AB1** after six positive triples meeting
in exactly one item in total. In particular at least one item must
be fresh and the seventh pool must have size three or four. In the
overlapping core this applies to every surviving six-hit history by
[ISOLATED_FOUR](ISOLATED_FOUR.md). The case with a four-set at
six hits in the disjoint core is outside this statement.

The original six masks are 7,28,224,1792,14336,114688 on (8,26).
A and B meet and C through F are isolated. The two given positives
count as tests one and two. All masks below are local to the
compressed state. H denotes a hit and M a miss.

## AB0, mask 9

A miss leaves two intersecting pairs and four isolated triples
on (8,24), with masks 3,6,56,448,3584,28672. The 44,793 possibilities
have height 16 available. Enumerate all next splits by identical
membership columns, checking children through six levels. Exchange
the two ends of the pair path and permute the four isolated triples.
All 16 survivors fail on the indicated side through eight levels
at height 15.

| Mask | Other masks | Answer |
|---|---|---|
| 32773 | | H |
| 9 | 65,513,4097,12,68,516,4100 | H |
| 98305 | 98308 | H |
| 32776 | 32832,33280,36864 | M |
| 229376 | | M |

## C1, mask 131104

A miss leaves 44,010 possibilities on (8,24). Contract the isolated
positive pair 96 for one test. This leaves 24,084 possibilities on
(7,23), with masks 7,28,224,1792,14336 and height 15. Thus the
following smaller obstruction suffices independently of the original
order of hits.

A seven-level child screen leaves 9,49153,49160,245760. The miss
on 9 and hit on 245760 fail through nine levels at height 14.
The two other hits agree up to exchange of A and B. On 49153 H
the 13,284 possibilities form a path of three triples and three
isolated triples. A seven-level child screen leaves only
196640,196864,198656. These are equivalent by exchanging the isolated
triples. The hit on 196640 fails through nine levels at height 13.

Run [test_edge_ab.js](test_edge_ab.js) and
[test_edge_c1.js](test_edge_c1.js) with Node alongside the
[checker](test_pair_seventh.js). Both compare full child incidences.
The six remaining types are upper bounds on choices, with neither
initial core decided.
