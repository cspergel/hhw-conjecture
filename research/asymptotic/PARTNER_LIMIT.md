# Bracketing the loss on the own-partner pair

Unreviewed AI-assisted research draft. For the flat rule of
[Partner next](PARTNER_NEXT.md) replace .014 by **.0124**.
For that particular supporting inequality even **.0121**
does not suffice. This concerns a local method and leaves
the asymptotic problem open.

Use the fixed prices of Two partners and only three paths
for b OR y. These are a miss, a direct hit and a hit with
x projected. Include no further depth or other projections.
For exterior mass ratio w at y defective versus good, the
input and the three outputs are

    B+w A,     2M,     2(w U+z M),     4(w V+z M).

For sufficiency use the same reference triangle as Partner
next on the two rows for w=z and infinity. Redraw y only,
so those endpoints suffice. Run python -B -m unittest
test_partner_limit test_partner_next. On log2 odds from
-3 through -2 use spacing 1/256 and factor .99147. On
the remainder of [-24,4] use 1/64 and .992. All output
polynomials have width at most three, so the chord factors
are below 1.00001 and 1.00014 respectively. The margins
cover power errors as before. Use direct assignment on
the tails. This improves the cost independently of the
zero-cost follow-up rules.

For necessity in this comparison even redrawing the entire
assigned exterior may fail. Set z=.18046. Use the positive
pair tree of [Price conflict](PRICE_CONFLICT.md) with
neighbor leaf counts 0,2,2,2,2,3,3 and no extra leaf at y.
Thus w=z+P with P the product over the listed k of

    z / (z+(z/M)^k).

It gives w about .270774. Divide each whole output sum by
the whole input sum. All three ratios have log2 below
-.0121, so no reference mixture meets that factor. The
test uses downward bounds on both input prices and an
upper bound on the final logarithm. No reachability or
decision-tree upper bound follows. In particular, looking
at the next actual query as in Partner next changes the
allowed outputs.
