# Following a link between two long arms

Unreviewed AI-assisted research draft. This extends [Narrow](NARROW.md)
using a different table from [Join scan](JOIN_SCAN.md). The main
benefit is a closed list of local rules for two linked arms while
both lengths stay in a specified interval. There is an explicit
cost for leaving the interval or releasing early.

## Statement

Write A_i for the positive triple x,b,c with a path of i positive
pairs attached at x. Use the ordinary inventory below, from the
start of the terminal comparison. For 14 <= i,j <= 100 a query
touching b in each of two A components can be answered by imposing
the positive pair on these b positions. Exchange b,c in either
arm as needed. This private hit works with any additional query
positions. Call the resulting component L(i,j). It carries the
sum of the targets and the sum of the prices plus one. The change
is paid exactly by the earned test. The total height comparison
and the hidden-data convention are those of Pending.

At L(i,j) one may wait through intervening operations that leave
it untouched. Every exact test meeting the component and any
number of free items alone has a paid response, subject to the
following boundary provision. A path end tested with one free
item can change its length k to k+1 or k-2. When a miss would take the length
below 14, use the boundary policy of section 3 instead, at
cost at most .025 before the test.
All other menu responses either assign the component, leave it
intact, or stay inside the interval. An arbitrary early release
costs at most .025 while inside. The cost is per component,
not per step.

## 1. Ordinary inventory

Use Narrow except for these rows, with all constants exact.

* Extend A to 100. For k from 14 to 100 use H=k+1,
  M=.618k+1.270, except use .618k+1.550 at 98 and
  M(A_98)+1-p at 100.
* Extend P to 42. For k from 14 to 42 use H=k+.311
  and M=.618k+.700.

The A end extension of Pending now stops at 100 instead of 56.
For b plus one free bit at A_k allow the negative option of
retaining P_(k+1) through k=41. It just deletes two goods and
leaves the path starting with c,x. The changed check for k=13
is included. No short menu uses a newly priced component with
14 or more clauses. The other unchanged path rows use only
shorter paths on their reductions.

The earlier coverage of ordinary groups is retained. For the
modified long rows only the previously unpaid singleton masks
need product tests, since all other masks already have a private
response. Thus this statement asserts coverage without claiming
the .001 bonus on every selection. The two-contact exception
list uses the longer index range. The sufficient release bound
for ordinary components is still .176.

## 2. Menu after the link

Write c,d for the two unlinked triple members off the paths
and e,f for the two path ends. Call these the four specified
positions. An entry below may be used on a subset only for a
private hit. The response assigns both sides of the link,
including any free positions selected for this response.

* Private hit on any single position outside the four.
* Private hit on any two of the four except cd.
* Private hit on cd with one free item, c or d with three,
  or e or f with two.
* Exact observation on c or d with zero, one or two free items,
  on cd without extras, or on e or f without extras.
* Exact extension on e or f with one free item as in section 3.

These cover all indicated local tests. A mask with three of
the four specified positions already contains a paid pair.
Additional padding is harmless in the private cases only.

For all but extension, count words in the two arms independently
then subtract those with both b positions good. For a negative
outcome require all selected positions good in both products.
This is rem in verify_join.py. Subtracting this negative
polynomial from the total gives the hit words by weight.
The checks use the Pending two-option calculation with no
further projection. The roles of public branch selection and
hidden drawing are unchanged.

## 3. Exact extension and boundary policy

At end e of length k test e and a fresh free bit. On a hit
append the fresh bit on the path. On a miss remove two goods,
fix the preceding neighbor defective, and delete the two pairs
it satisfied. No other clause is changed. The link is retained.
With the other side of length l unchanged, the target equation
is exactly the one for A_k alone, since M(A_l) cancels.
The two prices differ from the ordinary calculation by the
same constant H(A_l)+1. The payment on a miss uses a+2B=3
in the notation of Pending. At k=100 take only the miss.
At 16 through 99 mix according to the checked bracketing
means. There is no limit on how often a path can be revisited.

For k=14 or 15 when this extension is requested, the simple
boundary policy is to release L(k,l) **before** the test.
The actual query can then be reconsidered. This is counted
once at the early release bound. No assertion of a free
extension through that boundary is needed.

## 4. Other simultaneous contacts

The product certificate gives these homogeneous lower scores
for the four specified positions. Here r counts equal copies
and j counts free bits shared across them, as in Narrow.

| r | j | score at least |
|---|---|---:|
| 1 | 3 | .001 |
| 2 | 0 | -.18 |
| 2 | 1 | .10 |
| 3 | 0 | .14 |

For all choices of the specified position use the coefficientwise
maximum of the four miss count vectors as a common upper bound.
It is bounded by the total counts. Thus the artificial hit
polynomial is no larger coefficientwise than any actual one,
so its uniform log mass bound suffices. The minimum argument
of Collisions obtains the exact target on actual hit words.

Consequently three distinct ordinary or linked components,
or two with a free item, always suffice for a private hit
provided only these inventories are involved. Positions already
paid individually need no product bound. One linked component
and an ordinary untouched A_0 also work, since the latter
has homogeneous score at least .194 for r=2,j=0 and the
average is positive. Other arbitrary mixed tests, including
two links alone, are not all covered here.

## 5. Arithmetic and stopping

Use cutoff distance 1000. The largest product here involves
618 slots. The maximum charged size is fixed, independent
of n. Bracketing the release law puts every target strictly
inside its interval. Finiteness gives a positive uniform
margin. Every admissible weight between the minimum and size
exists by increasing constraints. Thus the stopped martingale
and entropy proof of Pending applies with the larger constants.
The changes affect only the terminal comparison.

The following commands use Python 3.10 or later without third-party
packages. Run them alongside the earlier Narrow and Two contacts
tests. The large loops are separate from unittest discovery.

* python -B check_long_inventory.py checks 6,641 local rows
  in the extended range, the altered row at 13, the extension
  targets, fallback estimates and 25,404 two-contact checks.
* python -B verify_long_envelope.py checks all 3,828 unordered
  length pairs, including the release and exact cases. For
  internal path vertices split the counts of each arm by the
  bridge bit. In each class take the coefficientwise minimum
  of the hit counts over internal vertices. Convolve the
  bridge-good minimum with the other arm requiring its bridge
  bit defective, and the bridge-defective minimum with the
  other arm unrestricted. Their sum is a lower polynomial
  for every one of those tests. Check x and b separately on
  both sides. verify_long_join.py is the slower direct version.
* python -B verify_long_product.py checks 15,312 homogeneous
  bounds. python -B -m unittest test_long_join compares small
  samples of the moment calculations and the lower envelopes.

For exact_row the integer moments at x=P_num t_num and
y=Q_num t_den use a homogeneous Horner recurrence. For r
copies multiply the total masses and subtract the all-miss
mass, forcing every extra free bit good in the latter.
The product rule gives the first moment. The calculation rounds
the mean down by less than 2^-64. Direct fixed-point log bounds
are as in Pending. At most 618 product factors change by
relative error less than 6 times 10^-19 each on replacing p
with its proxy. The direct nonnegative word sum therefore has
relative error below 10^-15, even when evaluated by subtraction.
The resulting mean error is below 2 times 10^-12 and the
score error below 10^-10, including the target proxies. The
checks require mean gaps above 10^-8 and signed interpolation
numerator above 10^-7 with absolute scores at most 20.
The unnormalized interpolation error is below this margin
even using a span of 618. See Collisions for the two supporting
lines argument.

This verifies finite inequalities. It neither bounds the
number of short arms reached nor removes the need to handle
assigned padding on nonprivate tests.
