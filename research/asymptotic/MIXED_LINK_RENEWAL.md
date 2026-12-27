# A renewable mixed-link history

Unreviewed diagnostic note with AI assistance.  This tests the most direct
lineage proposal following [the mixed-link barrier](MIXED_LINK_BARRIER.md).
It shows that mixed-Q discharges cannot be bounded by assigning each Q to a
distinct branch position.  It is not a counterexample to the conjecture.

## 1. The renewal

Start with a positive triple `xyz` and positive pendant pairs `yl` and `zr`.
Thus `x` is the private position of a skeleton-degree-two triple.  Keep two
free positions `b,c`.  In round i, on the query

    {x, a_i, b, c}

take a hit and retain that mixed positive four-set.  Then take a hit on the
singleton `a_i`, fix `a_i` defective, and delete the satisfied four-set.
The old triple and its two pendant pairs have not changed.  In particular
`x` is again private and `b,c` are free, so the same transition can be
repeated with a fresh `a_(i+1)`.

All R rounds are simultaneously feasible: take

    {y, r, a_1, ..., a_R}

as the defectives and every displayed remaining position as good.  The base
triple and pairs are positive, and each mixed Q is satisfied by its own
`a_i`.  There are `R+2` displayed defectives and `R+7` displayed positions.
Adding `2R-1` untouched good positions gives

    d = R+2,    n = 3R+6 = 3d.

The displayed history has the three base tests and two tests per round, or
`2R+3=2d-1` tests.  Once all `d` defectives have been fixed, exact cardinality
indeed determines the untouched positions to be good.

## 2. Consequence and limit

This construction permits linearly many high-debt discharges while reusing
one branch position and two free positions.  Therefore neither distinct
branch slots nor distinct auxiliary free slots proves that these discharges
are sublinear.  A successful selected-path proof has to use the alternative
misses, their accumulated credit, or information from the other branches of
the decision tree.

The history is only one feasible root-to-node answer sequence.  A lower
bound may choose a different answer, and the worst branch of a complete
decision tree can be much longer.  Hence `2d-1` here is not an algorithmic
upper bound and does not refute `T >= n-o(n)`.

## 3. Check

Run

    python -B -m unittest test_mixed_link_renewal

The test constructs the exact sets for fifty values of R, checks every
positive answer, checks exact density, and verifies restoration of the
active local state after every discharge.
