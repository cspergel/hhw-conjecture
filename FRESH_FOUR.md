# Six positive pools of size at least three have at most one overlap

**Unreviewed research draft.** Conditional on [SEVENTH](SEVENTH.md), its earlier-row assumptions and the bounded checks below. This is a necessary condition on the all-positive branch of the normalized 26-item problem. Neither the full problem nor the early-pair case is settled.

## One more reduction

Suppose either specified two-triple core with eight defectives on 26 items could be completed in 21 tests. Count the specified positives as tests one and two. After six positive answers the remaining height is at most 17. Assume every one of those pools has size at least three.

SEVENTH excludes two separate edges. If two overlaps remain, all six pools must be triples, forming a three-vertex path A-B-C and three isolated vertices D,E,F. Here each edge is a distinct item and the middle pool B has exactly one private member. There are 101,088 assignments. The only seventh queries left by SEVENTH are the four below. The seventh answer can be either sign and leaves at most 16 further tests.

| Query | Miss count | Hit count | Child excluded at height 16 |
|---|---:|---:|---|
| Four fresh items | 43,740 | 57,348 | Hit |
| One private A item and two fresh | 44,388 | 56,700 | Hit |
| Private B item and two fresh | 49,113 | 51,975 | Miss |
| Private B item and one D item | 45,030 | 56,058 | Miss |

The two hits add positive pools. The first is a separate four-set. The second extends the path to four vertices. Both misses through B leave B as the pair of intersection items. In the last row D also becomes an isolated positive pair, so it contracts for a test. Merely counting the two children cannot exclude any row, since both counts fit 65,536 leaves.

## Verification

Run `python -m unittest -v test_fresh_four` with Python 3.10 or later in this repository. The test uses [the previous menu](test_seventh.py) and checks both counts independently via [forward dynamic programming](test_seventh_counts.py). It then calls [the bounded Python checker](test_forest_prefix.py) on just the displayed child of each row with eight query levels available. This is a computer-assisted step. The independent counts verify the splits, not the deeper exclusions.

For clarity, an exclusion at budget b starts from the leaf capacity 2^b. An isolated positive pair contracts for one test, using the earlier isolated-pair lemma. A forced singleton is removed without charge. At an informative query all counts within each current item incidence class suffice by symmetry. Each query needs two children at budget b-1. A single failing child rules it out. The checker returns true only if a lower bound already applies or every representative has a failing child. Running out of query levels alone never gives a positive certificate.

A separate exploratory C++ probe suggested a seven-level exclusion in the first row. Its trace did not replay, and the Python check was inconclusive there at seven levels. No C++ result or claim about the minimum certificate depth enters this draft.

## Consequence for the two cores

The four exclusions leave at most one edge through six hits in this regime. For the overlapping core that edge was present at the start. Tests three through six must therefore each use only fresh items on the all-hit prefix. For the disjoint core one new intersection can still occur. This does not force either core to cost 22. Prefixes containing a pair and the remaining sparse families still need a lower bound.
