# Three hits with two ordered witnesses

Unreviewed AI-assisted research draft. The asymptotic question remains
open. This changes the policy of [Three levels](THREE_LEVELS.md).
We keep the positive constraint from an exceptional probe and charge
only a later contact. Compare [Double returns](DOUBLE_RETURNS.md) and
[Narrow returns](NARROW_RETURNS.md), which have different counts and
pattern requirements. No claim of priority.

## Statement

For 0<d<n<=3d take a correct adaptive OR tree of height H<=n-2
on the exact d layer. Put S=n-H and delta=3d-n. Some input has J
patterns satisfying

    4J >= S + ceil(delta/2) - 3.

Each pattern has three chronological hit tests O, L, P and four
labels, including x and y. All 3J test indices are distinct and the 4J labels
are distinct. The four labels have exactly two defectives x,y.

* O contains an opening triple of three of the four labels, including x. L takes just x from that triple.
  No miss between O and P touches the triple.
* P avoids x and contains y. No miss between L and P touches y.
  After deleting goods fixed before P by the policy, P still has
  at least two items. At reserve 0 or 2, if just two items remain,
  neither is free and they cannot both be private items of the
  same pendant or private items of the same triple in a join.
  Either y belongs to the opening triple, y belongs to L, or L
  contains an item z outside the opening triple and P contains
  y from a second triple containing z.
* Retain the 2J tests L,P in chronological order and assign x to L
  and y to P. On the actual pools against the corresponding defective
  columns the matrix is upper triangular with unit diagonal.
  Moreover every selected O or L after a selected L avoids both
  witnesses of that earlier link.

There is a stronger count below by type. Delaying the charge
allows us to select a third hit and four disjoint labels. Linear numbers of
such patterns are compatible with the label and test budgets. No
sublinear upper bound on J is proved here.

## State

Use the initial reserve phase from Three levels, with singleton
misses and pair creations down to R=0 or 1. The one-good exit in
that phase is impossible under the height hypothesis.

Keep permanently fixed bits, and set aside e independent two-item
blocks with exactly one defective each. These binary choices are
outside the active v items with k remaining defectives, g=v-k goods.
Active items are free, in b ordinary positive pairs, in h positive
triples, or pendant items outside their triples. The following
extra clauses are called links. Components
are disjoint.

* A pendant consists of triple abc plus a positive pair ad.
  Call a its pivot. The item d is outside all triples.
* A join consists of triples abc,def plus a positive pair ad.
  Both a and d are pivots.

Letters in the component descriptions are local names. A private
item is any nonpivot in a linked component, including the pendant
item d. Write l for the number of links. Count all triples in h,
but no link in b. With t actual tests already used, set

    R = 3k-v-2b-h,    C(R)=min(2,ceil(R/2)),
    V = t+v+e+C(R)-l.

Require R>=0 and g>=1. The active minimum weight is b+h, achieved
by choosing one defective per group, including a pivot to satisfy
each link. All higher weights occur. There are multiple assignments.
Start at a minimum word. If b+h>0 then k>b+h.
With at least one extra defective and one good, vary the subset
of extra defectives outside a fixed minimum word. If b+h=0 use
0<k<v. Each consistent assignment lifts along the constructed path.

Initially in this phase V>=n+ceil(delta/2) by Three levels.
Check the stop conditions below before processing each query.
At each query first answer hits on fixed defectives and remove
fixed goods. Empty residual queries miss. On touching a binary block
fix one tested member defective and its mate good, spending the block
and reporting hit. Ordinary pair contacts fix a tested endpoint
defective and release its mate free. Both pay, with R unchanged.
Use deterministic label order within any tie.

## Link rules

Stop at g=1. Also stop at g=2 if any link remains, or at g=3,4
if R=0 and a pendant remains. Otherwise give all link contacts
priority over the remaining rules.

1. If any pivot is tested, fix it defective and one of its two
   triple mates good. Release the other mate. Delete this triple
   and link, leaving the opposite triple intact in a join, or
   releasing the pendant item. Report hit.
2. If the remaining query is a singleton private item, report miss.
   Fix that item good and the pivot of its triple defective.
   For a pendant item outside the triple use the only pivot.
   Delete the pivot triple and link, freeing the remaining labels
   except for any opposite triple. These first two rules leave R
   and V unchanged.
3. At R=0 or 2, apply the same singleton rule with a second
   queried good if the residual query consists of a private item
   plus one free item, two private items of one pendant, or two
   private items of the same triple of a join. Fix both queried
   items good and the relevant pivot defective and report a miss.
   As before delete the pivot triple and link and keep any opposite
   triple intact. This uses two goods, available since g>=3.
   Now R rises by one, hence C rises by one, covering the extra
   good. V is unchanged.
4. For any remaining query touching a link, choose a queried
   private item. There is no tested pivot.
   Report hit. Make the following selections.
   * For a join, by symmetry the queried item is b. Take y=b,
     x=d, and use the opposite triple def as the opening triple.
   * For a pendant take x=a and let y be the queried private item.
     Use abc as the opening triple. If y belongs to abc, the four
     selected labels are a,b,c,d rather than the union of abc
     with y.

   Fix x,y defective and the other two selected labels good.
   Delete the link and its component, freeing any remaining items.
   This removes four labels, so t+v-l falls by two. On a join
   R is unchanged. On a pendant R falls by one, so the total loss
   is at most three if R>=1.

   For a pendant at R=0 first raise R by one from a different
   component as follows. This costs at most two units of v+e-l.
   * Fix a free item good if available.
   * An ordinary pair can become a binary block.
   * For an isolated triple fix one item good and set aside the
     other two as a binary block.
   * For another link fix a pivot defective and both its mates
     good. Remove the pivot triple and its link and release the
     remaining labels except any opposite triple.

   A pendant alone has 3k=5 at R=0, impossible. There is therefore
   a source. At most four active goods in total leave the active
   problem on this step, and g>=5. The change in C over the
   combined move is zero. The loss is at most four.

All restrictions in a combined move are simultaneous. They need
only certify the reported OR and respect earlier clauses. In
particular a donor can itself meet the current query.

## Other queries

A query now avoids all linked labels. Use the rounded rules of
Three levels with a counting touched isolated triples once each
and f counting queried free items, after the double-contact rule.
Only genuinely free labels may be used as the fourth item in its
fresh triple rule. In an exceptional row of its table, instead of
fixing a defective and charging a loss, take a tested triple member
as pivot. If a>=2 add a link to a tested member of another touched
triple, otherwise to a tested free item. This is possible since
a=1 requires f>=1. The positive link certifies the hit. It raises
l by one with no change to R,v,k, so V is unchanged.

All ordinary moves preserve R>=0 as in Three levels. Stop before a
paid full miss would use at least g goods. Such a miss requires
R<=1 and uses at most three goods. There can be no link at this
stop. Indeed, writing F for free labels, and h0, j, p for isolated
triples, joins, pendants,

    3g+R = 2F+2b+5h0+10j+7p.

When g=2 the link stop already applies. When g=3 a three-good
paid miss needs R=0 and F>=3, excluding every link. Thus the small
stop calculation in Three levels applies unchanged. Every other
move preserves g>=1 by the stop thresholds.

## Terminal depth

Independent binary blocks add at least e tests to the remaining
minimax depth. For one block, simulate any tree until its first
contact, then choose a tested member defective and skip the test.
That answer is independent of all other labels and both orientations
were possible before contact. Continue with that orientation fixed,
saving at least one level on every path. Iterate.

After removing these blocks one good costs v-1 tests. At two goods
the only forbidden locations for the two goods together are the
ordinary pairs and links, a matching. At least v-2 tests are needed.
Follow hits until a singleton of active items, ignoring forced tests.
Each prior test rules out at most one possible pair of goods.
After i<v-2 tests a singleton miss allows at least v-2-i locations
for its partner, losing at most one to the matching and i to earlier
hits. This costs at least v-3-i further tests since the remaining
good is a singleton search. The hit prefix itself cannot terminate
early, since at least binom(v,2)-floor(v/2)-i possibilities remain
and a link implies v>=4. Therefore at this stop the excess of V
over H is at most 2+C(R)-l<=3.

At the remaining pendant stop, 3g is 9 or 12. Subtracting seven
leaves two or five. Thus the pendant is accompanied by one free
label or ordinary pair for g=3, or one isolated triple for g=4.
The respective numbers of words are 6,11,18, by multiplying the
pendant good-count polynomial 1+4z+5z^2+z^3 by the companion's
polynomial. Binary counting gives at least v-2 tests in each case.
At every stop V<=H+3, using Three levels for a paid miss stop.

## Reading off the patterns

Finiteness forces termination. Only rule 4 loses potential. If
J_A counts joins so charged and J_D counts pendants so charged,
the preceding proof gives

    2J_A+4J_D >= S+ceil(delta/2)-3.

On a deepest feasible continuation the same prefix is realized.
For each charge take O to be creation of its chosen triple, L
creation of the link and P the charging test. That triple persists
from O until P. It may previously have been the surviving side
of another join. A miss on its labels would have ended the triple,
and no miss touches a surviving side in either link miss rule.
The other witness y stays in the component from L until P.
All selected labels are retired at P. To justify disjointness
even for interleaved patterns, note that a charged operation
uses only labels of its own component and possibly a donor. No
label fixed at that step can reappear as an active label. Creation
tests of triples, creation tests of links and charges are separate
moves. A selected triple is removed and cannot be selected twice.

From L until P any contact with its pivot x that reaches the
link rules takes pivot priority. Thus no intervening selected
link creation or charge can contain x. At P the query avoids
x, and afterwards both x and y force hits before selection.
This proves the matrix assertion. In addition O and L moves
require complete avoidance of linked labels. Until P both witnesses
are linked, and after P both are fixed defective. This gives the
extra avoidance assertion. Earlier hits may contain later
witnesses, so the matrix need not be the identity.

Run python -B -m unittest test_three_hits test_three_levels.
These finite checks do not settle the missing global count.
