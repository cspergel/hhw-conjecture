# A sharp first-contact loss using the public answer

Unreviewed AI-assisted research draft. This is an alternative to
[Two free](TWO_FREE.md). It gives a bound for unrestricted tests
under the earlier prefix lemmas. It does not solve the asymptotic
conjecture or claim the best density range in the literature.

## 1. Statement

Use the dense opening and smoothed prefix of [Full ports](FULL_PORTS.md),
changing only the isolated-triple stopping mean as below. Let I be
the number of these triples at the stop. Keep F, D0, S and the full
triple count C of that comparison. If 2d<n<=3d admits a saving tree of
height T<=n-2, then on the selected prefix

    n-T + (3d-n+F)/2 + max(-D0,.001 D0) + S + .080 C
      + E[.98 sum (t-t0)^2 + .16 J + .40 K]
      <= lambda E[N] + O(sqrt(n)).                         (1)

Here N counts real one-position contacts with a fresh triple and
arbitrary assigned padding. In each summand t is the conditional
probability of a padding miss given the public past immediately
before that observation, under this proof's law. J counts private
hits across two fresh triples and K private hits on two members of
one. In particular N+2J+K<=I. The constants satisfy

    .79944 < t0 < .79945,
    .01717815 < lambda < .01717816.

A consequence of (1) is eventual individual optimality throughout
2d<n<=2.978819d, subject to the prefix dependencies. This is a
numerical consequence of this method. The more informative part
for pushing toward three is the penalty for variation in t.
For example the one-position steps can lose only when
|t-t0|<.133. Section 6 gives a sharp obstruction for a particular
model of arbitrary padding. The obstruction is local.

## 2. Normalizations

Put p=(3-sqrt(5))/4, q=1-p, a=-log2 p, B=-log2 q, U=1-B.
A fresh triple is positive. Use

    D=1-q^3,    r=(D-p)/(D-p+2pq),
    Z=4(1-r)D=4[2rpq+(1-r)p],    lambda=-log2 Z,
    t0=Z/(8pq),    s=r/t0,
    u=1+(2-s)p,    v=3p/D,    mu=t0 u+(1-t0)v.

In particular 1.25833085<mu<1.25833086. Use mu for each
isolated triple in the stopping mean of [Zero cycles](ZERO_CYCLES.md).
This fixed change still dominates its minimum one. It changes by
a bounded amount under bounded edits. All terminal exterior choices
and their near-mean layer are as in [Shared budget](SHARED_BUDGET.md).
Include all free positions in the initial assigned exterior.
Take the remaining triples pending with target mu and debt

    W = a mu + B(3-mu) - 1.

As in [Pending](PENDING.md) use the full family with one total for
the deterministic first optimal query. The assigned list Y is
hidden. Tests entirely on Y pay their own answer entropy. On
touching two fresh triples, take a private hit on one queried
member of each and assign both at total mean 2 mu. On touching
two members of one, one may instead impose their positive pair,
delete the triple, project the isolated pair and assign the spare
and the third bit. These give J and K respectively. Their stated
gains are checked by the two ordinary interpolation tests. Choose
between applicable rules by a fixed public priority. Every
remaining contact is one fresh member x plus a pool R in Y.

## 3. The one-position comparison

Use the actual answer. If R misses on Y, take a miss with
probability s and a hit otherwise. If R hits take a hit. First
describe the reference draws.

* R misses, answer miss. Fix x good and project the other
  pair. Use one reserved defective and one Bernoulli(p) spare.
  Count depth two, including the projection.
* R misses, answer hit. Give x value one and the two other
  bits independent Bernoulli(p) values. Count depth one.
* R hits. Use three independent p-bits conditioned positive.
  Count depth one.

The forced x in the second row is conditional on Y only.
On an answer hit retain the public padded OR. Do not impose x
on the third row. Append the encoded word to Y, with no
additional disclosure of the row. In the first row the
previous triple is untouched before this query, so the pair
really is isolated on the public miss.

For a word of original weight w and depth j put

    K_word = 2^(1+j) p^w q^(3-w).

Multiply by r on a miss and 1-r on a hit. The sum at every Y
is Z, and normalizing gives exactly the reference law, since
8rpq/Z=s. Conditional mean weights on a padding miss and hit
are respectively u and v. They differ. The mean adjustment
below does not force them to be equal.

Let t=Pr(R misses | public past) and e=(t0-t)(u-v).
In each of the three rows, after deciding the answer, move
probability e from weight one to weight two, reversing the move
for negative e. Preserve the reference proportions within each
weight. The two original probabilities in the rows are

    (q,p),    (q^2,2pq),    (3pq^2/D,3p^2 q/D).

Each is above .18, the sum of their reciprocals in any row
is below 8, and |e|<.051. All three amended laws are feasible.
They increase the mean by e. The public mean is now mu.

Write KL for relative entropy in bits and A for the answer.
The gain in expected depth plus assigned entropy minus old
debt is exactly

    log2 Z + KL(Bern(st) || Bern(r))
           - E[KL(amended row || reference row)].

Indeed the answer has public miss probability st. Subtract
its entropy from the conditional entropy of the new encoding
given Y, since the answer is determined by Y and the encoding.
Expanding the logarithm of the normalized reference law gives
the display, using the public mean identity for the linear
terms. The answer law at fixed Y is unchanged by the amendment.
By ln x<=x-1 the last divergence is at most 8 e^2/ln 2.
The binary divergence is at least 2s^2(t-t0)^2/ln 2 by its
second derivative and continuity at the endpoints. Hence the
gain is at least

    -lambda + [(2s^2-8(u-v)^2)/ln 2] (t-t0)^2,

with the bracket above .98.

## 4. Why the total count still works

A public mean identity alone could give linear accumulated
error if many tests use the same hidden positions. Here the
answer supplies an exact correction. Put L=1 on a padding miss
and 0 otherwise, M=1 on an actual miss and 0 otherwise. At a
one-position step the consumed weight satisfies

    E[w-mu | public past,Y] = (u-v)(L-t),
    E[M-st | public past,Y] = s(L-t).

Thus write w-mu as the sum

    [w-mu - (u-v)(M-st)/s]  +  (u-v)(M-st)/s.

The first bracket is a bounded martingale difference in the
filtration including all old hidden data. The second term is a
bounded martingale difference in the **public** filtration.
Each is used on a publicly chosen step, with zero on other
steps. The other consumption errors already have conditional
mean zero given the private history. No joint martingale claim
is needed. Bound the two sums separately in expected absolute
value by their second moments and use the triangle inequality.

As in Pending announce the stop decision before each move,
stopping within a fixed large constant of either endpoint of
the feasible interval on remaining triples after subtracting
the weight of Y and all reserved defectives. Condition on that
decision in the public past defining t. This makes the step
indicator public even though the cutoff uses hidden data.
There are O(n) steps, padded by zero increments if needed.
The stop announcements cost O(log n) in total. The initial
layer error is bounded, so the expected absolute final
deviation is O(sqrt(n)). With mu strictly interior the expected
number of triples still pending is O(sqrt(n)). Each step uses
at most six slots outside the assigned data. The product-layer
and projection arguments of Pending give completions before
cutoff and entropy of the assigned list at the end. Telescoping
proves (1) with the Full ports prefix estimate.

## 5. Eliminating the terminal count

Write l,k for the prefix slot and defective counts including
virtual slots and excluding booked defectives. Let h be the
size of a maximum matching in the pair graph before the terminal
changes. The assigned mean used in stopping gives

    k >= p l + (mu-3p) I + (1-2p) h - O(1).

Indeed each matched pair contains at least one defective and
is disjoint from the isolated triples. Every other exterior
position has mean at least p before rounding by monotonicity
of the event of satisfying the positive clauses. This also
holds for free slots, and vertices fixed to one in the cycle
changes are included at one. These restrictions lift to the
original pair graph.

For these prices H-L<=1.5 h, where L here denotes low price.
Light pairs are disjoint, contributing at most h. Assign the
outside and ordinary short-arm premiums to the outside ends
and the light-incidence charges to their ports. Split the full
triple premium equally among its three ports. Each end of a
nonempty path now costs at most

    max(1/2-B+.052, .052+.080/3) < .25.

Separate cycles cost no end premiums. There are at most h
nonempty path components. Since 1.5p<U(1-2p), substitution
in D0=U(l-3k)+H-L gives

    (mu-3p) I <= (1-3p) k - p D0/U + O(1).

In (1) replace E[N] by I and drop the gains. The negative
D0 reserve absorbs the term from -D0 since
lambda p/[U(mu-3p)]<1. After the dense opening k<=(n-d)/2
by the booking count in [Terminal only](TERMINAL_ONLY.md).
Thus a saving requires

    (3d-n)/2 <= lambda (1-3p)/(mu-3p) (n-d)/2 + O(sqrt(n)).

At n/d=2.978819 the difference between the linear terms
exceeds .00000039 d. It increases for smaller ratios.
This gives the stated eventual range.

## 6. A matching local obstruction

Use exactly the four leaves of [Padding limit](PADDED_LIMIT.md)
with independent old padding bits on x,b,c. Their respective
miss probabilities are

    t0,   t2=Z/[8q((1-t0)(1-q^2)+t0 p)],   t3=Z/(16p q^2 t2).

All lie strictly between zero and one. For each leaf the
expectation over Y of the sum of K_word on that leaf is now
**exactly Z**, as verified by enumerating the words in the
quadratic field. Therefore for any conditional draw of mean
mu overall, with immediate assignment at these leaves, the
log-sum bound of Padding limit gives gain at most log2 Z.
Indeed in the concavity bound the four coefficients multiplying
the public leaf probabilities are all Z. No choice of weights
or dependence on the old data can improve that bound in this
experiment.

Equality is attained. At the first query take the reference
law without amendment since t=t0. Continue on the assigned
bits. Each child after the first hit has half its parent
probability, and likewise after hit then miss. To see this,
on the first-hit side the reference weights are proportional
to the original product weights with common factor 4(1-r)/Z.
The equal leaf sums with depth factors 8,16,16 therefore
give conditional probabilities 1/2,1/4,1/4. The extra
observations exactly pay for their answer entropies. Even
stopping just after the first answer gives the same ceiling
and value by combining those three leaf masses at depth one.

This shows sharpness for this model even with the extra two
observations. It does not show that the padding law can occur
repeatedly, arise under an optimal tree, or defeat a rule that
retains obligations or changes the permitted reductions.

Run python -B -m unittest test_compensation. The tests verify
the quadratic identities, constants, private options and the
four leaf sums. The log bounds use the series in test_padding_odds.
The ordinary interpolation uses the proxy for mu with error
below 10^(-16), within the guards in Pending. The tests do
not verify the prefix lemmas, the martingale argument or
realizability of a worst padding law in the global proof.
