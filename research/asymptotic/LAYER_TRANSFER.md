# Fixed-weight counting for positive rows of size at most three

Unreviewed AI-assisted research draft. This gives the counting
step of [Forest clocks](FOREST_CLOCKS.md). Related graph
polynomial results appear in [Wagner, Corollary 3.3 and
Examples 4.4-4.6](https://arxiv.org/pdf/0803.1659#page=9).
We give a direct proof for the incidence restriction needed
here. No priority claim.

## 1. Log-concavity

Each label belongs to at most two rows. Rows have one to
three labels, each required positive. Include all n labels,
even unused ones. Let a_j count satisfying sets of size j,
and P(z)=sum a_j z^j. Then

    a_j^2 >= a_(j-1) a_(j+1).

Compare ordered pairs of satisfying sets with the same union
and intersection. Color their symmetric difference red and
blue by membership. Each row missing the intersection must
contain both colors among its labels in the difference. If
there are fewer than two such labels both counts vanish.
Otherwise decorate that row by choosing an oppositely colored
pair. There are exactly one or two choices according as the
row has two or three labels in the difference. The product
of these numbers is independent of the valid coloring.

Fix the chosen pairs before coloring. Their multigraph has
degree at most two. Valid colors alternate on paths and
cycles. Odd cycles give no colorings. Even-order components
balance and each odd-order path, including an isolated label,
contributes an independent imbalance of plus or minus one.
The central binomial coefficient dominates the adjacent one,
so imbalance zero occurs at least as often as imbalance two.
Sum over decorations, cancel the common multiplicity and sum
over unions and intersections. This proves the inequality.

The support is an interval by upward closure. For d in it,

    inf_{z>0} P(z)/z^d    lies in    [a_d, (n+1)a_d].

Indeed choose z making the d-th term largest by the adjacent
coefficient ratios, taking limits at support endpoints.
If each feasible d-set has at least d-t removable labels,
by using one witness per row for t rows, then at an interior
mode we can take p=z/(1+z) in

    [(d-t)/(n-t+1), (d+1)/(n+1)].

Count deletion edges to size d-1 and addition edges to d+1.
They give a_(d-1)/a_d >= (d-t)/(n-d+1) and
a_d/a_(d+1) <= (d+1)/(n-d), respectively.

Thus the log count is bounded below, up to log2(n+1), by
the minimum over that p interval of

    -d log2 p - (n-d) log2(1-p) + log2 Pr_p(all rows hit),

using independent Bernoulli p labels. A single trial p would
generally give the wrong direction for this lower bound.

## 2. A probability bound for any link forest

Use the triple and link incidences of Forest clocks. Ignore
isolated triples for now. As in [Subcubic links](SUBCUBIC_LINKS.md),
take a spanning star forest on nonisolates among unlinked
triples. A minimal edge cover suffices. Centers have at most
three leaves and each retained contact uses a distinct label.
Attach each remaining nonisolated unlinked triple at one
incidence on a linked triple. Preserve all link ports. Split
all other identifications, which can only decrease hit
probability by [Linear triples](LINEAR_TRIPLES.md). This is
a product probability calculation so independent new copies
may be used. Section 1 applies to the original family.

Write q=1-p, f=1-q^2, g=1-q^3. Charge a block with h rows
its log2 success probability plus h, in bits. For an ordinary
star with l=1,2,3 leaves, the charge per row is

    1 + log2(g^l - q^3 f^l)/(l+1).

For a nontrivial tree of linked triples first condition on
all its links and attached leaves hitting. These use disjoint
labels across the conditioning rows and have probabilities f
and g respectively. A triple of link degree k with i leaves
has conditional failure probability

    w(k,i) = q^3 (f/g)^i / (1+q)^k,    1<=k<=3, 0<=i<=3-k.

Indeed a port is good with probability q/(1+q), an attachment
with probability qf/g. Failures on nonadjacent vertices use
disjoint conditioned blocks. Neighboring failures cannot coexist.

Root the link tree at a leaf. For a vertex the ratio of success
on its descendant subtree including itself to success there
without itself is one minus w divided by the product of child
ratios. To see this, a failure of the vertex already forces
all children to succeed and is independent of the remaining
descendant conditions. All these calculations keep the initial
link and leaf conditioning. Set m=1-q^3/(1+q). By induction
each nonroot ratio is at least m, since m>=1/(1+q). The root
bound is positive since m>1/2. Multiplying the ratios shows
that the following lower charges sum to a valid lower bound,
with r=1 for the root and zero otherwise:

    u(k,i,r) = 1 + i log2(2g) + (k/2) log2(2f)
                   + log2(1-w(k,i)/m^(k-1+r)).

Pair the root with one other leaf, and every degree-three
vertex with one remaining leaf. There are exactly enough
because a tree with maximum degree three has two more leaves
than degree-three vertices. The remaining vertices have
degree two. Consequently a uniform lower charge L(p) per
nonisolated row is the minimum of the ordinary star rates
and the following finite list over all valid i,j:

    (u(1,i,1)+u(1,j,0))/(3+i+j),
    (u(1,i,0)+u(3,0,0))/(4+i),
    u(2,i,0)/(2+i).

This bound is independent of tree size. An isolated triple
instead earns G(p)=log2(2g).

## 3. Uniform numerical certificate

Use R in [2,4], c=1.54-.36R, B the isolated fraction of rows.
All logs are binary. Set A=2.399+.3005R. For the ordinary
count section 1 gives the following exponent plus query
credits per K before subtracting the budget A:

    -log p - R log q + c[(1-B)L(p)+B G(p)].

It exceeds A at R=2,4 with B=0,1/4, and at R=4 with B=1.
For the projected count take P=3/20 and let H be binary
entropy. Use r nearest P b for the b isolated slots in
[Slot mass](SLOT_MASS.md), with discount .158 strictly
below 2H(P/2)-H(P). The exterior defective and good counts
per K are D=1-cB(1+P), E=R-cB(2-P). The projected expression

    -D log p - E log q + c[(1-B)L(p)+B(3+H(P))]

exceeds A+c[.270B+.040(1-B)] at R=2,4 and B=1/4,1.
Both comparisons extend by separate affinity in B and R.
The needed p interval lies inside [.01,.4] for large K.
In either count at least (.057-o(1))K defectives remain
beyond one per exterior row, and there are at most
(5+o(1))K labels. The upper endpoint in section 1 is at
most 1/3+o(1) since projection removes a higher fraction
of defectives than the original density.

Run python -B -m unittest test_forest_clocks. The interval
test bisects [.01,.4] with rational endpoints. At [l,h] use
-log h and -log(1-l) as lower bounds for the population
terms, and evaluate the row estimates at l. This is valid
by monotonicity of the actual product success probability,
without needing monotonicity of L. Logarithms are bounded
below by binary digit extraction with downward rounding.
The 342 accepted intervals have strict margins, so rounding
and logarithmic losses do not affect the asymptotic claims.
