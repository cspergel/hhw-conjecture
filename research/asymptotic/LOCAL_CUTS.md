# A local replacement for clearing an entire link tree

Unreviewed AI-assisted research draft. This removes the large
deletion step of [Forest clocks](FOREST_CLOCKS.md). The price
is that a surviving port may change its physical name. We
recover a matching of actual queries without asserting that
all returns happen after the cut. The asymptotic conjecture
remains open.

## 1. Result in the original tree

For all sufficiently large S, suppose a tree at d defectives
and 2d goods has height at most 3d-S. On some input there are
at least 5S/6 pairs of test indices (i,j) with the following
properties.

* All indices across the pairs are distinct and i<j.
* Both answers are positive. For each pair one can select
  three labels in test i with at least one defective. Test j
  takes exactly one of these labels and at least one outside
  label.
* No intervening miss touches the selected triple.

These are assertions about actual pools before simplification.
The triples for different pairs need not be disjoint, and j
need not be their first contact. There is no requirement of
exactly one defective per selected triple. Compare [Disjoint
returns](DISJOINT_RETURNS.md) for a different guarantee.

The proof bounds each move by **two deleted triple rows and
at most three charged links**, regardless of the sizes of
the trees. In particular if the charge stop occurs, at least
5S/6 distinct queries carry a charge. We do not bound the
frequency of those queries from above.

## 2. A path version of pendant projection

In the notation of [Pendant](PENDANT.md), S here temporarily
denotes a family of fixed-weight words W with at least one good
in each. Add label x to the old ground, distinguishing old y.
The larger family contains all one-defective extensions of W
meeting xy, for every W in S. Given a tree of height H on
that family we construct a tree on S of height at most H-1.

Follow all tests avoiding x,y normally until the first touch.
If x is queried use W+x and skip that hit. If only y is
queried of the two, exchange the names x and y in W+x.
This is a legal extension: if y was absent it is W+y, and
otherwise W+x. Again skip the hit. From now on the touched
member is fixed defective, and the other represents the old
bit y. Skip further tests containing the fixed defective.
On paths without a touch use W+x. Stop the simulation as soon
as the old word is determined, keeping internal forced tests
unless skipped by the rules just given.

To verify the height, only a simulated path of length H
without a touch needs attention. It has no skips. Just before
its last test there were two different possible old words W,V.
Both W+x and V+x are at that same parent. If either old word
omits y, extending it by y instead gives a third candidate.
If both contain y, extend W by an old member of V minus W.
This extension still meets xy. It preserves all earlier hits
and earlier misses avoid the added member. It too is a third
candidate at a node of remaining height one, impossible.
The case of a singleton S is immediate since there are two
extensions. Thus the height drops by at least one.

The construction applies when x occurs only in the pair and
the other constraints are positive rows, since adding a
defective never destroys those rows. The path maps back by
inserting hits and possibly completing a terminal suffix.
Unlike an isolated pair, y can be in a surviving triple.

## 3. Only cut incident edges

Use exactly the state, priority rules 1-6, and thresholds of
Forest clocks, with the following replacement for cleanup.
Erase only the root triples specified by the move. Erase
any links already satisfied or projected by the move. For
each remaining link incident to a deleted root, project the
pair as in section 2, using the port on the deleted side
as x. It occurs nowhere else. Keep the far triple if present.
If both sides were deleted, use ordinary pair projection.
The remaining graph is a forest. Each projection removes
one defective and one link row and spends one test, at a
net debt of .399. No neighbor is recursively deleted.

For clarity the debt is 2.399D+.3005E-h-c for D defectives,
E goods and h net rows removed, spending c tests including
projections. Let q count additional incident links projected
as above. Charge q, waiving one if q>0 and base debt is
-.601. Also charge one of the two links already erased on a
distance-at-least-two miss. The nontrivial cases are below.

| move | base debt | maximum q | maximum charges |
|---|---|---|---|
| queried port | -.601 | 2 | 1 |
| queried shared nonport | -.601 | 4 | 3 |
| private pair in one triple | -.601 | 1 | 0 |
| private singleton or private plus free | -.3005 or 0 | 2 | 2 |
| adjacent four-cycle | -.202 | 2 | 2 |
| distance at least two | .399 | 2 | 3 |

A shared nonport leaves at most two ports per root. When
a private singleton or private plus free is missed, a linked
root spends one port, leaving at most one. An unlinked root
may instead delete a shared neighbor with up to two ports.
For the last two rows each end used a private label and
one port, leaving at most one port each. A link between
two roots counts only once. All charges are to distinct
destroyed links. The other moves and the independent clocks
remain as before.

With m charges the remaining height is therefore at most

    2.399K + .3005G - t - S + .399m + O(1).

Stop on m>=2.5S, G>=4K, or t>=1.54K-.36G, checking after
whole moves only. As before G>=2K-4. Before stopping
3.601K>=.0025S-O(1), t<=.82K+O(1). All changes are bounded
per move. One witness per row leaves ample room for every
restriction, and all projections have a good to spare.
These estimates are inductive and ensure no premature leaf.
In particular the large-deletion stopping convention and
logarithmic frontier in Forest clocks are unnecessary.

For large S the upper boundary G=4K+O(1) is impossible by
[Layer transfer](LAYER_TRANSFER.md). At the row stop the
same certificate and [Slot mass](SLOT_MASS.md) give, in the
projected tree, b>t/4 isolated triples and a continuation
with matching size J satisfying

    .842 J >= .270 b + .040(t-b) + S - .399m - O(log K).

These estimates need only K tending to infinity. All rounding
and counting losses at the cut depend on K, and the clocks
have bounded error independent of the original d. Thus the
assumption of a fixed positive ratio S/d can be dropped here.
Since t>=.10K-O(1), the error is eventually below .010t.
Using J<=b gives

    .582 J >= S - .399m.                                    (1)

At the charge stop set J=0 instead.

## 4. Recovering actual queries

Regard each retained triple occurrence as having three slots.
At its opening the three slots are actual labels in the lifted
query. Along a fixed lifted path, a surviving slot can change
its name only when its incident link is projected from the
opposite side. The old name then either remains or is fixed
defective and the other name takes its place. More precisely,
in section 2 a name is decided at first touch. Before that
touch neither constituent occurs in a simulated query.
Different unresolved positions have disjoint sets of possible
names. A new unresolved pair groups two current positions
and never copies either. The same convention applies to free
slots released by pair or four-cycle projections. An opening
using a free slot resolves its name by the time it is tested.

Two useful consequences follow by lifting in reverse order.

* While a row survives, an earlier physical name that was
  replaced is fixed defective, so a later simulated query
  cannot include it as extra padding. Such a test would have
  been skipped. A slot never used as a port since opening
  still has its original name. Thus the first link using
  that slot is a genuine mixed hit on the original triple.
  No other original member can be restored into that query:
  it is either still present in the row, absent until the
  first touch, or a fixed defective. The other endpoint is
  private to a different occurrence.
* No miss while the row survives can touch one of its
  original labels. In the move list a miss on an active
  label removes its row. Skipped tests on fixed defectives
  are hits, and tests dropped as empty consist of fixed
  goods. A terminal suffix is appended only after the
  simulated path ends.

For each of the J isolated occurrences matched at the row
stop, use its **first link creation** as the actual return
if it ever had a link before the cut. These returns are
distinct, because no link between two surviving occurrences
can have been erased. Otherwise the occurrence has never
been renamed. Use its assigned continuation hit. Inserted
hits preserve the no-intervening-miss condition. This gives
J disjoint index pairs but may use prefix links needed below.

Let L be the total number of links destroyed before the stop,
including uncharged ones. L>=m. Classify each by whether
one or both endpoint occurrences have been deleted by then.
If A had both deleted, there are L+A incidences at deleted
occurrences. Count only the first use of a slot as a port
in its occurrence. Each repeated incidence at a deleted
occurrence points to the previous link in the same slot.
That previous link had to disappear while the occurrence
survived, so its opposite occurrence was deleted as well.
It is one of the A links. It can be pointed to only once,
since at most one endpoint survived its deletion. Hence
at least L first incidences remain.

Make a bipartite graph between deleted triple occurrences
and destroyed link creations using these first incidences.
Degrees are at most three on the left and two on the right.
Remove link creations already used by the J returns. Each
such creation has a surviving endpoint, so costs at most
one incidence. At least L-J edges remain. A matching of
size at least (L-J)/3 exists by the bipartite matching
theorem: a minimum vertex cover has size at least the edge
count divided by three. Each matched incidence supplies an
actual opening and return. None of the openings is a link
creation, and their occurrences are different from the J
surviving ones.

In total we have at least (m+2J)/3 pairs. At the charge
stop this is at least 5S/6. Otherwise (1) gives the same
conclusion, since m<2.5S and

    m + 2(S-.399m)/.582 >= 2.5S.

Run python -B -m unittest test_local_cuts test_pendant
test_forest_clocks on one line. The new tests check small
pendant prefixes, local charges and abstract port histories.
They do not constitute a verification of the full proof.
