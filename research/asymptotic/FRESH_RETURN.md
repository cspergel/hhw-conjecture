# A waiting item paired with a fresh item

Unreviewed AI-assisted research draft. Use the inventory in
[Two partners](TWO_PARTNERS.md) and the singleton rules in
[Singleton projection](SINGLETON_PROJECTION.md). The terms
below are lower bounds on expected gains in that comparison.
The asymptotic problem remains open.

## 1. No charge on a test involving a fresh item

Suppose the actual query tests one member of a waiting group
x,b,c and one of a fresh group. Here x OR y was the original
positive test and y is assigned. Apply this rule before any
charged retirement. Assign both groups, projecting only the
remaining fresh pair on a miss. Reconsider y. Remove the old
counts of this operation, including any opening of a new group.
Earn .085 when testing x and .024 when testing b or c.

Indeed at fixed remaining exterior the allowed values of y
are either just one (defective) or both. In the former case
cancel the partner weight z. Write M=1+z, V=M^2, L=M+1,
U=V+L, D=B+z A, G=V+z U, H=M+z L, with A,B,T the divided
masses of Two partners. The two (input,hit,miss) rows are

    (A T, U^2-L^2, 2M L),
    (D T, G U-m L, 2M m).

Take m=z L for x or m=H for a companion. In particular y
good forces x defective, so contributes nothing to an x
miss but contributes M to a b miss. The subtraction uses
the unprojected mass, whereas the actual negative output
uses 2M for the isolated pair, by the pendant lemma. This
projection leaves all other clauses unchanged. The reference
hit probability is common to both rows. For the remaining
queries with a fresh member use the already paid cases and
openings of Two partners. Thus no charged retirement needs
a fresh member in the original query.

## 2. Private items in earlier positive tests

Take a set S of h unlinked padding items tested now. Suppose
there is a nonempty set E of at most n assigned items disjoint
from this query and the partner y. Require that

* E contains no waiting partner,
* S union E is a positive clause, and
* every clause meeting E contains all of S.

Other occurrences of the padding are unrestricted. The
following tests earn .0005, replacing their earlier counts.
Here t,u are unlinked and b can be either companion.

| Test | S | n |
|---|---|---:|
| x,t | t | 4 |
| b,t | t | 2 |
| b,t,u | t | 5 |
| b,t,u | t,u | 8 |

To see this, hold fixed all assigned values except S, E and
the c additional pads (c=0 or 1). For any fixed additional
pad pattern, a zero pattern on S has available E mass at most
M^e-1 for e=|E|. If it is feasible then all nonzero S patterns
allow every E value. This uses monotonicity outside E and the
last condition above. Hence the all-zero fraction for S is
at most (M^e-1)/(M^(e+h)-1), increasing with e. Monotonicity
also bounds the fraction with all additional pads zero by
M^(-c). Thus all padding vanishes with mass fraction at most

    q=(M^n-1)/[(M^(n+h)-1) M^c].

This concerns the supporting word sums before the current
test, independent of any assumed distribution on actual pads.

For (i,j,k,l) use (A,U,L,L) or (B,V,M,M) for b. For x
use (A,U,L,2M) or (B,V,0,0), projecting the remaining pair
on a miss. In each test use the rows

    (i, j-k q, l q),     (i, j, 0)

for both possible group types. The inequality is affine in
the vanishing fraction. This proves the intermediate cases
with one common prediction.

There is a further rule for the query b,y itself. Use the
conditions with S={y} instead, allowing this partner as S,
n=5 and E still unlinked. Earn .05. Redraw y and E. The ratio
w of the two exterior masses at y defective versus good is
at least z M^5/(M^5-1), possibly infinite. Guarantee a hit,
using 2(V-M+w U) against B+w A. Again it suffices to check
the endpoints. All these rules retire the selected group.

## 3. Checks

Run python -B -m unittest test_fresh_return test_two_partners.
As in Singleton projection use log2 odds in [-24,4] at step
1/128. Clearing positive denominators, the hit numerators
are positive sums since j>=k coefficientwise and the difference
of denominator and numerator of q has nonnegative coefficients.
All output polynomials have exponent width at most 11 (the
largest degree is 12 with zero constant term). Inputs use
the same log convexity and upper T bound as Two partners.
The endpoint factors 1.063, 1.018, 1.0011 and 1.039 cover the
respective gains, the chord factor below 1.00045 and relative
power errors below 10^-12. The tests also sum words directly
on small examples. On either tail retain assigned values,
use prediction one half and assign directly without projection.
Each full group mass exceeds eight times its input as in
Two partners. This alternative on the tails does not need
a guaranteed hit. All operations change boundedly many items
and retain the public mean and stopping conventions. The
checks do not establish the global entropy argument.
