# Delayed contacts after mixed openings

Unreviewed AI-assisted research draft. The asymptotic cutoff is open.
This strengthens the timing aspect of [Mixed openings](PRIVATE_SERVICE.md).
It uses the framework of [Interval queues](INTERVAL_QUEUES.md),
[Interval entropy](INTERVAL_ENTROPY.md) and [Five labels](FIVE_LABELS.md).
The [companion checker](test_delayed_contacts.py) certifies the local
comparisons. The adaptive argument below is a mathematical proof draft.

## Result and scope

One may replace any ordinary mixed-pair or mixed-triple opening by the
rule below, before forecasting. Its counter increments are zero on both
answers. After a hit there is no restriction on how late the next contact
can be, which label is tested, or how many disjoint pending groups coexist.
No future free labels are reserved. The exterior constraints of different
groups may be correlated.

On a reduced test touching such a group, use the priorities below. After
the fixed and previously booked rules, these contacts can all be handled
with **zero new requests** when the reduced width is at least three.
Pairs meeting two groups also need no requests. Narrow contacts within
the new policy have only the following possible positive increments.
A satellite is a formerly fresh label of a group. An ordinary old
companion is an exterior bit outside the groups.

| test on one satellite | M | J1 | J2 |
|---|---:|---:|---:|
| alone | 3 | 1 | 0 |
| with an ordinary old label | 1 | 1 | 1 |
| with one free slot | 1 on miss | 1 on miss | 0 |

These are low units. All other entries on the new actions, including
the high increments, are zero. These rules consume a test even when
an answer is forced. They do not score service merely for avoiding a
request. In particular they need not dominate an immediate block that
can provide service. Select one policy per action. The unchanged rules
for tests away from the new groups still have their own costs.

With these modifications the interval inequality on one feasible prefix
is still

    S + (3d-n)/2 <= P_L + P_H + .76 B + O(n^(1/3)),

where B is queue capacity, and the interval maxima and optional entropy
corrections use the realized actions. The new rules by themselves do
not bound either maximum by o(n).

## 1. A pending positive clause

Write x=z^30>0, u=1+x, w=2z^10, v=(10x)^(1/30), y=(4x)^(1/30).
Use these types for a positive clause with j old anchors and f satellites.
All physical labels of the pending groups are disjoint. Only the anchors
can occur in other exterior clauses. An anchor of a live group cannot
be used to open a second group. A satellite has no exterior constraints
apart from its own clause. Keep old clauses, even if an anchor is forced
by the exterior. A forced defective can be represented by a unit clause.

| type | j | f | opening hit p | a | b | k |
|---|---:|---:|---:|---:|---:|---:|
| M | 1 | 1 | .541 | .925 | 1.464 | 33 |
| J1 | 2 | 1 | .587 | .852 | 1.554 | 31 |
| J2 | 1 | 2 | .676 | .897 | 2.7746 | 32 |

Price the anchor bits as ordinary bits, with an extra factor

    H = a w^f   if at least one anchor is defective,
    D = b z^k   if all anchors are good.

This factor replaces all satellite weights. It is a comparison price.
Physical words must satisfy the positive clause. A raw release restores
all the actual bits, with the original positive constraints and answers
retained. Satisfied clauses can be removed and fixed goods deleted.

The opening has exactly the indicated labels. On a hit reserve the group,
on a miss fix every tested label good. Freeze the outside before imposing
the global count. If the all-good anchor word is possible, monotonicity
allows every anchor word. Otherwise the test must hit. The two checks are

    2[p(D+(u^j-1)H)+1-p] >= u^j w^f,       2pH >= w^f.

The same p works on every fiber. As in the earlier method, probabilities
prove an average bound. Use one action maximizing the coefficient weight
after the relevant factors, with a common multiplier. Do not choose a
separate action for each fiber.

## 2. Priority and simultaneous contacts

Keep the earlier fixed and booked rules, then the forced hit on a tested
first endpoint of a waiting pair. Keep the center and multiple-leaf
priorities in Five labels, including its interactions with deferred
triples or waiting second endpoints. If a remaining P4 or D5 leaf meets
a new group, force a hit on the leaf and one tested member of that group,
ignoring padding. Release the selected groups raw. With R,G,L the raw,
leaf-good upper bound and price of P4 or D5 from Five labels, check

    2(R T - G M0) >= L C.

Here T,M0,C are the new group's raw mass, member-good mass and price
on the frozen fiber. The checker d5tests uses the two extremal fibers
as justified below. This works for all three new types, even D5 with M.

If no new group is involved, use the previous rules. For the remaining
contacts call a deferred triple T and a waiting pair W. A W contact here
is on its second endpoint. Use the following enlarged table only for
comparisons involving a new group.

* T has j=0, f=3, D=(4x)^1.3 and only the all-good anchor status.
* W has j=f=1, H=.899w and D at most .893 xw, covering both rotations.

A pool containing an entire positive clause can be answered positively
without any state change. Otherwise count touched groups and ordinary
free slots. If their sum is at least four, select four distinct units
including a new group, using one queried member per selected group and
the selected free slots. Force a hit on this subset and ignore padding.
Release selected groups and slots raw. Other groups are untouched.

For a reduced width of at least three and fewer than four such units,
take a three-label core containing one member of every touched group
and all free slots. Complete it with ordinary old labels or additional
members of touched groups as available. If a second member of a group
is needed, that group has size three, by the entire-clause rule.
Let g be the group count and h the count of ordinary free slots.
Use the following raw hit probabilities.

| g | h=0 | h=1 | h=2 |
|---|---:|---:|---:|
| 1 | .65 | .72 | .80 |
| 2 | .80 | .80 | |
| 3 | .85 | | |

On **both** answers release all touched groups and slots raw and impose
the actual whole test. In analyzing the core, freeze any additional
ordinary old padding. Extra tested labels in released groups and old
padding only move raw words from miss to hit. This improves the weighted
sum since q, the hit probability, is at least one half. No independently
priced group or free slot is hidden in this padding argument.

For a pair meeting different groups use q=.75 if W occurs and .72
otherwise, with raw releases. For two members of the same new triple use
q=.566. All of these rules have zero increments.

## 3. Why a small status calculation suffices

These reductions apply for fixed x before coefficient extraction. Keep
the actual bounded fiber polynomials for the multiplier argument.

First, when testing r members of one group we may bound the raw hit
from below by selecting as many satellites as possible. To replace a
selected satellite by an anchor, take every word lost from the hit set
and swap those two bits. The anchor goes from good to defective. This
preserves the positive group and all increasing external clauses, keeps
the weight and injects lost words into gained words. Iterate. The
argument also applies to a forced hit.

Give each anchor set status zero if all good, one otherwise. Freeze
outside the groups and ordinary old companions in the comparison.
The remaining exterior condition F on these old bits is increasing.
At fixed x use product weights proportional to x per defective bit.
Given a status vector, the fraction satisfying F is increasing in
the vector. Indeed changing zero to one replaces all zeros by a nonempty
word drawn independently of the other blocks. A nonnegative increasing
function on these vectors is a nonnegative linear combination of
indicators of increasing sets, by taking its successive superlevel sets.
Thus the parent and unrestricted raw sums can be tested on the nonempty
increasing families of the status bits. T has constant zero status,
so impossible status-one terms get coefficient zero.

The miss term needs additional care. Fix zero blocks to zero. On all
remaining old bits the conjunction of F and the prescribed nonempty
blocks is increasing. Under this conditioning, the probability that
any specified s of those bits are all good is at most u^(-s).
Indeed, conditional on their being all good, the probability of the
increasing event is at most its unconditional probability. This follows
by coupling to an unrestricted product draw. Apply this **jointly**
to all selected old bits, including ordinary old companions. It would
be wrong to assume that a bit conditioned on a nonempty anchor set
retains its original nonempty-block marginal after conditioning on F.

For a group write X for the status mass, C for its price factor, T0
for raw satellite mass and M0 for a miss upper bound before X.
With r selected labels use

| status | X | C | T0 | M0 |
|---|---|---|---|---|
| 0 | 1 | D | u^f-1 | u^max(f-r,0)-1 |
| 1 | u^j-1 | H | u^f | u^(f-r) |

If r>f the last entry includes u^(-(r-f)) by the joint bound.
In particular a J1 with both its satellite and one old bit tested needs
this bound even when another clause forces the other old bit defective.
With h ordinary fresh and e ordinary old labels the comparison on
each increasing family is the sum over its status words of

    product X times
    {2[q u^(e+h) product T0 - (2q-1) product M0]
       - u^e w^h product C} >= 0.

The factors from ordinary old labels are valid because the outside
compatibility fraction was averaged over their product law and their
joint all-good bound is u^(-e). Clearing negative powers of u here
serves only to check the numerical inequality. In the same-group
two-member case with no companions, if the zero status is allowed
the old cube is unrestricted and the exact raw miss has mass x.
Use that sharper value there. Otherwise use the positive-status bound.

The checker wide tests the three-label cores and the forced four-unit
cases. It covers 12,320 comparisons, with duplicate orderings included.
The finite checks use rational Bernstein subdivision in z. For T use
the upper coefficient 6.062867 on z^39. See pairs for the pair rows.

## 4. Narrow contacts

An ordinary companion below is outside all groups. Let A and Dm denote
the two M prices H and D. Creating M on an isolated positive pair is
allowed, with a designated anchor even if it has no external clause.
Fix missed bits good. When making a group on surviving labels, carry
only the old anchor restrictions and the indicated positive clause.
No satellite can occur in another retained clause.

**Anchor queried alone or with one ordinary companion.**

* For M force the anchor defective, release raw and ignore padding.
  The two checks are 2xu >= Dm+xA and 2u >= A.
* For J1 use raw hit probabilities .50 alone, .53 with an old companion
  and .65 with a free slot. On a miss make M from the remaining anchor
  and satellite.
* For J2 use .51 alone, .55 with an old companion and .75 with a free
  slot. On a miss the remaining isolated positive pair becomes M in
  the first two cases. With a free companion book it at 2xw instead.

The routine on_old enumerates all increasing families of the old bits,
including any ordinary old companion. For an anchor word with other
old bits fixed the hit uses the raw group and answer. On a possible
miss the J1 residual price is A or Dm according to the surviving anchor.
The J2 residual price is Dm+xA or 2xw as specified. These formulas also
explain the no-outside-clause case. When some anchor occurs in no other
clause, a tested satellite can be exchanged with that anchor by relabeling
the reservation before this test. Summing over the two interchanged bits
preserves the full parent polynomial for each outside word. This optional
rule also works for M. Do not make the exchange for a constrained anchor.

**Satellite singleton or satellite with one ordinary old companion.**

For J2 singleton take a .30 raw hit. On a miss make M from the anchor
and remaining satellite. For example on unrestricted anchors

    2[.30 x u² + .70(Dm+xA)] >= D+xH.

On a nonzero anchor, cancel x and replace xu² by xu, Dm+xA by A and
the right side by H. Both are verified in j2leaf.

In the other cases use the following raw hit probabilities, requesting
the indicated low units on either answer.

| group | singleton | with old |
|---|---|---|
| M | .58, 3 | .61, 1 |
| J1 | .50, 1 | .63, 1 |
| J2 | see above | .58, 1 |

Use the factor v^i when i units fit, and the boost 1.04^i on rejection.
The cost is below .057 bits per unit. The code narrow checks these
comparisons by the same zero and nonzero reduction as in section 3.
It includes some redundant alternatives that are not needed here.

There is also a free M singleton rule in the presence of a private
neighbor. Let ab be pending with anchor a and satellite b, and ac a
positive ordinary clause with c in no other clause. On testing b alone
take a half hit fixing b defective and reserving M on ac. On a miss
fix a defective, b good and give c back as a free slot. When a is
unrestricted the comparison after dividing by x is

    Dm+xA+w >= Dm+uA.

When a is forced defective it reduces to xA+w >= uA. Both follow
from A<=w. The case with a forced good is not a permitted live state.

**Satellite b with a new free d.** On a hit move to M on bd with b
as anchor. Return the old group to the exterior with its original
positive clause. This clause can involve b, but never d. On a miss
the queried pair is good. For M and J1 retain all residual clauses
raw, requesting one low unit on the miss alone. Use .69 hit probability.
For J2 a miss makes M on the original anchor and other satellite, and
there is no charge. Use .60 hit probability.

For a nonempty fixed anchor word after cancelling its weight, set
U=u^(f-1), V=U, R=H. On the unrestricted cube use U=u^(j+f-1),
V=U-1, R=D+(u^j-1)H. The hit mass is xUA+V Dm, separating the two
values of b. The M or J1 miss mass is V. For J2 it is A on a nonempty
word or Dm+xA on the unrestricted cube. The checks in turn compare
twice the weighted average to wR, using v or 1.04 on a charged miss.
An arbitrary chain of such M hits therefore pays at most once, on its
final miss. It may instead end with a different kind of contact.

## 5. Embedding in the exact-count argument

For an untouched reservation freeze its anchor bits when checking another
move, keeping their factors common. There is one special case. The
predecessor of a rotated waiting first endpoint can be a pending anchor.
Freeze the other anchors. The predecessor defect fraction in section 3
of Interval queues is then 1, x/u, or

    xH/(D+xH).

The last fraction is at least min(x/u,1/2) since b<=a 2^f and
0<k-10f<30. The previous affine comparisons apply. The routine rotated
also checks them directly after clearing the denominator. Keep the
actual prices, including the predecessor and its companions, in the
bounded fiber before applying the multiplier.

No counter capacity or lag bound enters any of the new local comparisons.
Apply the common multiplier of [Finite kernel](FINITE_KERNEL.md) to
the **original** nonnegative polynomials on each bounded frozen fiber,
after proving the pointwise inequalities. In particular do not apply it
only to a transformed inequality with a factor u added to clear a
denominator. The number of local forms is finite. Old padding was
frozen, and all unused groups on an ignored hit are unchanged. The
relative error still costs O(n^(-2/3)) per step. Forecasts on the new
actions are their reference probabilities. Hence no new entropy class
is needed and old forecast counts exclude these openings and contacts.

For a contributing orientation, include the old anchor bits in the exterior
word. Subtract k from the coefficient index for an all-good anchor set
and 10f otherwise. Multiply the prefactor by b or a 2^f respectively.
Add f per pending group to the size m0 of Five labels. With N the kernel
degree and B the queue capacity use the asymmetric stopping threshold

    m0 <= max(N+10, (N+10+2B)/9) + 30.

To check feasibility, fix a designated anchor in each group. If all
anchors are good, lift by making that anchor defective. Otherwise leave
the anchor word alone. This change only increases exterior bits and
satisfies each group clause, making the f satellite bits free.
Simultaneously use the earlier lift of waiting first endpoints.
The center for these f bits after the change is (k-30)/30 or f/3
respectively. The lower margin is at least f/30 and the upper at
least .3f. The old groups already meet these margins.

The supported index and nonnegative counter shifts put actual count
minus center between -(N+10)/30 and (N+10+2B)/30. This proves strict
interiority above the cutoff and on crossing. The new moves remove
at most eight size units, and the old bounded moves retain the margin
of 30. As before, longer optional blocks must end above cutoff.
The free bits join the old slots for the multiple-lift argument in
Five labels. Thus a leaf cannot force the policy to stop early.
An entry already below threshold needs no intermediate lift.

Count **lifted** exterior words at stop. Different lifted words specify
different assignments and hence distinct leaves. For one fixed lifted
anchor word its only possible originals are itself and the all-good
word, the latter only when the lifted word has just the designated
defect. Even with different coefficient indices the normalized kernel
is at most one. The sum of the two prefactors is bounded by

    b+a 2^f = 3.314, 3.258, 6.3626 respectively, below 2^(2.6f).

This product upper bound is valid even when different groups' preimages
are correlated. Consequently the earlier terminal cost is still bounded
by 2.6 m0 + .18 B, at most .76 B + O(n^(1/3)). The largest new low
request is three, so the excursion thresholds and the entropy allowance
are unchanged. This proves the stated extension conditional on the
earlier interval framework.

## 6. Limits and reproduction

The remaining positive low requests above cannot simply be deleted.
For example, take M and test its satellite alone. If the only exits
are the two raw answers, put z=.96. On an anchor forced defective the
hit weight p must satisfy

    p <= (2-.925w)/(2-2x) < .546.

On the unrestricted fiber it must satisfy

    p >= (.925w+1.464 z³-2)/(2x) > .893.

Both kinds of fibers can occur with an external positive pair on the
anchor. This rules out the common raw mixture, not other response
policies. More generally the interval argument still has to control
the cumulative narrow charges and the unchanged rules, including
high requests on deferred triples.

Run python -B -m unittest test_delayed_contacts test_private_service
test_interval_queues test_interval_entropy test_five_labels on one line.
The local arithmetic does not machine-check the adaptive proof, the
lifting argument or the asymptotic conjecture.
