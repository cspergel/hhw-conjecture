# Defer the crossing charge until a link is lost

Unreviewed AI-assisted research draft. We combine the pair
links of [Matched triples](MATCHED_TRIPLES.md) with the
single-path accounting of [Cross clocks](CROSS_CLOCKS.md).
The key change at the cut is to count surviving links with
their attached triples instead of paying to erase them.
The result is conditional and does not settle the cutoff.

## 1. Alternative

Suppose a tree at d defectives and 2d goods has height at
most 3d-S with S>=delta d for some fixed delta>0. For large d,
on some path one of the following holds.

* At least 2.5S different positive links are created and
  subsequently destroyed in the charged moves below.
  Each link starts as a pair on private positions of two
  disjoint unmatched positive triples. A port hit or a
  second crossing of the same mates does not earn a charge.
* At a cut after m<2.5S such charges the current family
  has t rows, counting both triples and links, with b>.42t
  isolated triples. Here t>=.10K-O(1), K=Omega(delta d)
  remaining defectives. Put W=S-.399m. In a continuation
  the matching of [Contact match](CONTACT_MATCH.md) satisfies

      J >= .359b + .101(t-b) + W/.785 - O(log d),
      J >= .309b + .154(t-b) + W/.737 - O(log d).

  In particular J>.219t+W/.737 for sufficiently large d.
  This counts distinct hit queries matched to distinct
  isolated triples, not necessarily first contacts.

Tightening the early outcome costs some strength in the late
bound. This is a different path from Cross clocks. Its guarantee
of disjoint tested pairs across time is not assumed here.
As before, row sizes refer to restrictions. A lifted original
test can contain additional labels.

## 2. Rules

Use the same counts K,G of defectives and goods as Cross clocks.
Each active row is a positive triple or a positive link of size
two. Links form a matching on triples. Linked triples (mates)
are disjoint from each other but may intersect other triples.
Each endpoint of the link is a port in its triple. No label
is in more than two rows, counting links. A private label
occurs once and a free label occurs zero times.

Start with no rows and m=0. Stop at the first of

    m>=2.5S,    G>=4K,    t>=1.42K-.33G.

Apply the first applicable rule after removing fixed goods
and skipping known hits and empty tests. When deleting a
matched triple without satisfying its link, **clean up** by
fixing its mate's port defective. This removes the link and
the mate. No cascade is possible since that port belongs
only to those two rows. When a port itself is fixed defective
the mate simply becomes unmatched.

1. On a queried port take a hit fixing it defective. Otherwise
   on a queried shared label take a hit fixing it defective
   and removing both incident triples. Clean up each affected
   link. The triples cannot be mates. If there are two
   cleanups charge both destroyed links.
2. At width at least three take a hit and retain any three
   queried labels as a triple. A previous row can be repeated.
   The degree bound still holds by rule 1.
3. For wholly free singleton or pair tests use the separate
   cycles from Cross clocks, contracting on free pair hits.
4. For two private members of one triple require their pair
   positive on a hit, erase the triple and project the pair.
   Clean up if matched. No charge.
5. For one private member alone or with one free member take
   a miss. Erase the touched triple. If it was matched, fix
   its port defective. If isolated project the residual pair.
   Otherwise fix a shared member of that pair defective,
   erasing its neighboring triple too. If this last neighbor
   needed cleanup, charge the link destroyed by cleanup.
6. Two private members of different triples remain.
   * If both triples are unmatched and disjoint, take a hit
     and add their tested pair as a link. No charge.
   * If both are unmatched but intersect, miss and fix a
     shared label defective, erasing both. No charge.
   * If they are mates use the cycle move below. No charge.
   * Otherwise take a miss. Fix the port of a touched matched
     triple defective, erasing that triple and its link.
     Charge that link. Resolve the other touched triple as
     in rule 5 after recomputing its neighbors. If it too
     was matched, fix its own port and leave its mate
     unmatched, without a second charge. If it was unmatched
     and removing its neighbor needs cleanup, charge the
     additional link destroyed by that cleanup.

In the last case the two queried positions are private.
Neither port being fixed could have been queried. The second
triple survives the first port fixing, even if the two triples
intersect. Exclude previously tested forced answers only when
consistent with the projection and lifting convention below.

### Cycle move

For mates xab,ycd with link xy and query ac, take a hit and
require all four pairs ax,xy,yc,ca positive. These imply the
three old rows and the hit. The four cycle labels are isolated
from every other row by privacy and the port condition.
Remove the three rows and use [Vertical forests](VERTICAL_FORESTS.md)
to contract the four-cycle, spending one additional test and
two defectives. In detail, at the first touch fix a queried
cycle label and its opposite defective, skipping that hit.
Name the other two vertices as free slots. Longest paths
must touch the cycle by rotation and the sibling exchange
there. Untouched paths have at least one unit of slack.

As for pair projection, trim terminal suffixes, keeping
internal forced tests if needed. Inserted skipped hits
contain an outside fixed defective for each surviving triple.
If a slot is used later in an opening its name is resolved
by that opening. Thus the actual subtree at the cut can be
used with the matching bound and the path lifted as in
[Short clocks](SHORT_CLOCKS.md).

## 3. Budget

Maintain remaining height at most

    2.399K + .3005G - t - S + .399m + O(1).

For each step let D,E count defectives and goods removed,
h rows erased net, and c tests spent including projections.
The debt is 2.399D+.3005E-h-c. New triples and new links
have zero debt. The two free cycles have bounded partial
errors and zero debt over each full cycle. All other cases
are covered below. Each cleanup adds one defective and
erases two rows, adding .399.

| move | D | E | h | c | debt |
|---|---:|---:|---:|---:|---:|
| port or shared hit before cleanup | 1 | 0 | 2 | 1 | -.601 |
| shared hit with two cleanups | 3 | 0 | 6 | 1 | .197 |
| private same-row pair before cleanup | 1 | 0 | 1 | 2 | -.601 |
| cycle or same-row pair with cleanup | 2 | 0 | 3 | 2 | -.202 |
| single-row miss before cleanup | 1 | 1 or 2 | h+c=3 | | -.3005 or 0 |
| intersecting unmatched miss | 1 | 2 | 2 | 1 | 0 |
| last miss of rule 6 before cleanup | 2 | 2 | h+c=5 | | .399 |

A single-row miss followed by cleanup therefore costs at
most .399. The last miss of rule 6 with cleanup costs .798.
Every unit of .399 allowance uses a distinct destroyed link,
counted by m. The count may overpay a shared hit, deliberately.

The clocks depress G-2K by at most four, and other moves never
decrease it. Until stopping, .0025S< W and 3.601K>=W-O(1),
so K stays linear. Also t<=.76K+O(1). One witness per row
leaves linear spare defectives for all bounded restrictions.
For the cycle use its alternating cover in place of witnesses.
All projections have spare goods and feasible reduced instances.
Each move spends height, and bounded overshoot preserves these
estimates at stopping.

## 4. Blocks for live links

Set aside all linked triples with their links. On the remaining
unmatched triples use the intersection graph. Its nonisolated
vertices partition into edge stars as in [Isolated stars](ISOLATED_STARS.md).
Each center has at most three leaves, with distinct contacts
since degree is at most two including links.

Each unmatched triple left over either is globally isolated or
meets a linked triple. In the latter case retain exactly one
such incidence. It uses a nonport position, and no two such
attachments can use the same position. Thus besides ordinary
stars and isolated triples we have exactly six possible types
of linked block. Index them by 0<=j<=i<=2 leaves on the two
sides. Use rows 012,345,03 and attach each leaf at a distinct
position among 1,2 or 4,5 with two fresh labels.

Split all other contacts for counting by [Linear triples](LINEAR_TRIPLES.md).
There is room since 3t<=2.28K+O(1). A linked type has 3+i+j
rows and 6+2(i+j) labels. Count its satisfying words by
weight directly. In particular the bare block polynomial is

    5z^2 + 14z^3 + 14z^4 + 6z^5 + z^6.

No link is split into a free-standing positive pair. In the
projected calculation apply the matching inequality to the
actual isolated triples first, then split only exterior
constraints at fixed exterior weight.

## 5. Arithmetic certificate

Use [Cross clocks](CROSS_CLOCKS.md) section 4 with
R=G/K clamped to [2,4], B=b/t, c=1.42-.33R. Put all
nonisolated rows in one of the nine block types above.
The table gives trial odds in thousandths for all the
ordinary and projected corners. The margin is measured per
row above 2.399K+.3005G-t at exponential order, including
the 2b contribution when projected.

| count | B | odds at 2 | odds at 4 | margin above |
|---|---|---|---|---|
| ordinary | 0 | 285 | 234 | 0 |
| ordinary | .42 | 247 | 234 | 0 |
| projected p=.20 | .42,1 | 255 | 234 | .785(.359B+.101(1-B)) |
| projected p=.24 | .42,1 | 242 | 234 | .737(.309B+.154(1-B)) |

At R=4 the ordinary B=1 margin is also positive. Interpolate
at R=4 first for t=.10K and arbitrary block mixtures, then
between this and the empty population at t=0, retaining
G=4K. This excludes the upper boundary as in Cross clocks,
since the empty exponent is log2(3125/256)>3.601.

At the remaining cut t=cK+O(1), interpolate in B, block
shares and R as there. The ordinary margins exclude B<=.42.
For larger B use [Slot mass](SLOT_MASS.md) with discounts
.215 and .263 respectively and subtract the budget. Both
bounds hold for the continuation maximizing J. This proves
the alternative.

Run python -B -m unittest test_link_clocks test_cross_clocks.
The tests check finite prices and margins. They do not verify
the full path argument. [Five choices](FIVE_CHOICES.md) gives
a limitation of reasoning only about the exactly-one slice.
