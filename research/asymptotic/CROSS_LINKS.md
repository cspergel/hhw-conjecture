# Where a query can still escape the linked-arm rules

Unreviewed AI-assisted draft. Use [Boundary policy](BOUNDARY_POLICY.md)
from the start, with the same prefix, cutoff and entropy comparison.
These are local sufficient rules. They do not prove that the total
remaining loss is sublinear.

## 1. Two components

A component here is an ordinary entry of the new inventory or a
pending link. The triangle has already been cleared. Use no other
open gates in this statement. Assigned padding is arbitrary.

If a query touches at least two components and one of them is a
link, a private hit is paid except possibly in the following cases.
There must be exactly two components, no free items and just one
position tested in each. In a link it must be one of c,d, the
two triple members away from both the paths and the joining pair.
The second position may be

* c or d in a second link,
* b or c in an ordinary A_m with 1 <= m <= 100,
* an endpoint of P_2 or P_4, or mask 2 of (5,9,14).

In particular a link path end with **any** second component works.
For two ordinary components retain [Two contacts](TWO_CONTACTS.md)
with the extended length range. Its long A,A cases at lengths at
least eight can instead open a link. No disjointness between old
padding and old observations is required.

To prove the list, use the earlier private rules on three components,
on two with a free bit, and on individually paid submasks.
The remaining link masks are C (one of c,d), Z (one of the two
path ends), T (both c,d). Take the coefficientwise maximum of the
miss counts within each class separately. Subtracting the product
of these upper bounds from the product of total counts gives a
lower bound on the hit counts at every weight. Use it only for
certifying a score. One can always use the actual hit counts
by the all-tilts comparison in [Collisions](COLLISIONS.md).

The homogeneous floors for two copies are -.19, .25 and .42 for
C,Z,T respectively. For ordinary masks the floor is -.42 for E
of Two contacts and -.25 for the other 250 records. In fact
outside A,J,E,B,G it is .19 with eleven exceptions. The product
inequality pays a mixed hit whenever the two floors sum to at
least zero. For C against those eleven exceptions and Z against
E the code checks the mixed polynomial directly at the joint
target and price. This covers every pair stated above.

## 2. At least two free positions

With any assigned padding and at least two free positions the only
case left by these rules is a **single endpoint of P_2 with exactly
two free positions** and no other pending position. Even this
case works without assigned padding by the original exact menu.
If there are no components just assign the free positions tested
as independent p-bits and observe the real answer. For two or
more components use the earlier private rule. For one link the
only new test needed is C with exactly two free positions.
For ordinary masks check each free count starting at two until
a private hit works. A real-answer rule is never used on a
proper subset. The small masks are exhaustive after pruning
private hits. Long masks use the private hits and symmetries of
Two contacts. For instance an arm containing both an off-path
member and the end already has a private hit.

## 3. Lifting a split to arbitrary assigned padding

Here is the underlying sufficient condition. Suppose a paid
exact test uses a random split with miss probability r. It
assigns everything involved on a hit. On a miss it assigns
everything or makes a specified public reduction leaving a
pending entry. In the latter case the reduction must still be
legal when the assigned padding misses. Suppose assigning the
involved inventory without testing costs at most delta at the
prescribed mean. Then the same test with any assigned padding
is paid if

    1 + log2(1-r) >= delta.

Condition on the old hidden list Y. When the padding misses,
use the original split, with its mean identity. When the
padding hits, assign at the original total mean by the release
rule, including independent p-bits for any free participants.
In this case the answer is a hit. Reveal the actual answer
only. On a hit use the whole observed OR as a public condition
among assigned bits. Do not impose the narrower hit. On a miss
all padding positions are publicly good. In our one retained
case a miss just deletes three goods leaving P_2.

Indeed let u be the public probability that the padding misses.
The loss of entropy of Y is the mutual information with the
answer. It equals

    h2(u r) - u h2(r) <= -(1-u) log2(1-r)

by predicting a miss with probability r. The case r=0 is
immediate. Entropy of the newly assigned bits given Y and
the answer is at least the corresponding average in the two
rules. This uses concavity if two draws give the same answer.
The exact split therefore pays on the first part, while the
second has at least (1-u)(1-delta) to cover the information
loss. No indicator of which part applied has to be revealed.
Both draws have the required mean conditional on Y. All
post-test pending inventories are public given the answer.
This preserves the martingale and entropy arguments of Pending.

Use r <= .48 and delta=.028 for links, or r <= .43 and delta=.176
for ordinary components. On A_1 with b or c and two free items
the negative branch retains P_2 as above. In all other lifted
cases both answers assign everything involved.

## 4. Reproduction

From this directory with Python 3.10+ and assertions enabled run

    python -B verify_cross_links.py
    python -B verify_link_padding.py
    python -B -m unittest test_cross_links

The first replay processes 4,412 held variants and 3,655
standard links. It checks 24,201 homogeneous floors and
96,804 direct mixed tests. The second checks 16,134 splits.
The unittest module includes the weaker floor for the eleven
ordinary exceptions, the catalogue size, representative links
and the full ordinary padding loop. That loop reaches 269
private hits, 14 assignment splits, two reductions to P_2
and the two reflected masks of the single exception.

The arithmetic is that of Boundary policy. For the split
bound use the unnormalized miss numerator in the two-point
interpolation, with a 10^(-10) safety gap before division.
The mean errors below 2 times 10^(-12) on each coordinate
suffice since the endpoint miss indicators and the bound
are in [0,1]. The small reduction uses the larger guard of
Pending. No mixed comparison in this replay uses more than
412 positions. The unrestricted stopping argument still
uses the larger cutoff from Long join.
