# Keeping five labels together after two positive tests

Unreviewed AI-assisted research draft. The asymptotic cutoff is open.
This resolves the three-exit obstruction at the end of
[An entropy correction](INTERVAL_ENTROPY.md) in the comparison
argument. The obstruction for the three old exits still holds.
We add a fourth possibility by keeping all five labels together,
and a second state for the four labels that can survive a miss.
No assumption is made on when either group is next touched.

## 1. Rule and result

Use the setting of [An interval condition](INTERVAL_QUEUES.md)
with the optional forecasts of An entropy correction. Suppose abc
is a deferred positive triple, d is fresh, and the reduced query
is exactly ad. Suppose the hit child queries d together with a
different fresh label e. Here a,b,c,d,e denote physical labels,
and neither d nor c denotes a numerical parameter. Extra padding
is allowed on the second query only.

One can take this block and give **both counter increments zero**
on every test actually taken. The choices are a first miss, or
two hits. In the latter case reserve an isolated five-label
group subject to the three positive clauses

    abc, ad, de.                                         (D5)

Its entire later resolution under the rules below also has zero
increments. The only new group it can produce is the isolated
four-label path

    ac, ad, de.                                          (P4)

As usual it can also leave ordinary slots, exterior constraints,
bookings and deferred triples for future tests. Those later tests
are scored in the usual way. Zero increments here do not imply
that all subsequent testing is costless.

The interval and entropy inequalities still hold with the new
rules. This removes these particular F attempts from the counts
and forecast classes on the newly selected path. It does not
change the counts retrospectively on an earlier path. One can
choose this rule at every eligible opening, after the priorities
specified below. Arbitrarily many disjoint groups may coexist.

## 2. Prices and entrance

Use x>0 and

    u=1+x, w=2x^(1/3), y=(4x)^(1/30), T=y^39,
    B=2x+x^2, P=u^3-1,
    A=.273 y^73, D=.396851 y^75.

B is the raw positive pair price, P the raw positive triple price,
and T the deferred triple price. A prices P4 and D prices D5.
Raw release puts labels back into the exterior with all indicated
positive clauses retained and explicit bits handled as usual.
Raw polynomials, counting each defective by a factor x, are

    Z=x^2(3+x)u                 for P4,
    H=xPu+x^2 u^2               for D5.

For D5, when d is defective the triple is positive and e unrestricted.
When d is good both a and e must be defective and b,c are free.
Both possibilities remain in the state. Its comparison weight
D is assigned to the group as a whole. Feasibility at the global
exact count is checked in section 5.

On a first miss fix a,d good and book bc, leaving e untouched.
Its ratio is 4x/T=y^(-9). On two hits impose ad and de as positive
and reserve D5, ignoring all second-query padding. Its ratio is

    4D/(T w^2) >= y^16,

since (4 times .396851)^3>4. The average with probabilities .64
for the miss and .36 for two hits is at least one by weighted
AM-GM, since .36 times 16 equals .64 times 9. The first test
has to be the exact reduced pair so the miss is legal. Padding
on the second query cannot invalidate a hit on de itself.

Throughout, probabilities only certify averages. Choose a single
action across all exterior fibers by the common multiplier rule.
On these new menus the forecast equals the reference law. Even
when the first miss is selected these are not ordinary F actions.
Use the actual number of tests in elapsed time and in the real
test clock. As in earlier blocks, only the endpoints need lifting.

## 3. Contact priorities

Handle fixed answers and ordinary booked pairs first, then a
tested first endpoint of a waiting pair by the usual forced hit.
Next handle any D5 or P4 contact by the first applicable case below.
When none is touched, keep the earlier rules including waiting
second endpoints and the new optional entrance. All choices of
subsets use a fixed tie order. Forced hits impose positivity on
the selected subset and ignore all padding. Every selected group
is released raw unless a different treatment is specified.

Call a,d centers in both groups. The remaining labels are leaves.

1. A center is tested. Force that bit defective. Check twice the
   raw mass for that restriction against its group price. For P4
   this gives 2xuB>=A. For D5 the checks are 2xu^2 B>=D for a
   and 2xPu>=D for d.
2. Two leaves of one group are tested. Force the selected pair
   positive. Both good have mass x^2 in P4 and xB in D5 for
   every leaf pair. Check 2(Z-x^2)>=A and 2(H-xB)>=D.
3. Two different new groups are touched. Force a hit on a
   selected leaf from each. Write (R,M,L) for raw mass, an
   upper bound on mass when the selected leaf is good, and group
   price. Use (Z,xB,A) or (H,Z,D). In D5 the good mass is Z for
   b,c and xP<=Z for e. Check

       2(R1 R2-M1 M2) >= L1 L2.

4. One leaf with a deferred triple member. Force those two
   positive together and check 2(RP-MB)>=LT. This consumes
   the triple without separate counter service.
5. One leaf with a waiting second endpoint. Force those two
   positive together, retaining the waiting pair's old clauses
   on release. Check

       2(Ru-M) >= .899 wL,
       2[R(u+1)-M] >= 1.792 wL.

   The first inequality is for a forced waiting first endpoint.
   If unrestricted, setting that endpoint good forces its mate
   defective and adds R after cancellation of x. The larger of
   the two waiting prices covers both types. Fix other waiting
   orientations for this comparison as in An interval condition.

Only the selected groups and labels change. In particular a
forced hit touching other waiting or deferred labels as ignored
padding leaves their state intact.

## 4. One leaf with ordinary companions

Only one new group is touched, on one leaf, with no remaining
booked, waiting or deferred contacts. Here M denotes the **exact**
mass with that leaf good. The residual price V on a miss can
differ from M.

| leaf | R | M | L | V | singleton p | old p | fresh p |
|---|---|---|---|---|---|---|---|
| P4 leaf | Z | xB | A | 2x^2 w | .194 | .83 | 1 |
| D5 b or c | H | Z | D | A | .2 | .53 | .59 |
| D5 e | H | xP | D | xT | .4 | .6 | 1 |

Here p is the hit probability. On an actual miss fix all tested
bits good. A P4 leaf miss forces the adjacent center defective
and leaves an isolated positive pair, which is booked. A miss on
b or c in D5 leaves P4 (rename the remaining triple leaf if
needed). A miss on e forces d defective and leaves abc deferred.
On a hit release raw and retain the actual hit clause or the
positive subset specified below.

* No companions. Check 2[p(R-M)+(1-p)V]>=L.
* Only old companions, at least one. Use the full answer and
  check both 2pR>=L and 2[p(Ru-M)+(1-p)V]>=Lu. Indeed fix the
  old labels other than one chosen companion. The chosen old
  bit is unrestricted or forced defective by upward closure.
  If the answer is certain the first comparison applies. If
  all other tested old labels are good and the chosen one is
  unrestricted, use the second. This checks the certain-hit
  case separately because M and V need not agree.
* At least one fresh companion for a P4 leaf or D5 e. Force a
  hit on the leaf and one fresh companion, ignoring all padding.
  Transfer that companion raw. Check 2(Ru-M)>=Lw.
* D5 b or c with exactly one fresh companion and no other
  companions. Use the actual answer with fresh probability
  column p and check 2[p(Hu-Z)+(1-p)A]>=Dw. On hit transfer
  the companion raw. Do not extend this mixture to old padding.
* D5 b or c with at least two fresh companions. Force a hit on
  the leaf and two fresh companions, transferring both raw.
  Check 2(Hu^2-Z)>=Dw^2.
* D5 b or c with one fresh and at least one old companion.
  Force a hit on the leaf, the fresh bit and one old bit.
  Transfer the fresh bit raw. Check 2(Hu^2-Z)>=Dwu. With
  the chosen old bit forced defective the subtracted term
  disappears after normalizing, which suffices.

In all cases a forced hit can be imposed even if some unselected
padding already guarantees the real hit.

## 5. Exact count, cutoff and forecasts

Use x=z^30 for the coefficient argument of
[Finite weight](FINITE_KERNEL.md). The y variable used for
numerical checks is a constant times z. The exponents of z in
the two group prices are integers. Add the comparisons above
to the finite list for the common multiplier, using actual
nonnegative child polynomials before differences and division.
Only boundedly many labels change. Untouched groups contribute
common monomials. The counter levels and their shifts in other
moves are unchanged. The new actions occupy real test positions
with zero increments and no forecast update. Thus the interval
forecast proof needs no extra classes. Keep the optional covering
blocks of An interval condition only when they preserve every
untouched group and have the required cutoff margin.

For g copies of D5 and j copies of P4, exclude their labels
from the ordinary exterior word and subtract 75g+73j from the
coefficient index. Multiply the prefactor by

    (.396851 times 4^(75/30))^g (.273 times 4^(73/30))^j.

Let s,t,k count slots, deferred triples and waiting pairs. Use
the new size

    m0 = s+t+k+5g/3+4j/3.

The two groups attain all integer counts from 2 to 5 and 2 to
4 respectively, with at least two words at the minimum, by
their raw polynomials. Their centers are 75/30 and 73/30.
The distance to either boundary per group is at least .3 times
its contribution to m0. Thus the previous interval of attainable
counts, enlarged by these independent integer intervals, has
both margins at least .3 m0. For each compatible exterior word
we may still set all waiting first endpoints defective. Interior
counts admit multiple lifts. Each nonsaturated triple or new
group has multiple words at its assigned count. If all such
groups are full and one exists, move one defective from a full
group to a good slot, which exists below the maximum. With no
such groups the slots, including waiting mates, have both a
good and a defective position.

Use the stop m0<=(N+10+2B0)/9+30 with N the multiplier degree
and B0 the queue capacity. This allows all bounded moves including
the new two-test block to cross the cutoff with positive margin.
Longer optional blocks must end above it. Each new group's log
prefactor is less than 2.6 times its size contribution. Hence
terminal counting still loses at most .76 B0+O(n^(1/3)) as in
An interval condition. There is no limit on the number of new
groups before stopping beyond label disjointness.

## Checks and limitations

Run python -B -m unittest test_five_labels test_interval_entropy
test_interval_queues on one line. The new tests enumerate the
small group layers and verify the local inequalities by rational
Bernstein subdivision using y=(4x)^(1/30). These checks do not
formally verify the adaptive proof. In particular, the result
concerns one response policy. It does not force the tester to
make the second query de and it gives no global bound on
overload in the remaining intervals.
