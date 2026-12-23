# The seventh query after two pairs

**Unreviewed computer-assisted research draft.** Assume [PAIR_WIDTHS](PAIR_WIDTHS.md)
and its hypotheses. In either (8,26) core the only remaining two-pair
state has positive masks (3,20,41,194,268,3584) in vertex order and
budget 17. There are 98,618 assignments. Its path is 3-0-2-4-1,
with 5 isolated. The numbers in the path are vertex labels.

**Necessary form.** Test seven takes two fresh items and one private
item of a triple on that path. Up to symmetry the only possibilities
are the following. No feasibility claim is made.

| Mask | Old vertex | Miss assignments | Hit assignments |
|---|---:|---:|---:|
| 12320 | 2 | 42499 | 56119 |
| 12352 | 3 | 41629 | 56989 |
| 12544 | 4 | 44710 | 53908 |

## Coverage audit

Partition the 26 positions by membership in the six pools. Representatives
use initial segments in each class. Independently, enumerate all subsets
of the twelve occupied positions that meet all six pools and have
weight at most eight. For an occupied query part Q and f fresh items,
each such support S disjoint from Q contributes C(14-f,8-|S|) misses.
The only nontrivial occupied symmetries used are the two private bits
in 194 and the three bits in 3584.

There are 41 splits with both answers at most 65,536. The independent
count and recursive generator agree after accounting for mask 264.
Its hit implies 268, leaving 20 isolated. Contracting 20 leaves 33,446
assignments against 32,768 leaves, so the checker already drops this
split at depth zero. The [tests](test_pair_seventh.js) compare actual
query masks and miss counts.

Screen the two children at budget 16 through six further query levels,
using the same isolated-pair reduction as in FOREST_PREFIX. Fifteen
queries survive. Three are in the opening table. The other twelve
are treated below.

## Four immediate reductions

* 4104 uses the bit 8 shared by 41 and 268. This is forbidden by
  [SIXTH_PATH](SIXTH_PATH.md) and [SEVENTH_PAIRS](SEVENTH_PAIRS.md).
* 272 and 4112 both miss to (4,3,25,98,896) on 24 items. Fix the
  forced bit 4 defective. This leaves two triples joined by a pair
  plus a separate triple on (7,23), with 44,933 assignments and
  budget 16. Use the hit on 448 in [THREE_PAIRS](THREE_PAIRS.md).
* 4608 misses to the five path pools and an isolated pair. Contract
  it to leave the path alone on (7,23) with budget 15.

For this last reduction, the path masks (3,20,41,194,268) on (7,23)
have 26,088 assignments. At height 15 only mask 3584 survives a
depth-seven child screen. Its miss leaves the same path on (7,20)
with 12,376 assignments. At height 14 no split survives the same
screen. This also handles the projection in the next table.

## Eight remaining exclusions

Follow the indicated seventh answer and screen the next split at
height 16 by checking each child at height 15 through depth six.
All surviving eighth masks are listed with a sufficient failing
answer. H means hit and M means miss. Use depth seven for those
answers except where indicated. Masks refer to the current labels,
compressed after each answer.

| Seventh mask | Answer | Eighth masks and failing answers |
|---|---|---|
| 96 | H | 768 H, 12544 M |
| 288 | M | 1040 H |
| 320 | M | 1040 M, 1088 M, 1152 M |
| 544 | H | 4104 M, 4112 M |
| 576 | H | 4112 H |
| 768 | H | 4104 M, 96 H, 1056 M, 12320 H, 1088 H and 13312 H at depth eight for the last two |
| 4160 | M | None |
| 28672 | M | 288 M, 320 H, 4160 M, 4608 M by projection |

In the projection the two misses leave 21 positions, the five path
pools and an isolated pair. Contract it to the (7,20) obstruction
above. Run node test_pair_seventh.js. These checks rule out all
seventh pairs and all entirely fresh queries for this graph only.
They do not settle either starting core.
