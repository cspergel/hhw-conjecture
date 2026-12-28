# Padding odds at the first test of an isolated triple

Unreviewed research draft with AI assistance. This changes both
the stopping mean of [Exposed arms](EXPOSED_ARMS.md) and the
terminal argument of [Packets](PACKETS.md). A large population
of isolated triples need not itself be a loss. The remaining
loss requires rather specific first tests. Section 5 shows a
limitation of this method, even allowing arbitrary packet weights.

## 1. Bound

Use p=(3-sqrt(5))/4, q=1-p, a=-log2 p, B=-log2 q. In the
stopping mean assign **1.258** per isolated triple. Keep the
other mean terms and the inventory of Exposed arms. The change
still affects boundedly many contributions per move and the
mean still dominates the minimum. All uses of the earlier
exterior layer, contraction and prefix lemmas are conditional
on those lemmas, as in the parent draft.

At the terminal comparison mark the I isolated triples. In the
first-touch comparison below let t be the conditional probability
that all tested items outside the fresh triples are good, given
the observable history before the query. Empty padding gives t=1.
A narrow contact tests exactly one fresh triple in exactly one
position with .72<t<.87. Let N count these contacts. Let J count
triples consumed in steps with two or more fresh triples, steps
testing at least two positions of one fresh triple, or single
contacts with t<=.70 or t>=.89. Count only the four consumed
triples on a private step. Let K count the triples in real steps
testing at least two positions of some fresh triple or in single
contacts with t=1. Thus K is a subset of J. The counts are random
and refer to the comparison process, not a fixed original tree.

For the selected prefix of a saving tree the resulting estimate is

    n-T + (3d-n+F)/2 + max(-D0,.001 D0)
        + .012 E[J] + .078 E[K]
        <= .0191 E[N] + .045 E + O(sqrt(n)).

E without brackets is the surviving arm count from Exposed arms.
In particular replacing E[N] by I and dropping the two credits
is allowed. The new stopping rule can select a different state.

## 2. Draw weights first, choose orientations later

Consider I=h disjoint marked triples with total weight 1.258h+O(1)
and an independent exterior law on a fixed layer, as in the
terminal comparison. The minimax problem uses the full family
with one joint total and increasing constraints before imposing
the total. The separate layers restrict only the entropy law.

Draw a uniform permutation of weights 1,2,3 with frequencies
u=.757, v=.228, w=.015, rounded with bounded adjustments for
the total. For example round the number of threes and solve for
the number of twos and ones. This works for large h. Bounded h
costs O(1) by fixing a feasible packet count near the mean and
using the usual exterior layer adjustment. The weight entropy
is at least h H(u,v,w)-O(log(h+1)) by the type bound.

Follow Packets section 3, including its choice of deterministic
optimal continuations on full restricted families. Assign the
next weights only to fresh triples being consumed. Within each
triple order a queried site first, breaking ties by label.
For weight one put the defective away from the first site with
probability A, equally between the other two sites. For weight
two put the good at the first site with probability C, otherwise
uniformly at the other sites. Weight three is forced. The
orientation entropies for the first two weights are

    h2(A)+A,     h2(C)+1-C,

where h2 is binary entropy. Uniform orientation uses A=2/3,
C=1/3. Randomizations are independent given weights, old data
and the chosen parameters. In section 3 they can depend on the
actual padding bits, which are all old data. The choice of
query, restricted family and continuation never uses those
hidden bits except through the prescribed observations.

To see why this does not lose entropy, draw the exterior and
weight sequence first. The laws used to choose the parameters
at any history are determined by the preceding rules before
drawing the new orientations. Given the original complete labeled
assignment, replay the queries and projections, recovering every
weight and orientation in order. Fill any terminal unused slots
in label order. Thus the entropy of the labeled assignment is
the exterior entropy plus the weight entropy plus the sum of
conditional orientation entropies. In this last sum one can
condition on all weights and the exterior at the outset. There
is no entropy credit for randomness other than the realized
orientations themselves.

## 3. Local payments

Temporarily use independent new weights with probabilities u,v,w
at each observable history, keeping the old data law unchanged.
Measure excess per packet above a*1.258+B*(3-1.258)-1.
With uniform orientations the baseline before query credits is

    b = 1 + u log2(3p q^2/u) + v log2(3p^2 q/v) + w log2(p^3/w)
      = -.09493434... .

For real queries the height minus entropy credit is at least
f(y)=1-h2(y) for miss probability y, plus the expected number
of doubles on a contracting miss. Use the isolated-pair and
terminal exception rules of Packets section 3. In particular
when testing one position per fresh triple on a miss, the
other two sites in each are isolated positive pairs. Projection
to the double indicator loses at most one bit per single and
earns one depth unit per pair. The no-goods exception costs at
most three units in total.

### One fresh triple, one queried position

Use the supporting line

    f(y) >= 1+log2(1-x) + y log2(x/(1-x)).

If the padding hits, orient uniformly. If it misses, use
A=2x/(1+x), C=x. These choices maximize the sum of orientation
entropy, tangent slope times miss probability, and double
credit at each weight. For example at weight two the three
relative masses are 2x/(1-x), 1, 1 since a miss also earns
one double credit. The resulting excess lower bound is

    b + 1 + log2(1-x)
      + t [u log2((1+x)/(3(1-x))) + v log2(2/(3(1-x)))].

Use the best applicable row, breaking ties deterministically.
All entries follow by checking endpoints in t.

| t | x | lower bound |
|---|---|---|
| all | .473 | -.0191 |
| [0,.72] | .304 | 0 |
| [.87,1] | .640 | 0 |
| [0,.70] | .261 | .012 |
| [.89,1] | .690 | .012 |
| 1 | .690 | .090 |

### Other tests

For k=2,3 fresh triples with one position each use A=.54,
C=.29, s=uA+vC and Y=s^k. Each conditional double probability
on a miss is vC/s. The tangent to f at Y plus the double
payment has negative slope, and y<=Y. Hence the excess per
packet is at least

    b + u(h2(A)+A-log2 3) + v(h2(C)+1-C-log2 3)
        + (f(Y)+k Y vC/s)/k > .012.

If k=1,2,3 and any fresh triple has at least two positions
tested, use uniform orientations and no pair credit. The miss
probability is at most Y=(u/3)((2u+v)/3)^(k-1). Use the
tangent at Y to obtain b+f(Y)/k>.090 per packet.

For four or more fresh triples observe privately one tested
position in each of just four, ignoring all padding and other
marks. A hit implies a real hit, a miss earns no depth. As in
Packets immediately re-optimize on the restricted family on
either outcome. Use the k=2,3 formula with k=4 and replace
the double term k Y vC/s by -Y. The result exceeds .012.
Queries with no fresh triples still pay their binary entropy.

## 4. Transfer

The orientation entropy terms are bounded functions of the old
data and next weights, with conditional randomness integrated
out. All the displayed tangents give bounded affine statistics
of the next observations and double indicators. Use the tangent
at the stated comparison point even under the actual law. Thus
there is no need to transfer an entropy derivative at zero.

Conditional on the exterior, exposed weights and previous
orientations the remaining weights are still a uniform permutation
of the remaining multiset. In particular the t used to choose
a row is the actual observable-history probability, not the
value zero or one obtained after revealing the hidden data.
Hold this row and the history fixed while replacing the next
block of weights with independent draws. The expected total
variation error for slot i+1 after i draws is O(1/sqrt(h-i))
by the hypergeometric variance as in Packets section 5. The
block length is determined before its slots are drawn. Telescope
with actual prefixes and independent suffixes, then average
over the old data. Each slot is charged once, giving O(sqrt(h))
total error. The same bound covers unconsumed terminal triples
since each must be all defective by symmetry in a singleton
family, so its conditional weight law is a point mass at three.

Telescope height decreases minus entropy decreases, starting
with the injective entropy accounting of section 2. This
gives the exterior entropy plus h times the target of section 3
and the signed expected credits there, up to O(sqrt(h)+1).
Substitute for the former isolated-triple payment in Exposed
arms. This proves the stated comparison subject to its earlier
dependencies. No bound on the frequency of narrow contacts is
assumed or proved.

## 5. A ceiling for the single-query calculation

Suppose t=4/5 in the independent comparison and a weight law
independent of the padding can be chosen arbitrarily. Charge
against the target at its own mean. Allow arbitrary orientation
laws conditional on weight and all padding data. Count only
entropy, f(y) and the miss double credit. Even the supremum
excess is **below -.0189**.

Indeed f is the supremum of its supporting lines, so optimize
jointly over x and the laws. For fixed x the entropy maximizing
orientations are exactly those of section 3 by the log-sum
identity. Maximizing next over the three weight probabilities
by the same identity gives log2 of

    12 p q^2 ((1+x)/3)^t (1-x)^(1-t)
    + 12 p^2 q (2/3)^t (1-x)^(1-t)
    + 4 p^3 (1-x).

The expression is concave on [0,1] by weighted geometric
mean concavity. Upper bound p,q separately by .190984,.809017
in the positive coefficients. The tangent of this enlarged
function at .48249 is below .98698 at both ends, and
log2(.98698)<-.0189. Endpoint tangents of f are understood
by limits. This is a local ceiling only. It gives no upper
bound on minimax depth and no claim of a realizable repeated
history. A promising extra payment would use the hit branch
where the triple and the padded query remain jointly positive.

Run python -B -m unittest test_padding_odds. The tests use
rational bounds on logarithms and fifth roots. They check the
local inequalities, not the asymptotic arguments.
