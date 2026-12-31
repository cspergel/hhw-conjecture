# Higher defective counts in a linked block

Unreviewed AI-assisted research draft. Complement to
[Five choices](FIVE_CHOICES.md). This is a separate lower
bound at a denser population. It need not improve the
ordinary count near the asymptotic cutoff.

Consider disjoint blocks of six items with positive rows
012,345,03. Let E(z) count arbitrary exterior possibilities
by number of defectives. Impose total D. Independently choose
a reservation target j from 0 through 4 for each block. If
m_j blocks have target j, the remaining height is at least

    log2 [z^D] E(z) product_j P_j(z)^m_j

when the coefficient is positive. Coefficients of the P_j
from weights 2 through 6 are as follows.

| j | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| 0 | 5 | 14 | 14 | 6 | 1 |
| 1 | 2 | 12 | 18 | 10 | 1 |
| 2 | 0 | 4 | 20 | 16 | 1 |
| 3 | 0 | 0 | 16 | 24 | 1 |
| 4 | 0 | 0 | 0 | 32 | 1 |

### Proof

With i<j labels reserved defective in an active block give
each possible weight virtual mass P_j's coefficient divided
by 2^i. Once i=j move the block into the exterior, using
actual possibilities. Start target-zero blocks there.
Maintain real candidates with every orientation consistent
with the reserved labels and original local rows at each
positive-mass weight. We may discard zero-mass weights.

If a query touches an unreserved label in an active block,
reserve one such label defective and take a hit. This suffices
regardless of other query members. At intermediate steps
the mass halves. At completion it at least halves, since
the minima of the remaining orientation counts over all
choices of j reserved labels are

    j=1   1 6 9 5 1
    j=2   0 1 5 4 1
    j=3   0 0 2 3 1
    j=4   0 0 0 2 1.

These are enumerated by test_forest_clocks.py. At every
earlier stage every allowed nonfull weight has at least two
orientations. A query hitting a previously fixed defective
can simply hit without changing mass. Other exterior-only
queries split the mass exactly, so retain the larger branch.
At a leaf every still active block must be full, otherwise
orientation ambiguity remains. Such a block contributes at
most one. The exterior possibility is unique, proving the
bound.

### Consequences

At D=4m with m blocks and no exterior, take target one
throughout. Assign block weights 2 through 6 in proportions
(37,249,421,263,30)/1000, of mean four. Rounding to exact
weight costs only bounded changes, for instance by using
weight four on the remainder after whole thousands.
The multinomial exponent including the virtual multiplicities
exceeds 5.418m-O(log m). Ordinary leaf counting gives at
most 5.202m bits by evaluating P_0(z)^m/z^(4m) at z=1.5115.
This is a linear improvement over the information bound.

At D=5m target four gives at least 5m tests, by taking every
block's weight five term. This does not presuppose that every
block has that weight. At D=2m the same target gives zero
mass and no bound. These limitations matter when choosing
the target.

Run python -B -m unittest test_forest_clocks.
