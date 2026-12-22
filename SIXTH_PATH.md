# The sixth miss excludes the last shared seventh query

**Unreviewed computer-assisted research draft.** Under the earlier-row
and contraction hypotheses of [SEVENTH_EDGE](SEVENTH_EDGE.md), on the
all-positive prefix of either (8,26) core, **test seven cannot use any
item belonging to two earlier pools**. Test numbers include the two
given positives. This is a necessary condition for a 21-test continuation.
It does not rule out testing private or fresh positions or settle M(9,27).

## A local path bound

With eight defectives on 24 items let the following five pools be
positive, using zero-based labels:

$$\{0,4\},\quad\{0,1\},\quad\{1,2,5\},\quad\{2,3,6\},\quad\{3,7\}.$$

This family requires at least 18 tests. Suppose 17 suffice. There are
89,369 assignments. A first query must leave between 23,833 and 65,536
assignments on each side. After bounded child checks only two choices
remain up to permuting unused items.

| Query | Miss | Hit | Budget after hit |
|---|---:|---:|---:|
| 4 and one fresh position | 38,137 | 51,232 | 16 |
| Three fresh positions | 36,232 | 53,137 | 16 |

Neither hit admits any next query. The same bounded child check suffices
at all three nodes. This avoids deciding the two miss families.

## Checking completeness

For each node enumerate every subset of its occupied positions as the
occupied part of the query. Append j of the remaining f positions for
each j from zero to f. Only the unused positions are treated as
interchangeable. For each defective support S on the occupied positions
meeting every required pool and missing the occupied query part, add
$\binom{f-j}{8-|S|}$ to the miss count. Stop increasing j when the
hit exceeds capacity. The capacity lower bound is positive in every
row, so both branches are nonempty for all retained queries.

[The tests](test_sixth_path.py) compare these support sums with
inclusion-exclusion for each retained split. On each child try depths
2, 4 and 6 in [the existing checker](test_forest_prefix.py), which
uses the isolated-pair identity. One failing answer eliminates the query.
The support enumeration is independent of the checker's first-query
generator. The deeper recursive exclusions still depend on that checker.

## Application to the cores

The remaining path in SEVENTH_EDGE has masks (49,3,70,140,264) on
the first five vertices and sixth pair 528. On a sixth miss, bits 4
and 9 disappear. Compressing the labels gives exactly (17,3,38,76,136),
the five pools above. There are only 17 tests left. This contradicts
the local bound before the seventh query is chosen. In particular the
two children discussed in [SHARED_SINGLETON](SHARED_SINGLETON.md)
need no individual resolution. This rules out their parent in a feasible
strategy and does not assert either child is intrinsically impossible.

Run python -m unittest -v test_sixth_path test_shared_singleton.
