# Handling short tests before the mixed-hit bound

Unreviewed AI-assisted research draft. This removes the
small-cover prerequisite for a path alternative. Both outcomes
are still open. Compare [Disjoint returns](DISJOINT_RETURNS.md),
which supplies disjoint labels for a different path condition.

## 1. Result

Suppose an ordinary tree at d defectives and 2d goods has
height at most 3d-S where S>=delta d for fixed delta>0.
For large d some path has one of these forms.

* At least 2S distinct mixed hits. Each meets a triple
  selected at an earlier hit in exactly one label, with an
  outside label. The matched labels are distinct, as are the
  earlier hits. The triples need not be mutually disjoint
  over time.
* After a prefix with m<2S such recorded mixed hits a
  continuation has a matching to disjoint triples selected
  in the prefix, of size at least

      S - .399m + .301t - O(log d).

  Here t is the number of retained triples at the cut, at
  least .10K-O(1) for K=Omega(delta d). The matching uses
  distinct later hits meeting the assigned triple exactly
  once with an outside label. Between cut and assigned hit,
  every test touching that triple hits and has an outside
  label. The m earlier hits are separate from this count.

Every opening used for a triple contains its three labels,
but can be wider. No upper bound is proved on the frequency
of these contacts.

## 2. Path construction

Maintain K defectives, G goods and t **disjoint** positive
triples starting at (d,2d,0). A label is old if it belongs to
a current triple. Follow a tree of remaining height at most

    2.399K + .3005G - t - S + .399m + O(1).                  (1)

Remove fixed goods and skip queries hitting fixed defectives.
An isolated positive pair contracts to one free slot at a cost
of one test and one defective by [First contact](FIRST_CONTACT.md)
with ordinary unweighted height. This replaces a subtree by
a shorter one. Its paths lift by inserting hits and renaming
the slot as the unfixed partner at first touch. Keep other
forced tests if needed and skip empty queries.

Stop at the first of m>=2S, G>=4K, or

    t >= 1.38K - .32G.

Until then use these rules in order.

1. If a test takes two or more members of a triple, take a
   hit requiring a queried pair positive. Erase the triple
   and project that pair, releasing the third member free.
2. On a singleton in a triple take a miss, remove that good,
   erase the triple and project its other two as a positive
   pair. These projections are isolated by disjointness.
3. Any remaining query touching a triple meets it once with
   an outside label. Fix one queried old label defective,
   take a hit and erase its triple, releasing both partners.
   Increase m by one. Leave any other triples unchanged.
4. On a wholly exterior query of width at least three take
   a hit, retaining any three queried labels as a new triple.
5. For exterior short tests use separate cycles. Singletons
   follow miss, miss, hit repeatedly, fixing the item
   accordingly. Pairs follow miss, hit repeatedly. On a pair
   miss remove two goods. On a pair hit project the pair.

Thus active triples never change their labels until erased.
Rule 3 uses distinct matched labels since each is fixed and
removed. On lifting through an earlier projection a slot is
named by the time a selected opening uses it. Earlier skipped
pair hits are before that opening if the slot belongs to it.
After the cut each inserted hit touching an active triple
contains an outside fixed defective. Indeed the fixed member
of the projected pair is absent from every surviving row.
Consequently matching eligibility lifts from the cut. One
can keep all forced tests in pair projection except for the
inserted hits and terminal suffixes, as in [Contact match](CONTACT_MATCH.md).
Terminal suffixes need only be restored after the chosen path.

## 3. Budget and endpoints

A full cycle in either clock spends three tests including
projections and removes one defective and two goods.
Incomplete cycles cost bounded error and depress G-2K by at
most four in total. All other moves weakly increase G-2K.
In rules 1 and 2 two tests and one deleted row cover the
price of one defective and at most one good, since
2.399+.3005<3. Rule 3 spends one test and one deleted row,
exactly covered after allowing .399 debt. Rule 4 spends one
test for one added row. This proves (1).

Before stopping, G>=2K-4, G<4K and (1) is nonnegative,
so 3.601K>=.202S-O(1). Thus K is linear in d and the
same holds just after any single move. These estimates can
be used inductively from the initial state. We have
t<=.74K+O(1) and there are many completions even after one
further proposed restriction, by reserving one defective
per triple and filling arbitrarily. A leaf cannot intervene.
Each rule spends at least one unit of actual tree height,
so stopping occurs.

At G=4K+O(1), t lies between zero and .10K+O(1) by bounded
overshoot. At zero the unrestricted counting exponent per K
is log2(3125/256)>3.609, exceeding 3.601. At .10K the
ordinary triple corner at R=4 in Contact match has positive
margin per hit (>.013). Interpolating weight counts between
these endpoints as there gives a contradiction throughout,
even allowing bounded perturbations. Thus if the first
outcome did not occur we have t=1.38K-.32G+O(1). Apply
the projected triple calculation of Contact match with
b=t, s=0, retaining the extra slack S-.399m from (1).
Clamping G/K to [2,4] costs only O(1) in the counts.
This proves the second outcome.

Run python -B -m unittest test_contact_match. The endpoint
checks and clock arithmetic are finite. The path construction
and its lifting argument require mathematical review.
