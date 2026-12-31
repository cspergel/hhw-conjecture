# Which negative tests can still pay for a saving?

Unreviewed AI-assisted research draft. This combines
[Double returns](DOUBLE_RETURNS.md) with [Last swap](LAST_SWAP.md)
on one path. We count the negative tests left over after
charging groups of positive tests. We do not yet control
all of the remainder.

## 1. A tradeoff

Consider a tree for d defectives on 3d items of height at
most 3d-S, with S sufficiently large. Prune forced tests
and stop at identification. On the path constructed below
let X count the double crossings of the prefix in Double
returns and J the later assigned double returns, with J=0
if the crossing stop occurs first. All X+J returns have
the disjoint two-defective guarantee there.

A miss contributes its reduced width minus one to E, with
items covered by earlier misses removed. Let u count goods
never covered by misses. Separate three parts of E.

* E0 comes from the simulated prefix and from the later
  misses that retire an active mark.
* N counts designated later pair misses on two free
  exterior positions while at least twenty such positions
  remain. Each contributes one. Section 3 specifies the
  choice of branch. Free means absent from all current
  positive constraints and marks in the reduced problem.
* R is the remaining contribution, including other exterior
  misses and misses in appended terminal segments.

These are bookkeeping categories on the lifted path. They
are not determined just by the widths of the original pools.
In particular N does not count arbitrary tests with a free
item in their padding.

With M=X+J the path satisfies

    M >= S/2.78,
    R + u + N >= S + M - 2,                                 (1)
    2.64 M + .14 (R+u) >= 1.14 S - .28.                    (2)

For example, if R+u=o(S), then M >= (19/44-o(1)) S.
If M<=.4 S then R+u>=.6 S-2. Neither special case is
assumed. A large R could still come from a small number
of wide misses.

## 2. Counting excess hits

Let C be the total number of positive tests minus the
number of defectives having at least one hit in which
they are the sole defective. Last swap section 1 gives

    E + u >= S + C - 1.                                     (3)

Indeed if there are m misses, the height is at least
d+C+m-1, and E+u=2d-m.

For disjoint groups of hit indices, if a group of h hits
is met by a set of w actual defectives, the group contributes
at least h-w to a lower bound on C. Every sole witness in
it has to belong to that set. Other hits can add at most
one sole witness each. A hit with two defectives contributes
one by itself. These rules require disjoint test indices,
even when the defectives used in the accounting overlap.

Use the [Cross clocks](CROSS_CLOCKS.md) prefix rules with
the two-endpoint crossing and stopping rule of Double returns.
There is no paused clock in this construction. Pair each
erased row with its own opening test. For the projection
entries use the lifting detail below.

| Prefix move | Excess hits available | Miss contribution |
|---|---:|---:|
| Free pair hit and projection | 1 | 0 |
| Free pair miss | 0 | 1 |
| Shared-label hit erasing two rows | 2 | 0 |
| Private pair hit in one row and projection | 2 | 0 |
| Private singleton or private plus free miss | 1 | 0 or 1 |
| Miss on intersecting rows | 1 | 1 |
| Hit fixing both private crossing labels | 1 | 0 |

The shared hit and both openings contain the fixed label.
On a private miss either the remaining pair is projected
or the two erased rows have a common fixed defective. The
intersecting-row miss similarly uses both openings. The
double crossing itself has two defectives. Other moves
need no credit. Free pair misses precede free pair hits
in an alternating clock, so there is at most one unmatched
miss at stopping.

At a later marked cut only isolated surviving triples are
marked. Their opening tests are unused in the table. Each
singleton or narrow mixed miss retires a mark and projects
the residual pair. Its opening and the projection give one
excess hit, enough for either miss. If no good remains after
the miss, the original opening has both remaining members
defective and already pays. A later assigned double hit
itself contributes one. We need no credit from the other
late hits. Thus

    C >= E0 - 1 + X + J.                                    (4)

Combining (3) and (4) proves (1).

### Projection detail

When a positive pair is projected, the first touch fixes
a queried member defective and inserts a hit containing it.
For a free pair hit the initiating test and this hit share
a defective. For a residual pair after a miss the opening
and this hit share a defective. For a private pair hit
the opening, pair hit and inserted hit share a defective.
The inserted test is absent from the contracted path, so
cannot be used by its groups. On an untouched lift that
keeps both members defective, every initiating hit listed
for that pair is already multi-defective. If an orientation
is still free at terminal completion, both orientations must
be distinguished. Choose the one hitting the first touch.
Only an appended test is used in that case.

In the weighted projection of [Return witnesses](RETURN_WITNESS.md)
an avoiding path may be replaced at its final miss by the
hit sibling, exchanging one member of the untouched pair
for a new defective. Both orientations of the now asymmetric
pair satisfy the earlier tests through that hit and the
constraints of the projection. Choose the orientation hitting
the first subsequent touch, which must occur. This provides
the extra hit for the current projection. No already counted
inner hit can lose a defective: the removed member belonged
to a pair avoided by all queries on that path. The last
miss that changed to a hit is no longer charged as a miss.
If a miss disappears this way it also cannot supply padding
to any earlier query. No later inner query followed it.

Lift in reverse order. Fixed goods in these rules come
only from actual misses. Inserted hits do not change reduced
widths, and the positions queried on retained steps have
distinct names. A prefix projection may be lifted with its
ordinary unweighted path convention, completing a terminal
suffix if required. Count added misses in R. The group
charges concern actual hit indices, independent of whether
a projection's height bound was attained on this path.

## 3. A gain for free exterior pair misses

At the marked cut follow the score induction of Double
returns. Extend it at b=0 by continuing the ordinary
exterior splits down to identification. At any ordinary
exterior pair query on two free positions with at least
twenty free positions, use this rule instead. Under the
normalized mass Z let p be the marginal defective probability
of a free position and let theta be the probability that
the two queried positions are both defective.

* If p>=1/4, require the pair positive and project it.
  The resulting mass is p Z. Indeed fix one queried member
  defective in the mass sum and leave the partner as a slot.
  Exchanging the two names is allowed by exterior freedom.
  The two tests including projection suffice since 4p>=1.
* If p<1/4, take a miss. Count this step in N. Its remaining
  mass is (1-2p+theta)Z, earning more than .14 extra bits
  beyond the usual half-mass bound.

To check the latter claim, write F for the free count.
The free bits are exchangeable since the constraints ignore
them and the mass depends on them only through weight.
Condition on their count, or use nonnegative variance, to get

    theta >= p^2 - p(1-p)/(F-1).
    2(1-2p+theta) >= 2[(3/4)^2 - (3/16)/19]
                    = 21/19 > 2^.14.

The hit projection needs a good item. With none left the
positive-mass state is already identified and no step is
taken. Other cases and the same root mass remain unchanged.
In detail, strengthen the inductive score bound to

    L + 2.78 J >= 1.834 b + log2 Z - 1 + .14 N.

A designated miss adds the gain just proved. A projection
lifts all designations except a possible final miss changed
to a hit, which only reduces the required right side.
Additional tests in terminal completions get no designations.
This proves the score inequality with actual surviving
designated misses. The b=0 base at a leaf has Z=1.

The original cut comparison therefore gives

    1.778 X + 2.78 J >= S + .14 N                           (5)

at a marked cut, dropping the other nonnegative margins.
Using N>=S+M-2-R-u from (1) proves (2), since the left
side of (5) is at most 2.78 M. At the crossing stop simply
use X>=.55 S and N=J=0 for (2). In that case all continuation
misses are placed in R. The first bound on M follows in
both cases.

Run python -B -m unittest test_paid_misses. The tests
cover local arithmetic and small exchangeable laws. They
do not verify the general projection induction.
