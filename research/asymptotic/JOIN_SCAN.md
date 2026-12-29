# Keeping a pair of components after a hit

Unreviewed AI-assisted research draft. This finite scan uses the
56-arm table of [Narrow](NARROW.md) with [Two contacts](TWO_CONTACTS.md).
Its remaining cases are specific to this menu. They do not establish
a lower bound on the costs of other policies.

## Inserting a join

At one of the 1,657 listed exceptions, take a private hit on
the two specified positions. Arbitrary extras are allowed.
Impose the positive pair as a public restriction. This earns
one depth unit and makes one connected component, called a join.
Keep all positions pending with mean equal to the sum of the
two means and price equal to the sum of the two prices plus
one. Thus its debt drops by exactly the earned unit. The
comparison makes no assignment and does not condition the old
list. This works after any delay. Do not count the join as
ordinary under Narrow.

One can wait for another query touching this component while
making other moves that leave it intact. In particular a private
hit elsewhere may ignore its labels. At release it costs at
most .41 by the no-test check below. This is a relatively
expensive fallback. The choice of joining instead of ordinary
release must precede any observation made while waiting.

## One further contact

Consider an informative query of positions in the join plus
j free items, with no other positions. A private subset hit
works even with further positions. If j>=6 use the six-free
rule without disturbing the join. For the rest the following
finite statements hold.

* Every such query with at least four positions from the join
  has a paid response.
* With three positions, the only cases not covered are in
  the joins of A_1 with A_1, A_3 or A_5. They have at most
  one free item.
* In 218 of the 1,657 joins every such query is covered.

These statements allow projecting an isolated pair on a miss.
Apart from the six-free rule, the selected response here
assigns the entire join. Free positions outside a selected
private subset stay free. Other contacts such as arbitrary
assigned padding on a two-answer move remain outside the claim.

## Polynomials and verification

At fixed weight count all words satisfying the two old
components, then subtract the product with both joined
positions good. For a negative test do both operations with
the selected mask fixed good as well. This gives rem in
verify_join.py. Convolution with the binomial coefficients
incorporates free items in the total. Padding the negative
polynomial with trailing zeros fixes them all good on a miss.
The difference gives the hit polynomial.

On a miss first remove the fixed goods from every clause
and discard duplicate and nonminimal clauses. Each isolated
pair contributes 2x+x^2 to the count polynomial before
projection, where x records one defective. The reserved
defective and spare contribute x+x^2 after projection.
Multiply this last polynomial by two for the earned unit of
depth. Thus project multiplies by (2+2x)/(2+x) once per
isolated pair using exact integer division. All the projections
are on disjoint labels and the outside positive constraints
are increasing. The depth factors are constant on that branch,
not hidden orientation entropy.

Use the ordinary two-option comparison of Pending. For a
single branch draw proportionally to tilted product weights,
allowing the projection bonus just described. The function
pay uses the two bracketing points from Collisions on one
polynomial, or proposes two tilts around the minimum of the
larger log mass when two answers are available. Check both
polynomials at both tilts in the latter case. Any two rows
bracketing the target with the required interpolated height
are enough. Publicly choose between them independently of
the old hidden data. The free count is at most five and
there are at most 118 old positions. The error margins use
mean separation 10^-8, product gap 10^-7 and score magnitude
at most 20 with the same rational log calculation. Release
uses no earned query and the full polynomial with .41 allowed
loss. Its bracketing check also puts the mean strictly inside
the feasible interval. The finite table gives uniform positive
interior margins, sufficient for the cutoff argument.

Enumerate masks by increasing cardinality. If a mask is paid
privately at j, skip it and all supersets at larger free
counts too. For a new mask the smallest such cap among its
immediate submasks suffices. A missing submask is already
pruned or contains an entire positive clause. Real two-answer
success never prunes supersets.

Run python -B verify_join.py for the full scan, optionally
with --output to save the exception triples (zero-based join
index, mask, free count) as JSON. The order is combinations
with repetition of A_1 through A_56 and P_2, followed by
(P_4,B) crossed with (A_1,P_2) in that order. Use mask 2
for b or the B position and mask 1 for path endpoints.
The first component occupies the low bits.

The replay gave 115,167 private successes, 19,405 further
two-answer attempts and 5,296 unverified rows in 1,439 joins.
For three positions the leftover masks are 76 and 196 at
index 0 with j=0 or 1, 76 and 580 at index 2 with j=0,
and 76 and 2116 at index 4 with j=0. Only the certified
successes are used. The counts can depend on numerical
proposals. Run python -B -m unittest test_join for independent
small polynomial and projection checks.
