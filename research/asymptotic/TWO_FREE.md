# Two free positions suffice even with assigned padding

Unreviewed AI-assisted research draft. Use the inventory below from
the start of [Cross links](CROSS_LINKS.md). No other gates are open.
Every query containing at least two free positions now has a paid
response, even when the other positions include old assigned data
and pending components. Here free means still unassigned with no
constraint. In particular this does not apply to two arbitrary old
positions with uncertain values.

The rules of Cross links on several components and all the exact
local rules of [Boundary policy](BOUNDARY_POLICY.md) remain available
in the sense of coverage. The actual probabilities can change.
The result does not bound the frequency of costly contacts with
zero or one free item.

## 1. A second price for a short path

Keep the original mean 1/2+4p for the initial ordinary triples.
Allow the same physical triple at M=1.30 and H=1 on later creation.
Use the latter in the small menu, except that a move from an initial
triple can use the original parameters for a triple successor.
Use M=1.841 and H=2 on A_1. Give P_2 two possible prices.

| Entry | M | H |
|---|---:|---:|
| Main | 1.58021 | 2.13161 |
| Other | 1.73120 | 2.20681 |

These are publicly distinguished entries. Default to Main when
creating P_2. In the exact small menu for b or c on A_1 with one
free position use Other for a P_2 successor. A move from Other
can itself use Other for a P_2 successor. Never exchange the
entries at no cost. In particular use the current M,H when
releasing or combining components. The old gate openings that
require the initial mean cannot be used unchanged at M=1.30.

All changed targets are strictly interior. Keep the .176
ordinary release bound, the .028 link bound, and the cutoff
1000. In the extension of A_0 the new A_1 target still brackets
the input plus p with the miss target 1+p. In the extension of
A_1 use 1+2p on a miss. At A_2 the miss can use 1+1.30.
The remaining changed bracket at A_3 uses 1+1.841. Prices
cancel in these extensions as before.

## 2. Resolving the last mask

Consider the exact query on one endpoint of P_2 with two free
bits and any assigned padding. Use a public mixture independent
of the hidden list Y. Put t=.816958, m=M(P_2)+2p, h=H(P_2).

* Low. Assign the entire path and both free positions. On each
  allowed labeled word of weight w put mass proportional to
  p^w q^(5-w) t^w. Observe the actual answer including the
  padding. Count no net gain from this test since its one unit
  can pay for the full answer entropy.
* High. Impose a hit of the three selected unassigned positions
  alone. This turns the path into A_2 with its triple at the
  selected endpoint. Keep that component pending and earn one.
  Ignore all padding on this branch.

For Low let Z be the sum of the displayed masses before normalization,
a the resulting mean and x=log2 Z - a log2 t. The counts at weights
0 through 5 are 0,1,5,8,5,1. For High put b=2.42476 and
y=1-H(A_2)=-2. The check gives a<m<b for each entry. Choose
Low with probability (b-m)/(b-a). The price comparison is

    [(b-m)(h+x) + (m-a)(h+y)] / (b-a).

It exceeds .000073 for Main and .118 for Other. No entropy of the
public coin is credited. Low adds the entropy of its draw given
the old data before subtracting the answer entropy. High just
changes the debt and earns the test. Averaging cancels the linear
terms in the debt because the mean is m. This explains why Low
can use a mean below m. The full logical family has no publicly
imposed weight on these slots. On either choice the conditional
total target is preserved in expectation over the coin and draw
for every Y. This is precisely the bounded-increment condition
in Pending.

The comparison can keep the smaller margin as a local credit
each time the mixture is used. This bound applies to the actual
test above, not to a negative answer on a subset. In particular
the two free bits must be the only free participants on this
move. When there are more, use the larger menus instead.

## 3. Verification and transfer

Run the earlier checks as well as

    python -B -m unittest test_two_free
    python -B verify_two_free.py

The mixture uses the directed log and rational mean calculation
in Pending, subtracting the automatic test unit in exact on Low.
The two gaps exceed .1. The error bounds there (below 10^(-10)
per coordinate) are ample relative to the margin, including
roundoff in p. The old P_2 price fails this particular mixture.

The 198 small rows recheck both versions of the path and triple
and all short components that could create them. The long menus
for arms from length six and paths from length seven have no
changed pending successor apart from the separately checked
extension brackets. For two or more free items use the full
ordinary padding loop with the new main prices. It reaches the
same two reflected skips, covered by section 2. The additional
loop checks the initial triple and Other separately. All other
link-local tests are unchanged.

The products for three components or two with a free bit are
checked on all changed positions. Of 2,495 unordered ordinary
pairs involving a changed or initial entry, 2,185 have a private
hit, one uses the 1/8 prediction of Two contacts (E with D on
two Main paths), and 309 fall under the previous exception list.
For contacts with links, repeat the homogeneous tests with the
floors of Cross links. The two required direct cases are now C
against the end of A_1 and Z against the endpoint of Main.
The second command checks each on all 8,067 held link entries.
All standard link openings and conversions still use the same
parameters since they open on lengths at least eight.

With no component, take the private hit on six free positions when
available. Otherwise assign the tested free positions independently
and observe the answer. For a single component use the preceding
checks. With more components use the earlier private hit on
two components and one free bit. This proves the claimed coverage
subject to the earlier local-to-global comparison lemmas.
