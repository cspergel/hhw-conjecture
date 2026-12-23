# A fresh four also fails after one pair

**Unreviewed computer-assisted research draft.** Under [NO_SECOND_PAIR](NO_SECOND_PAIR.md)
and the same earlier assumptions, the one-pair graph 0102 now forces
a seventh **triple**. It uses one private item of any old triple and
two fresh items. Only the following two possibilities remain.

| Old triple | Seventh mask | Miss | Hit | Same hit from one edge |
|---|---:|---:|---:|---|
| End | 98308 | 41067 | 50058 | AC0 |
| Isolated | 98368 | 36375 | 54750 | CD0 |

The last column uses [TRIPLE_MENU](TRIPLE_MENU.md). Incidences are
checked in [ONE_SEVENTH](ONE_SEVENTH.md). Thus ruling out both hits
at budget 16 would remove the entire one-pair graph from the
disjoint core and two seventh choices from the overlapping core.

## The four-set hit

As before the six positive masks are (3,13,50,448,3584,28672).
Take a hit on 491520, four fresh items. This leaves 52,380 assignments
with budget 16. For every representative of an eighth split check
capacity and apply the [bounded checker](test_pair_seventh.js)
through six levels on each child at budget 15. There are sixteen
survivors in six classes. Permute the two ends of the path and the
three isolated triples independently.

| Representative | Other representatives | Answer |
|---|---|---|
| 20 | None | Miss |
| 68 | 516,4100,80,528,4112 | Hit |
| 32772 | 32784 | Miss |
| 32832 | 33280,36864 | Hit |
| 1605632 | None | Miss |
| 1572928 | 1573376,1576960 | Miss and contract |

The first five selected answers fail through seven levels. The hit
on 68 is also the last row of NO_SECOND_PAIR, with the two hits
exchanged. For the last row, the miss removes one item from an
isolated triple and two fresh items. The masks on 23 items become
(3,192,13,50,1792,14336,245760).

## The projection

Contract 192, an isolated pair, for one test. This leaves seven
defectives on 22 items with masks (3,13,50,448,3584,61440).
The 12,792 assignments must fit 14 tests. A depth-seven child
screen leaves 196612, 196624 and 200704. The first two are
equivalent under path reversal. These are tests in the projected
problem, not a restriction on the order of the original strategy.

| Query | Miss count | Remaining tests |
|---|---:|---:|
| Private end item and two fresh | 6036 | 13 |
| Four-set item and two fresh | 5994 | 13 |

In each miss family no split survives a depth-seven child screen.
This eliminates the four-set. It also rules out testing a pair
joining two of five disjoint triples beside a disjoint four-set,
by the hit equivalence in ONE_SEVENTH.

Run node test_one_four.js with test_pair_seventh.js alongside it.
[Research checks](test_one_four.js) verify the orbits, contraction,
counts and bounded exclusions. The number of six-hit graphs remains
at most three. No continuation is certified feasible.
