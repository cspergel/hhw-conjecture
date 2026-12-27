# Disjoint low-price pairs

Unreviewed research draft with AI assistance. This changes the low
endpoint of [Open paths](OPEN_PATHS.md). All nonshared singletons
are now paid, including those in white triples. All pairs on two
nonshared items are paid except possibly a private triple item with
a free item. Even there a loss requires a low-price clause nearby.
The construction does not bound the total loss by o(n).

## 1. Marking pairs

Keep the high prices and path rules of Open paths. Write B=-log2 q,
U=1-B, delta=1-2B, r=.305, e=.023. For z>0 put s=(1-z)/z.
All excesses below are divided by z, so an endpoint vector (h,l)
means h+sl. As before, a paid choice has nonpositive excess.

Call white triples and selected pair clauses light. All light clauses
must be mutually disjoint, including across types. They have low
price zero. Other clauses have low price one and are called black.
An isolated triple is white. Keep old marks until deletion and mark
only new pairs explicitly specified below. An isolated pair is still
booked immediately, even if light.

Two checks explain the disjointness condition.

* An outside singleton miss fixes the next item defective. Its two
  deleted clauses meet, so at least one is black. This covers D+G-1=1
  at low. The unchanged high bound is at most r-B<0. This includes
  an outside item on a longer path.
* The sum H-L is at most the slot count. Give each slot half a unit
  for an incident light clause, at most one per slot. This pays one
  per light pair and more than 1+e per white triple. Spend the other
  half at outside items, at ports of returns and on separate cycles.
  These three uses are disjoint and suffice since r and delta are
  below one half. No premium is needed on a literal isolated edge
  after booking.

The proof in Open paths otherwise carries over for ordinary moves
that only delete clauses or add black clauses at the cost of a test.
Low prices cannot increase on deletion, including isolation marks.
Replacing a four-set by a linked black triple preserves its low price.
At z=0 fix a queried item as before. Forced skips and pending
redemptions precede all rules.

## 2. A sharper bound for shortening

Let x be private in a nonisolated triple T. On a miss of x replace
T by the pair on its remaining positions y,w. Strengthen every
four-set that uses either position by retaining the required positions
and dropping one of its other items. Do this before inserting the
pair. Each such change can isolate at most one other triple, since
four-sets have no ports. The new triples themselves meet the pair.

The total high increase beyond the base substitution of a unit
pair for a unit triple is at most r+e, ignoring the saving e if T
was white. Here are the cases.

* If one remaining position is private, the other is occupied.
  There is at most one new outside end and one strengthening.
* With both positions occupied, a return can cost r. If they were
  the ends of the same path, the new cycle costs delta but the
  old return premium r disappears. No four-set is involved in that
  case. The bound includes a two-edge cycle.
* With two distinct four-sets to strengthen there is no return.
  The new path joins two different triples. Thus two recolorings
  cost at most 2e. With just one strengthening the bound is r+e.
  With none it is at most r, since delta-r < r.

In particular no case needs two new outside ends. Automatic booking
of an isolated edge could only improve the bounds.

If T is white, every remaining neighbor is black. The new pair can
be light because T is removed, and every strengthened four-set is
black at its contact. A newly isolated white neighbor cannot meet
the new pair. If T is black, choose a black pair or make the pair
light if disjointness allows. Thus a private singleton miss always
has low excess at most zero and high excess at most B-1+r+e<0.
For an isolated triple miss and book as in Open paths. This proves
the singleton assertion without simultaneously fixing a neighbor.

## 3. A private triple and a private four-set

Test x private in T and y private in a four-set Q. Try a positive
pair, strengthening Q to a black triple containing y. Drop one of
its other items. The new link joins distinct centers. Its excess is
zero before a possible recoloring, which costs e-s. In particular
it pays when s>=e.

Suppose no choice pays. Then s<e and every one of the three possible
drops would isolate a black triple. Those triples have no other
neighbor and each meets Q only at the position under consideration.
None can be T because T receives the new link. In particular Q does
not meet T. The three neighbors are distinct, since dropping one
position could not isolate a triple retaining another contact.

Miss both tested items. Q becomes a black triple retaining all its
intersections. If T was isolated, book its remaining pair. The excess
is -e+s<0. Otherwise shorten T as in section 2. Its strengthenings
cannot isolate the shortened Q, whose three neighbors are unaffected.
The high excess is at most -delta+r+e and the low excess at most
two. Thus the combined excess is at most

    -delta+r+3e < 0.

Both choices are legal restrictions. A hit forces the old four-set
by its retained triple, and a miss preserves all required positives
by the shortened clauses. This removes the .023 row in Open paths.

## 4. A private triple and a free item

On a hit add their pair. If T is black the new pair can be light.
The excess is r-s. If T is white use a black pair, at excess r.
On a miss of both items use section 2 or book the pair in an
isolated triple. Choose the cheaper actual excess.

For a black T with no light neighbor at the other two positions,
make the residual pair light. Its low excess is at most 2-1-1=0 and high
excess at most -delta+r+e<0. This covers the fresh four-set
example ending Open paths at **every** weight. The discount remains
valid after subsequent path joins and cuts because no new light
clause is allowed to touch this pair.

For a black T with a light neighbor use the following tighter
bound. At most one other position can meet a four-set, and if one
does, the light neighbor is at the other position. A return then
cannot arise. The newly shortened four-set did not previously
carry any port and is distinct from a neighboring white triple.
There is no new outside end in this case. Hence the extra cost
is at most e with a four-set and at most r otherwise. Using a
black residual pair gives excess at most s-delta+r. The positive
part of the minimum of the hit and miss bounds is at most

    max(0, min(r-s, s-delta+r)) <= r-delta/2 < .111.

In particular loss is possible only for delta-r < s < r. An even
smaller list suffices. If neither an outside end nor a return is
created, a closing cycle costs delta-r and otherwise the cost is at
most e. In either case the miss pays for s<=r and the hit pays
for s>=r, including equality. Thus a black loss requires a new
outside end or a new return.

For a white T the miss on an isolated triple has excess -e+s.
Otherwise the new pair may always be light. Its low excess is one
and high excess at most -delta+r, including the saved white price.
Consequently the white case is paid at least for s<=e and is
bounded by r throughout. This is a bound on the specified menu.

## 5. Preparing a single shared position

Suppose the pool has exactly one shared item x and its direct hit
would have positive excess. Try the following restrictions, using
them only when the combined move pays. They adapt the preparation
in [Chain prices](CHAIN_PRICES.md). No actual test is spent on the
restriction. In each case the new witnesses imply the old clauses.

**Triple and four-set.** Both other triple positions must be ports,
since r+4e<2B. At least one other four-set position would expose
an isolated black triple, since 2r<2B. Moreover s<e, because
each recoloring contributes e-s. Require the three other four-set
items positive as a group. The new triple retains a neighbor
and is black. The original triple keeps its ports, so x is now
private in a nonisolated triple. No price has changed. Use the
nonshared rules on the pool. They pay even for a free partner,
since s<e<delta-r. Thus this shared row needs no charge when
there is just one shared position.

**Two triples.** Suppose in one of them the two other positions
are ports of distinct paths whose concatenation would not be a
return. Replace that triple by the pair on the two ports. This
leaves the outside count unchanged. If the removed triple is white
make the pair light, as its neighbors must be black. Otherwise use
a black pair. The second triple retains a neighbor, since if it
had none besides the removed triple the old hit could expose at
most two ends and would pay. Thus no recoloring is needed and
the restriction has nonpositive excess at both endpoints. Now
x is private, so the rules above pay except possibly with a sole
free partner. In particular the padded shared example in Open
paths with three free partners is paid.

**Triple and pair.** Suppose the other two triple positions again
give a concatenation as above, and the path starting at x is
distinct from both. The same replacement makes x outside at
additional high cost r and no low cost. If the test is a singleton
and the path starting at x has length at least two, the outside
miss saves at least B at high, enough to pay. For length one
the only way the original hit could be positive is if the far
triple would become isolated. A free far end or a nonisolated
far triple would cost at most 2r before the shared hit credit.
In the isolation case the miss fixes that far port, removing its
triple and edge with no further exposure. This also pays. If
there are at least two other nonshared items and neither is an
outside end, add a black triple on x and those two. The outside
premium disappears and no return is made. This pays as well.

The preparations apply to the original pre-test weight. Check
skips on the strengthened family if needed. Any new pair produced
by the two-path preparation has untested ends since both ports
were shared. The four-set preparation has a retained shared
neighbor other than x, so the new triple is not contained in the
test either.

## 6. Conditional conclusion

Assume the same packet, contraction, layer and conditional mean
results as in Open paths. For 2d<n<=3d and any correct tree of
height T<=n the new policy gives a feasible prefix with

    T >= n - sum_i z_i b_i - O(sqrt(n)).

The only positive b_i needed are as follows. Count only steps with
positive actual excess.

| Query type | b_i |
|---|---:|
| Shared hit at two triples | .609 |
| Shared hit at a triple and a pair | .304 |
| Shared hit at a triple and a four-set with another shared item tested | .068 |
| Private black triple and free, with light neighbor, new end or return on a miss, and delta-r<s<r | .111 |
| Private white triple and free, s>e | .305 |

Use the basic shared hits and outside priority of Open paths with
section 5 above. On a failed attempt revert to the original state
before taking the shared hit. Other optional strengthenings from
that draft require checking the new low endpoint before taking them.
All moves preserve light disjointness. The high terminal estimate is
unchanged. Each step changes only boundedly many prices, and section
1 gives the slope bound needed to protect goods. The smoothing and
exact layer arguments therefore apply with J=sqrt(n).

The table is not a sublinear bound. Several shared positions in
one pool need not admit these preparations simultaneously. Use
`python -B -m unittest test_light_pairs test_open_paths` for finite
checks. These do not certify the prior asymptotic lemmas.
