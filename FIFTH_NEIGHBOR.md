# If the first pair comes fifth, it must meet two older pools

**Unreviewed computer-assisted research draft.** Work in either (8,26)
core under [PAIR_SIX](PAIR_SIX.md) and its earlier hypotheses. Count
the two given triples as the first two hits. This argument concerns
the first pair only. A second pair at test five needs separate treatment.

A fresh first pair at test five is excluded by the marked-edge argument
and [FOUR_TRIPLE_BOUND](FOUR_TRIPLE_BOUND.md). If it touches just one
older pool, that pool must be isolated among the first four. Otherwise
its incident edge covers all marks on the fifth miss. The miss shortens
this pool. Retain a pair in it and triples in the other three pools,
preserving every old edge. Contract the isolated pair at cost one.
This gives seven defectives in 23 items and budget 17. The three
remaining triples form a forest. All three possible forests fail.

## Local proof

For the edgeless case use [JOINED_HITS](JOINED_HITS.md). For one edge
use masks (7,25,224), and for a path use (13,19,98). Screen every
first split by capacity and apply the earlier bounded checker to
both children through seven levels. Here are all surviving masks
and a sufficient answer to defeat each. H means hit and M means miss.

| Forest | Masks and answers |
|---|---|
| Edge and isolate | 10 H, 34 H, 40 H, 258 M, 264 M, 288 M, 800 H, 1792 H |
| Path | 132 M, 144 M, 160 M |

The [research tests](test_fifth_neighbor.py) compare full incidence
signatures to reuse 34 for 40, 258 for 264 and 132 for 160. The hit
on 1792 is the hit on 1537 of [THREE_DISJOINT](THREE_DISJOINT.md).
The path miss on 144 leaves the same family as the miss on 192 in
[THREE_PAIRS](THREE_PAIRS.md), at budget 16 on 21 items.

The miss on 288 leaves an isolated pair. Contract to (6,20) with
two intersecting triples and budget 15. Of 19,013 assignments, at most
16,384 can go each way. After depth seven only masks 10,34,40,224
remain. Their respective H,M,M,H children fail through depth eight.

For the other rows screen the next split through depth six, then
exclude one answer through seven or eight levels as recorded in the
tests. The triangle created by 10 H needs one extra step in this
calculation. After 1792 M, only 260,272,288 survive the depth-seven
screen and each hit fails through eight levels. All masks use the
checker's current compressed labels. Run python -m unittest -v
test_fifth_neighbor test_three_pairs test_three_disjoint test_joined_hits.
The local checks do not require the full conjecture.
