# Paying the four-set partner with a three-leaf star

Unreviewed research draft with AI assistance. This extends
[Zero cycles](ZERO_CYCLES.md) and removes its last table row. Under
the same dependencies **every remaining positive charge requires a
two-item test with a free item**. Here free means incident to no
active clause in the restricted state, after skips and redemptions.
This does not imply that the item has never been tested.

## 1. The one additional configuration

Use the prices of Zero cycles, including r=.305 per outside end,
e=.023 per white triple at high, and zero return and cycle premiums.
A four-set may now have one port in the following situation only.

    Q = {v,a,b,c}      A = {a,a1,a2}     B = {b,b1,b2}     C = {c,c1,c2}

All displayed items are distinct. A,B,C are black triples with no
other neighbors. The only other incidence of v is a positive pair,
whose other end is not in this display. The four clauses are called
a port star. Its ten items have no further incidences. Its four
clauses retain price one each at both endpoints. The pair is priced
separately, and v is attached. The star uses no additional marks.
Different stars have disjoint displayed items. A path can connect
two stars.

### Creating the star

Consider the last row of Zero cycles. At x in a triple and a pair,
replace the triple by the pair on its other two positions as there.
The tested x temporarily has just a pair incidence. The other tested
item v is private to an ordinary four-set Q. Join x to v by a black
pair. This uses the test and leaves no outside premium at x.

First try the old rule of shortening Q to a triple retaining v.
If none of the three choices pays, each would expose a newly
isolated black triple. Indeed no other cost increases on shortening,
and a white neighbor retains its mark. Evaluate this after the
preparation at x, before committing the move. Each of the other
three items therefore meets a different black triple with only
that incidence in common with Q and no remaining contact elsewhere.
Two of these triples cannot intersect, since either would keep the
other nonisolated. They have no ports. In particular none contains
x or can belong to a different star. This is exactly the display.
Keep Q intact instead of shortening it. The pair has no outside
end, and the move pays at both endpoints.

The same join rule can be used whenever a private triple position
and a private four-set position are tested together. It will be
convenient below when a private position of a leaf is tested.

## 2. Terminal comparison

Only for the terminal restriction, replace each star center Q by
the triple {a,b,c}. This witnesses Q, detaches v and isolates a
four-clause group on nine items. At the golden parameter p write
q=1-p, f=1-q^2, g=1-q^3. The four hits have joint mass

    g^3 - q^3 f^3.

The subtracted term is failure of the new center with all leaves
positive. The exact rational test at p=.190983 gives

    16 (g^3 - q^3 f^3) > 1.316 > 2^r.

The lower p suffices by monotonicity. Thus the group pays for the
new outside end on its former port. If both ends of a one-edge
path become free, use its literal high bound 1+2r in the terminal
comparison, since 2(1-q^2)>2^(-2r). This also applies if one end
was already free. No booking at the terminal change is needed.

Make these changes before the star grouping, return replacements
and first-touch cycle reductions of Zero cycles. The nine-item
groups are independent of the rest under product bits. Keep
them in the exterior with their true conditioned means, so the
layer theorem covers them together with the rest. No preexisting
isolated packet triple changes. For the stopping gap calculate
the assigned mean after this same preliminary restriction at
each prefix. A bounded number of star edits costs boundedly
many clause edits and path-end changes. The bounded-change
argument of Zero cycles section 2 then applies. The actual
H-L bound for protecting goods is unchanged.

## 3. Handling every later contact

Apply forced skips and pending redemptions first. Use the following
rules with the current weight. All star changes are part of a
single real answer. Recolor only after finishing that answer.

**At any of v,a,b,c in the test**, fix that shared item defective,
regardless of padding. At a,b,c this deletes Q and one leaf.
It releases the port and can isolate the other two leaves. At v
it deletes Q and the pair, releasing at most one end or one
isolated triple across that pair, plus the three leaves. The high
excess is bounded by

    -2B + r + 3e < 0,     B=-log2((1+sqrt(5))/4).

Low excess is nonpositive. If the opposite port belonged to a
second star that loses its pair, its four-set simply becomes
ordinary with three neighbors. There is no change of price.

**At private leaf items**, first consider subset hits that add
a pair or a triple using a private position of a leaf. If the new
clause gives a leaf a second neighbor, shorten its center Q by
dropping that leaf's attachment a, b or c. Keep the port and
the two other attachments. Q is now a linked black triple.
The dropped leaf is still nonisolated because of the new clause.
If several leaves of one star are used, drop just one touched
attachment. Perform this operation once per affected star. There
is no price increase at either endpoint. For two private positions
of the same leaf instead book the tested pair, removing the leaf
and dropping its attachment from Q. This costs at most a_0-3<0
at high, with a_0=3-2B, and pays at low.

For a singleton private leaf item, or a private leaf item with
a free partner, miss the whole pool. Drop the leaf's attachment
from Q and book the two surviving leaf positions. They have no
other incidences. With j=1 or 2 tested goods, the increases after
the test credit are

    high = a_0+jB-3 <= 0,    low = j-2 <= 0.

For clarity, the following choices cover all padding at a private
leaf position.

* When shared items occur, use the cheap shared hits or the
  two-position rule of Zero cycles if available, ignoring the leaf.
  With exactly one expensive shared item prepare it as in that
  draft. It is then outside or private to a triple. Join it to the
  private leaf item by a black pair. Shorten the leaf's center as
  above. Any temporary outside charge at the prepared item vanishes.
* With no shared items and at least three positions, add a black
  triple on three including the leaf item. At width two use the
  same-leaf booking, free-partner miss, ordinary four-set join of
  section 1, or a pair join to any other private triple item or
  outside end. The new clause meets its leaf, so the leaf remains
  nonisolated after the center is shortened. The extra shortening
  cannot affect any ordinary four-set chosen for a join, since
  none of the ten displayed positions belongs to such a four-set.

**No displayed item queried.** If a pair at a port disappears,
forget the star designation and keep the ordinary four-set.
In particular this applies when the other end of the pair is
fixed defective. An outside singleton paired directly to v is
one special miss. Fix v defective and delete Q and the pair.
This costs at most -B-r+3e at high and is paid at low by Q.
All other rules with no displayed position tested treat an
untouched star as a path endpoint with no other external contact.

To see why the earlier shared classification still suffices,
a cut across an edge ending at v can never isolate a triple
there. The four-set remains ordinary if that edge is lost.
A hit on the opposite port of a one-edge link to v can release
at most two other ends, so it already pays. If a prepared outside
singleton has a path of length at least two, its miss removes
the first two edges as before. If this reaches v the only effect
on that star is loss of its designation. A return replacement,
a shortening at an ordinary neighbor and an added edge away
from the display cannot edit any leaf attachment. These observations
also cover stars created on different moves along one path.

At z=0 the same paid rules for the display can be used except
that a private leaf singleton or free-partner miss must not
consume goods. Instead fix the tested leaf item defective, drop
the leaf and shorten Q at its attachment. In general at zero
one may fix any tested item and perform the corresponding deletions
above. Low price cannot increase.

## 4. Conditional conclusion

Under the assumptions of Zero cycles, for 2d<n<=3d and a correct
tree of height T<=n, the modified policy gives a feasible prefix
with

    T >= n - sum_i z_i b_i - O(sqrt(n)).

Only the following positive charges remain. All are on a query
of exactly two remaining items with one free partner. As in
Zero cycles a position may become private by preparation.

| Other item | Bound b_i |
|---|---:|
| Private black triple, light neighbor and new outside end on miss, delta-r<s<r | .111 |
| Private white triple, s>e | .305 |
| Shared by a triple and a pair, s<.304 | .304 |

Here s=(1-z)/z for z>0 and delta=1-2B. At zero there is no
charge. This changes the selected path. The number and total
weight of these three kinds of contacts remain open.

Run `python -B -m unittest test_port_stars test_zero_cycles test_joint_preparation`.
The tests cover local restrictions, probability and bookkeeping.
They do not verify the underlying asymptotic lemmas.
