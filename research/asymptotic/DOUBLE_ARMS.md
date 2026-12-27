# Extending two arms without a new charge

Unreviewed extension of [Paying the third leaf](THIRD_ARM.md).  It pays the
specific remaining example there, and in fact permits either of the two
private leaves to be extended arbitrarily many times.  It does **not** pay an
arbitrary query touching the resulting component, so it does not close the
global argument.

## The family

Let `E(i,j)`, for `i,j >= 1`, be a positive triple with disjoint positive
paths of `i` and `j` edges attached at two different triple positions.  Thus
`E(1,1)` is Z.  Give it endpoint prices

    H(i,j) = i+j+1.324,
    L(i,j) = .40(i+j)+.20.                         (1)

These agree with the revised Z price in [THIRD_ARM](THIRD_ARM.md).  Suppose a
query contains the far leaf of the first arm and a free item.  Answer with the
positive pair on those two items, ignoring any other padding.  The output is
`E(i+1,j)`.  In the local inequality of [Smooth inventory](SMOOTH_INVENTORY.md)
the excess at the low and high endpoints is respectively

    .40 - 1 = -.60,       1 - 1 = 0.

It is therefore paid for every smoothed weight.  The same rule extends the
second arm.  In particular the outside-leaf-plus-free query left open in
THIRD_ARM is paid, and repeating that move never leaves the shape family.

This is a subset hit: the required pair certifies the real positive answer,
so arbitrary additional queried items cause no difficulty.  The operation
adds one clause and one slot, hence retains the bounded-increment property.

## Terminal mass for every length

Write `A_m(r)` for the probability that a path of `m` new vertices is
positive, conditional on its root bit being `r`.  Put
`F_m(r)=2^m A_m(r)`.  At the golden probability
`p=(3-sqrt(5))/4`, `q=1-p`, each coordinate, and therefore every linear
combination of the two coordinates, obeys

    F_(m+2) = 2p F_(m+1) + 4pq F_m.                (2)

Here `2p+4pq=1`.  For fixed `j`, the normalized mass
`2^(i+j) Pr(E(i,j))` is a positive linear combination of `F_i(0)` and
`F_i(1)`, so (2) says that every value with `i>=3` lies between the preceding
two.  Its minimum over `i>=1` is therefore attained at `i=1` or `2`.
Applying the same argument in `j` reduces the infinite family to

    (i,j) in {(1,1),(1,2),(2,1),(2,2)}.

Direct exact rational lower checks at `p=0.190983` show for these four cases

    Pr(E(i,j)) > 2^(-(i+j+1.324)).                 (3)

The true golden probability is larger, and the event is increasing, so (3)
holds there.  This proves the terminal product comparison for every pair of
arm lengths, not merely for a finite experimental range.  The components
have maximum degree two, apart from the size-three clause already permitted
by the inventory argument.  Their prices have the same slopes `1` and `.40`
used by the unbounded path calculation, so the layer, mean and stopping
arguments are unchanged.

## Check and remaining obstruction

Run `python -B -m unittest test_double_arms test_third_arm
test_smooth_paths test_smooth_inventory test_packets`.  The new test checks
the endpoint inequality, the four rational base masses, the recurrence
identity at the golden point, and an explicit grid through arm length 60 as a
falsification check.

This removes one repeatable source of unpaid contacts, rather than proving
that their total is sublinear.  Queries touching an internal arm vertex,
mixing this component with another live component, or touching a leaf with
no free queried item may still require the `.844` fallback.  Those are the
next cases; the result remains conditional and is not a solution of the
asymptotic Hu--Hwang--Wang problem.
