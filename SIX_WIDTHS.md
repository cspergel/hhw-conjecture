# Six pool-size patterns and the next fresh query

Unreviewed research draft. Conditional on [FRESH_FOUR](FRESH_FOUR.md) and the earlier rows used there. Work on the all-positive branch of either normalized (8,26) core. Count its two given triples as the first two tests. Assume each of the six positive pools has at least three items. We do not assume the seventh answer is positive.

**Result.** At most one of the six pools can be larger than a triple. That pool has size at most five in the disjoint case, or at most four if two pools intersect. There are at least six untouched positions. In the overlapping starting core, tests three through six are fresh, at most one of them is a four-set, and at least eight positions are untouched. If the four-set occurs in this core, test seven must use an earlier position.

## 1. The size restrictions

After six hits there are 17 tests left. By FRESH_FOUR there is at most one intersection, consisting of a single item. For specified sizes preserve the common position if present and restrict any remaining excess positions out of the positive requirements. An assignment hitting the smaller pools hits all the original ones. All 26 items remain in the universe. This restriction is applied to the continuation after the hits, so does not require a new strategy for prior misses.

The table lists minimal configurations to exclude. All unlisted pools are triples. An endpoint is one of the two intersecting pools. All pools are isolated in the disjoint case.

| Intersection | Enlarged positions in the list of pools | Candidates | Query levels checked |
|---|---|---:|---:|
| None | One six-set | 109,350 | 6 |
| None | Two four-sets | 104,436 | 7 |
| One | Endpoint of size five | 108,702 | 7 |
| One | Isolate of size five | 122,985 | 5 |
| One | Both endpoints of size four | 115,128 | 6 |
| One | Endpoint and isolate of size four | 121,365 | 5 |
| One | Two isolates of size four | 130,956 | 1 |

Each family fails at height 17 in [test_six_widths.py](test_six_widths.py). The bounded exclusions use the existing [Python procedure](test_forest_prefix.py). A separate product check counts the candidates by multiplying the positive-pool factors (1+x)^s - 1 and the free factor (1+x)^f, taking degree eight. When two pools intersect, first split on their common bit. A one makes the remaining members of both pools free and leaves degree seven. A zero removes the common item and leaves both reduced pools positive at degree eight.

## 2. Fresh seventh queries

A wholly fresh query has interchangeable items. As its size increases the positive child grows by inclusion and its negative child shrinks. Thus a failing miss excludes all smaller widths and a failing hit excludes all larger widths. Each child has budget 16.

| Six-hit family | Candidates | Failing miss width | Failing hit width | Remaining fresh widths |
|---|---:|---:|---:|---|
| Disjoint triples | 67,797 | 2 | 8 | 3 through 7 |
| Disjoint with a four-set | 84,240 | 3 | 6 | 4 or 5 |
| Disjoint with a five-set | 98,010 | 3 | 5 | 4 |
| One intersection, triples | 86,805 | 2 | 6 | 3 through 5 |
| One intersection, four-set at endpoint | 98,685 | 3 | 5 | 4 |
| One intersection, isolated four-set | 106,731 | 3 | 4 | None |

Each boundary is checked in at most five query levels. For example, with an isolated four-set and one intersection, a fresh triple miss leaves 59,481 candidates on 23 items. A fresh four-set hit has 59,292 candidates on 26 items. Both fit 65,536 leaves by count alone, but the former fails in four levels and the latter in five.

A return to a previous item here has additional restrictions. By SEVENTH section 2, it cannot use a shared item or two private items from one pool. The enlarged endpoint row can occur in the initially disjoint core only, since the initially overlapping triples already use the only permitted intersection.

Run `python -m unittest -v test_six_widths`. The remaining widths are necessary conditions, not upper strategies. Earlier pairs, later returns and the sparse fresh branches remain open.
