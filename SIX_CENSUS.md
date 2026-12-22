# How many six-pool shapes are left?

**Unreviewed computer-assisted research draft.** Assume the earlier-row,
forest and contraction hypotheses of [PAIR_SIX](PAIR_SIX.md),
[THREE_TRIPLE_CHAIN](THREE_TRIPLE_CHAIN.md) and [SIXTH_PATH](SIXTH_PATH.md).
Consider six hits in either (8,26) core, including the two given triples.

## What the count means

Use a vertex per pool, an edge per shared position and mark exactly
the pools of size two. Identify graphs by permutations preserving marks.
Forget order, original core, labels of items and exact sizes above two.
By THREE_TRIPLE_CHAIN this is a simple graph with distinct edge items.
A marked vertex has degree at most two. Larger pools can have higher
degree. These are coarse types of intermediate states. Each can include
many query choices and decision trees, or none feasible.

## Generation

Enumerate forests on five time-labelled vertices. Impose the specified
overlap or disjointness of the first two. Through four hits allow at most
one pair. It must have two neighbors at birth. A fifth pair must touch
an older pool by [FOUR_TRIPLE_BOUND](FOUR_TRIPLE_BOUND.md) and PAIR_SIX.
No old edge can contain both all its touches and any earlier pair,
by the fifth-miss restriction. Quotient by relabeling the five vertices
only after these tests.

Join vertex six to a subset of the earlier vertices, avoiding saturated
pairs. If it is a pair allow at most two neighbors. Retain all origins
of each six-vertex graph until the miss checks have been applied.
The groups with no pairs are handled separately.

## Exclusions

* Two distinct perfect matchings give two covers of size three.
  [CHOICE](CHOICE.md) gives at least 1+M(5,23) >= 18 against budget 17.
* A cycle of length three, four or five containing every pair leaves
  only nonpairs outside. The edge positions of the cycle never occur
  outside it. Apply [SIXTH section 3](SIXTH.md) on those positions.
  For a triangle use two skips and the three-triple bounds of
  THREE_TRIPLE_CHAIN and SIXTH. The other three vertices form a forest
  because every cycle uses the sixth vertex. For four use one skip
  and two triples. For five use the one-skip path restriction with
  the outside triple. Width two on the cycle is sufficient in each proof.
* For each hit shrink every nonpair to the larger of three and its
  degree, keeping all edges. For a sixth pair also check the miss on
  (8,24), retaining each old edge and shortening touched minimum widths
  by one without dropping below degree. A touched old pair leaves one
  position. Apply SIXTH_PATH to the matching five-vertex path shape.
  No miss requirement is imposed for a sixth nonpair. Remove a shape
  by misses only if every possible origin fails.
* The remaining checks use [the bounded checker](test_forest_prefix.py)
  with budget 17 on both sides. A failing restricted child excludes
  the full child by inclusion. Shrinking pools does not delete surplus
  positions from the universe.

Without pairs, [ISOLATED_FOUR](ISOLATED_FOUR.md) and
[SIX_WIDTHS](SIX_WIDTHS.md) leave just the empty graph and one edge,
only the latter for an overlapping start. In that start all six are
triples. [TRIPLE_MENU](TRIPLE_MENU.md) and [NO_FIVE](NO_FIVE.md)
leave eleven seventh-query types for that particular state.

## Results

At most **70** shapes survive this sieve across both cores. This is
an upper bound under the stated assumptions, not a count of solutions.

| Pairs | Disjoint start | Overlapping start | Union |
|---:|---:|---:|---:|
| 0 | 2 | 1 | 2 |
| 1 | 19 | 16 | 19 |
| 2 | 38 | 28 | 38 |
| 3 | 11 | 4 | 11 |
| Total | 70 | 49 | 70 |

For graphs with pairs the initial union has 220 shapes. After the
structural restrictions and depth-zero checks 116 remain. Depth four
on both answers leaves 90. Depth six on hits and seven on misses
leaves 68. Count a graph only once if several orders lead to it.
Inclusion of the overlapping list in the disjoint list does not imply
that the two starting problems are equivalent.

## Full marked list

Vertices are 0 through 5. The first r are marked for r pairs.
Each consecutive two digits encode one edge, so 0102 means edges
01 and 02. Isolates are implicit. A plus in the test output means the
shape is also on the overlapping list.

| Pairs | Starts | Count | Edge codes |
|---:|---|---:|---|
| 1 | Both | 16 | `010213`, `01021314`, `01021324`, `010234`, `0112`, `011223`, `01122334`, `01122345`, `011234`, `01123435`, `0123`, `012324`, `01232425`, `01232434`, `01232435`, `012345` |
| 1 | Disjoint only | 3 | `01`, `0102`, `01122324` |
| 2 | Both | 28 | `01021324`, `01021345`, `010234`, `01023435`, `0203121423`, `0203121425`, `0203121435`, `02031234`, `0203123435`, `0203123445`, `02031245`, `0203141523`, `02031423`, `0203142325`, `02031424`, `0203142425`, `020314242545`, `0203142435`, `020314243545`, `0203142445`, `02031425`, `02031445`, `021234`, `02123435`, `021324`, `02132425`, `02132445`, `021345` |
| 2 | Disjoint only | 10 | `0102`, `010213`, `02`, `020312`, `02031214`, `020314`, `02031415`, `0203142545`, `0212`, `0213` |
| 3 | Both | 4 | `010313242534`, `0103242534`, `030413152434`, `030413152445` |
| 3 | Disjoint only | 7 | `0103132425`, `0103142325`, `01032425`, `0304131524`, `03041325`, `030415`, `03041525` |

Run python -m unittest -v test_six_census for the local checks and
python test_six_census.py for the full depth sweep and printed list.
[Research tests](test_six_census.py) use no full decision-tree search.
