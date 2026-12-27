# A two-step barrier for mixed-link prices

**Correction.** Section 2 is conditional on its miss lines. The
[two-arm examples](PAIR_REDUCTION.md) violate the proposed coverage,
so the .178 debt cannot be asserted uniformly for this menu. The
telescoping identity in section 1 is independent of that calculation.

Unreviewed diagnostic note with AI assistance.  This sharpens the finite
reduction in [Padded branch creation](PADDING_REDUCTION.md).  It gives a
better price for its mixed triple and proves that changing a static link
price cannot by itself pay both creation and later discharge.

## 1. Conserved high-end debt

Let a positive overlay link have endpoint price `(H,L)`.  Creating it on a
real hit, with no other state change, has endpoint excess

    creation:  H-1,  L-1.

If a member occurring only in that link is later fixed defective, the link
is deleted and the real answer is positive.  The excess is

    discharge:  (3-2B)-H-1,  1-L-1.

Adding the two steps eliminates H and L:

    high total = 1-2B = .3884838272...,
    low total  = -1.                                      (1)

Thus moving price from discharge back to creation cannot remove the high
debt.  A full miss at creation or a path-dependent later payment is essential.

## 2. Optimized mixed triple

For one branch position and two free items, the conservative creation miss
has endpoints `(1.900,-.406)`.  Give the positive triple overlay

    H=1.210,  L=0.

Its creation hit has endpoints `(-1,.210)`.  The paid roots satisfy

    1000/1210 > 1900/2306.

The other width-three class has an even cheaper miss.  The product mass of a
positive triple easily permits H=1.210.  The later fixed-member debt falls to

    2-2B-1.210 = .1784838272... .                         (2)

The price is close to the largest value allowed by the first miss comparison:
the exact conservative ceiling is `2306/1900 = 1.213684...` when the upper
endpoint `B<=.306` is used.

## 3. Why the mixed four-set stays at one

There is a boundary family with two branch positions in the same two-triple
component and three additional free items.  If both triples disappear on a
full miss, the residual ordinary-path calculation has high excess

    -0.647 + 3B >= .270... .

It is positive at the golden B.  A mixed four-set creation hit with H>1 is
also positive at the high endpoint.  Therefore these two actions cannot
cover that history with any H>1.  The paid static Q price remains `(1,1)`,
and its later fixed-member debt remains `1-2B`.

This is a barrier for this local hit/full-miss menu, not a counterexample to
the conjecture.  Private inspections, omitted-hit comparison laws or a
lineage payment could still use information outside the two static steps.

## 4. Checks

Run

    python -B -m unittest test_mixed_link_barrier test_padding_reduction

The test verifies (1), both optimized overlap margins, the terminal masses,
the residual debt (2), and the two-triple five-item obstruction to H>1.
