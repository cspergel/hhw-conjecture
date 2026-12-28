# Short arms exposed by one type of query

Unreviewed research draft with AI assistance. This modifies
[Terminal only](TERMINAL_ONLY.md), including its choice of path.
Under the same hypotheses and using its dense opening for a saving
tree, the necessary condition becomes

    n-T + (3d-n+F)/2 + max(-D0,.001 D0)
        <= .023 I + .045 E + O(sqrt(n)).

Here D0 uses the new high price. Count in E only the arms in S
of Terminal only which have remained continuously short since a
specified exposure below. Each such exposure comes from a query
of width two after skips, redemptions and removal of known goods.
One item is free. The other belongs to a triple and a pair and
fixing it defective exposes three ends. One query can account
for at most three surviving arms. Other sources of short arms
need no correction. Section 4 gives an obstruction even at E=0.

## 1. Prices

Use the same inventory and low prices. Write e=.052, r=1/2-B,
R=r+e. Add the following to the old high price.

* Pay e at each incidence between a light pair and a triple,
  including on internal links.
* On an ordinary pair with a triple at one end and an outside
  item at the other, pay e, reduced to .007 if marked. Mark
  only on the exceptional exposure in section 3. Erase the
  mark immediately on losing this configuration.

Thus the extra price on any one-edge outside arm is e unless
marked. The light incidence payment persists on extending
such an arm. The slope H-L is at most l. Per slot charge .5
for membership in a light pair, at most e for a port incidence
and at most r+e for an outside end, assigning the ordinary
short premium to that end. Light pairs are disjoint.

Use the smoothing interval [0,1.001]. A newly free isolated pair
has neither premium and books as before. When an existing pair
end becomes outside, the increase is at most R. When an outside
end is attached to a triple the saving is at least r-e. A pair
end changing from a triple contact to a pair contact cannot
increase the price. A four-set has no pair contacts.

## 2. Nonshared items

Use Terminal only section 3 with these details. For positive z
divide excess by z and put s=(1-z)/z. First consider s>=0.

Adding a triple, joining two occupied private positions by an
ordinary pair or extending an outside path introduces no extra
cost beyond the test. An extension creates a new outside end
but its edge meets a pair, not a triple. A singleton private
triple miss costs at most B-1+2R at high including booking.
An outside singleton miss removes two clauses and one outside
end, exposing at most two others. Its high excess is at most

    -B-r+2R < -.0074.

The low inequality still follows from disjointness. Booking
two private positions of one clause costs at most a-3+R at
high. The free singleton, free pair, four-set and isolated
triple rules are unchanged.

For a private item of a nonisolated triple and a free partner,
the hit adding a light pair costs R-s. On a miss replace the
triple by its remaining pair, shortening incident four-sets as
in Terminal only. There are three cases.

* Both retained positions occupied. Use an ordinary pair.
  The bound is s-2r since there is no new end.
* One occupied, on a light pair. Use an ordinary pair.
  The new outside end meets a pair across its edge. The old
  light incidence disappears, so the bound is s-2r+r-e=s-R.
* One occupied, with no light pair there. Use a light pair.
  It is disjoint from all other light pairs. Its new outside
  end and possible triple contact cost at most R together,
  and the low excess is zero. The bound is -2r+R<0.

The alternatives cover every s since R<2r. At z=0 one can
always fix a tested item defective as before.

## 3. Shared items

Take a direct hit if it exposes at most two ends, counted before
automatic booking. It removes two clauses and has high excess
at most -2B+2R. Otherwise each remaining shared candidate is
either in two triples with at least three other ports or in
a triple with two other ports and a pair leading to another
pair. Indeed the three ends require three surviving pair
incidences. In the second case the opposite position of the
incident pair must itself meet a pair.

For two such tested labels in a common triple simply replace
that triple by the tested ordinary pair. Each label keeps its
other incidence, neither a four-set. At most one end appears,
giving high excess at most R-1 and low at most -1. A common
pair was already forced. Otherwise prepare any two candidates
by replacing a triple at each with the ordinary pair on its
two other ports. These are distinct clauses. All retained
ports still have two incidences, including when joined paths
close up. Add the ordinary tested pair. Each tested label
keeps one incidence, so no outside end arises in the final
state. Neither replacement increases any premium.

For just one candidate use the same preparation. If the item
is now private in a triple, section 2 applies without extra
cost. Otherwise it now has a pair incidence alone. Its temporary
outside charge disappears on adding a tested triple or joining
it to a nonfree partner by an ordinary pair. The original
incident edge leads to a pair, so no new light port charge
arises on it unless adding a triple, in which case its old
light contact with the removed triple already paid that charge.
For a singleton miss fix the opposite item defective, deleting
the incident edge and the next edge. Relative to the original
state at most one further end appears, giving high excess
at most -B+R and nonpositive low excess by disjointness.

Only the free partner at width two remains. Undo preparation
and take the original direct hit, marking all newly short
ordinary arms. A surviving light pair at a newly exposed end
cannot acquire a new triple contact by deletion. The high
excess is therefore at most

    -2B+3(r+.007) <= -.00775.

This is the sole marking rule. It does not preserve a mark
through reattachment and later exposure.

For z>1 use the miss on free pairs and mixed free pairs
(including four-sets). These misses have nonnegative low
excess and nonpositive high excess. Ordinary joins and
preparations followed by joins have zero low excess. For
the remaining strict inequalities the high margin exceeds
.007 and low excess is at least -5. Indeed at most two
clauses are deleted plus at most three automatic bookings,
with a replacement pair counted against its old triple.
The common-triple replacement can free at most one other
edge. Thus extrapolation by .001 is safe.

All changes are bounded and the stopping mean is unchanged.
Apply the feasibility and smoothing proof of Terminal only.
At the terminal comparison the extra prices cover the Short
ends correction except for .052-.007 on each marked arm
counted there. Discard all unused premiums. This gives the
displayed inequality.

## 4. A feasible obstruction to paying I from the reserves

Let d=2000000m, n=5998000m for an integer m tending to infinity.
Use 1000m fresh pair queries during the dense opening, all
booked. Leave these pairs untouched. Then l=5997000m and
k=1999000m, so z=0. Test a fresh singleton and fix it defective.
Now l=5997000m-1, k=1999000m-1 and D0=2U. Test disjoint
fresh triples, keeping each positive by the width-three rule.
Their prices are equal at both endpoints. Thus D0 stays fixed,
and there are no arms or singleton misses.

With p=(3-sqrt(5))/4, mu=1.270715 and fixed stopping threshold
G, after h triples the stopping gap is

    k-p*l-h*(mu-3p).

It crosses G at h=(k-p*l-G)/(mu-3p)+O(1), strictly between
1200000m and 1250000m for large m. There are enough real slots
since 3h<l-1000m. There are enough defectives to put one in
each triple and distribute the remainder freely. The path
can be embedded in a correct tree by finishing by individual
tests on every branch, without any claim on its height.

Here .023 I exceeds 27600m while the opening and slope reserves
total only 1000m+O(1). Even the actual prefix accounting gives
t+l=n+1000m+h, so there is no hidden linear smoothing surplus.
This rules out a reserve comparison based only on feasibility
and the prescribed moves. It does not exhibit a saving tree.
One needs more information about continuations or a different
policy.

Run python -B -m unittest test_exposed_arms test_terminal_only
in this directory. The checks exercise labeled menus, including
the three-end cut, and sample the gap arithmetic. They do not
certify the general proof or its dependencies.
