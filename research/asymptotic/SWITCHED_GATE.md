# Allowing arbitrary changes of pivot until the first miss

Unreviewed AI-assisted research draft. This generalizes the local
transition of [Pivot gate](PIVOT_GATE.md). The exponential estimate
there is for repeated tests of the same member. Here there is no
charge merely for switching members, but a miss can leave a
conditional pair. This is an alternative accounting, not a second
credit for the same steps.

## 1. Scope and remainder

Start with a pending ordinary positive triple. As long as an exact
query consists of **any one** of its members and any pool of already
assigned positions, use the rule below, stopping at the first miss.
Other observations can intervene. Use the same restrictions on
padding as in Pivot gate. The singleton tested from the triple can
change on every visit. There is no fixed length cap.

Use the bound of Pending with Full ports and optional Collisions.
In place of the fallback charge on a selected triple use only
the following terms. All probabilities are under the current
comparison law conditional on the public past.

* On release of a still intact triple, charge .0951 times the
  probability that none of its three members is forced by
  the old padding.
* On release of the pair left after a miss, charge p times
  the probability that neither member is forced by old padding.
  An isolated pair or the common choice in section 4 can instead
  be removed for free.
* On every selected real singleton-plus-padding test, including
  a miss, subtract 1-h2(y), where y is its public miss probability.

Sum in expectation. Unreleased terminal obligations at cutoff
are absorbed by the same error. This does not bound early
release or show that the signed sum is sublinear. It permits
a different choice from Pivot gate at the first switch.

## 2. Conditional inventory

Keep all observed positive clauses in the logical family. Given
the hidden assigned list Y, define D to be the set of triple
positions for which at least one earlier positive test had
all its padding good. Write k=|D|. The restrictions on this
triple given Y are precisely positivity and inclusion of D,
before the joint count. No announcement of D is made.

For k=0 use the target mu and debt of an ordinary A_0.
For k>0 take target k+(3-k)p and debt (3-k)W_f, where W_f
is the free entropy h2(p). Values of conditional debts are
averaged over Y. On the exact query x+R use these rules.

* If x is in D or R hits, take the hit and keep the old state.
* Otherwise if k=0, use the Pivot gate probabilities c=4pq
  for the miss and 2p for the hit. A hit adds x to D. A miss
  now leaves an **unforced positive pair**, with target 1+p
  and debt 1+W_f. Do not assume the pair is isolated.
* Otherwise k>0 and x is still free. Take a miss with probability
  q and a hit with probability p. A hit adds x to D. A miss
  leaves two positions with the same k forced members, target
  k+(2-k)p and debt (2-k)W_f.

On a miss fix x and all of R good. Clauses previously involving
x now require their old padding to hit. They hold on the sampled
data. The two other positions retain their earlier clauses.
The occurrence of a hit or miss is public, but the applicable
hidden row is not. Re-optimize after each test.

## 3. Payment and cutoff

For fixed Y, write r for the conditional miss probability. The
expected new debt plus one minus old debt equals 1-h2(r).
For r=0 this is immediate. For r=c it is the calculation in
Pivot gate, now putting one depth unit into pair debt in lieu
of immediate contraction. For r=q exactly W_f disappears on
either answer. The conditional mean is preserved in each case.
Subtracting the information about Y revealed by the answer,
h2(y)-E[h2(r)], leaves exactly 1-h2(y).

There is a cutoff detail beyond the single-pivot case. A component
on v remaining labels with any forced positions has minimum
max(1,k) and maximum v given Y. It can now have equal endpoints.
Before the next step immediately move a fully forced component
to Y **only if this status is public**. There is no need to
reveal any hidden force information to do this. In fact one can
leave all such components in place and use the following
modification instead.

Track the true sum of the conditional minima given Y and the
sum of sizes. Use their distances from the residual required
weight in the cutoff test. No endpoint is announced. For each
component of positive width (maximum minus minimum), its target
is at distance at least a fixed positive constant times its
width from both endpoints. Fully forced components have zero
width and zero debt. Consequently the expected total remaining
**width**, and hence the expected remaining debt, is O(sqrt(n))
by the same stopped martingale argument. For each fixed Y the
possible totals form the whole interval. Well inside it one can
vary a positive-width component with the others absorbing the
change, ruling out an identification leaf. The initial exterior
rounding is unchanged. A local move only changes the minima of
its own participants on each realized list, since earlier
assigned bits do not change.

There is no issue of an unbounded number of zero-depth steps.
Every selected test drops minimum height and each no-test
release permanently assigns new positions. The stop decisions
leak at most the entropy of one index. Components of zero
width do not have to be counted as errors.

## 4. Releasing or resolving the residual

For a triple, use the A_0 discharge at k=0. At k>0 put ones
in D and sample the others as independent p-bits. This attains
the stated conditional debt and mean exactly. For a pair do
the same when k>0. At k=0 take its labeled configurations
10,01,11 with probabilities q/2,q/2,p. The weight mean is
1+p and the entropy is W_f+q, leaving just p of the debt
unpaid. In all cases append the new bits to Y without making
D public. The gain in assigned entropy is their entropy
conditional on the old Y.

If no previous clause on either remaining member survives apart
from their positive pair, it is isolated and can be contracted.
More generally, suppose a proposed query includes a pair
position z and every possible D for the pair is contained
in {z} under the current law. Restrict to a hit by fixing z
defective. Assign the other bit as an independent p-bit.
For k=0 this pays exactly by the earned depth and for k=1
it saves one additional unit. The conditional target is 1+p
in either case. This uses a public choice of z. The public
family may have still more possibilities, but the selected
restriction has lifts for the entire hidden law. Keep any
old clauses on the other member when assigning it.

For instance, after repeated hits at x followed by a first
miss at b, only x can already have a forcing clause among
the remaining pair x,c. A later query containing x now pays
regardless of padding, with intervening tests permitted.
There is still a problem if the next contact uses c alone
from this pair. Arbitrary release remains available there.

Run python -B -m unittest test_switched_gate test_pivot_gate.
The tests enumerate small overlapping histories and check
weight identities. They do not verify the general transfer
or force the favorable resolution.
