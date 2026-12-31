# Counting both partners after a mixed hit

Unreviewed AI-assisted research draft. We strengthen the second
outcome of [Short clocks](SHORT_CLOCKS.md) by changing the cut
and the price of a matched hit. This does not exclude that
outcome or the earlier mixed hits.

## 1. A finite inequality

Use [Contact match](CONTACT_MATCH.md) section 1, with b disjoint
marked positive triples, D defectives, G goods, arbitrary
positive constraints on the exterior only, and a feasible
smaller problem. A path of length L has score

    L + (1-gamma)J,    0 <= gamma < 1.

Here J matches distinct triples to distinct hit queries.
An assigned hit meets its triple once with an outside label.
From entry, all earlier tests touching that triple must hit
with an outside label. Keep gamma fixed throughout.

Set U(0,0)=1 and U(b,r)=0 outside 0<=r<=b. Otherwise for b>0 set

    A = U(b-1,r), B = U(b-1,r-1), C = U(b-1,r-2),
    U(b,r) = min(A+B, 2^(-gamma)(A+2B+C)).

For each exterior word w satisfying the exterior constraints,
put r=D-b-weight(w). Write Z for the sum of U(b,r) over
these words. Some path satisfies

    L + (1-gamma)J >= 2b + log2 Z - 1.                       (1)

At gamma=0 this uses the ordinary slot count. In general
0<U(b,r)<=binom(b,r) on the support by induction.

### Proof

The isolated pair projection still saves a full unit of score
even though charges are fractional. Trim terminal suffixes only.
A path avoiding the pair must have both pair members defective
at its leaf. If it is the only leaf, exchange with a good.
Otherwise it cannot end in a hit by the exchange in Contact
match. On a final miss the hit sibling must be internal by
the same exchange. Its prefix through that test has no
smaller matching, so some other path costs at least one more.
This gives full slack on avoiding paths. On paths touching
the pair, skip the first touch by taking a hit, naming the
queried member defective and releasing its partner. Inserted
hits on lifting always have an outside label for every marked
triple they touch. Thus the projected tree loses at least one
unit of maximum score. As usual this requires a good item,
a feasible projection and an isolated pair outside the marks.

Induct on b, then tree height. At b=0 count leaves. At b>0
a positive mass word can realize each triple with one or two
defectives, so rotation precludes a leaf. Exterior tests
partition Z and one child retains at least half. Remove miss
labels, but keep forced tests except as in Contact match.

For a singleton on a marked triple take a miss. For a query
meeting any marked triple at least twice, require a queried
pair there positive and set its third member good. Either
way project the remaining positive pair. One new exterior
bit is released. For each old exterior word its two settings
contribute A+B, at least the old mass. This accounts for two
tests including projection. If G=1 then b=1 and the smaller
problem is all defective, so Z<=1 and the first test suffices
with the unit loss in (1).

Otherwise choose a touched triple, fix its queried label
defective and **leave both partners free**. Take the hit and
match this test to that triple. Earlier-contact eligibility
for the other triples is preserved. The four partner settings
00,01,10,11 give A,B,B,C respectively for every old exterior
word. In particular 11 is possible in the child even though
a single old binary slot could not describe it. We are
counting allowed inputs afresh after restricting the hit.
The new mass is at least 2^gamma Z. This plus the test and
its matching credit makes two units and proves (1).

## 2. Exponential rate of the recurrence

Let H denote binary entropy in bits. For fixed 0<p<1 and
r=pb+O(1),

    log2 U(b,r) = b min(H(p), 2H(p/2)-gamma) + O(sqrt b).    (2)

With a strict gap between the two terms the error is O(log b).
The upper bounds follow by always taking the first convolution,
or always the second and dropping the upper support cutoff.
They give binom(b,r) and 2^(-gamma b) binom(2b,r).

For the lower bound follow the minimizing action j in {1,2}
at each state (n,s), with x=s/n. Think of the sum in that
action as indexed by j ordered bits. For 2<=s<n sample them
independently at probability x/j. Otherwise use one Bernoulli
bit with mean x and pad with zeros. Subtract the number of
ones from s and decrement n. This stays on the support.
For any sampling law on these strings, log of the sum of
child masses is at least the expected log child mass plus
the entropy of the law, by Jensen applied to mass divided
by probability on its support. Thus log U dominates expected
total sampling entropy less gamma for each double action.

As n decreases, the density X_n=s/n is a martingale down to
n=1. The step from n to n-1 has magnitude at most 2/(n-1).
Squaring and using zero conditional mean of increments gives
E[(X_n-p)^2]=O(1/n), including initial rounding. Near p and
for sufficiently large n the conditional reward is either
H(x) or 2H(x/2)-gamma. Their minimum f is locally Lipschitz.
Outside this neighborhood the reward is bounded below by
-gamma and the probability is O(1/n). Thus expected reward
is at least f(p)-O(1/sqrt n). When the gap is strict, f is
smooth near p and we may use the lower bound

    f(p) + f'(p)(x-p) - C(x-p)^2

for a fixed large C, valid even outside the neighborhood by
boundedness of the reward and positive distance from p. The
linear term has expectation O(1/b), leaving loss O(1/n).
Summation proves both claims.

## 3. A different stopping point

Repeat Short clocks with the triple threshold changed to

    t >= 1.16K - .265G.

In particular the threshold at G=4K remains .10K. At G=2K
it is now .63K. The bounded overshoot, feasibility and
upper-boundary contradiction there all still apply.
Unless m>=2S, at the cut set b=t, R=G/K and p=1/4.
Take gamma=.2756=689/2500. The inequality
2H(1/8)-H(1/4)>.2756 is strict. Use just r nearest b/4
in the root sum Z. Its exterior has K+G-3b labels with
K-b-r defectives. The lower bound in (2) and binomial
counting give, with E(x,y)=(x+y)H(x/(x+y)),

    log2 Z >= b H(p) + E(K-b-pb,G-2b+pb) - O(log K).

At R=2 and 4 check

    3b + b H(p) + E(K-b-pb,G-2b+pb) - 2.399K - .3005G
        > .401 (1-gamma) b

at the exact threshold. Both exterior counts are positive.
All counts are affine in R after division by K. Concavity
of E gives the same bound throughout, with linear slack
absorbing bounded overshoot and rounding. Combining (1) with
the height budget in Short clocks gives

    J >= .401t + (S-.399m)/.7244 - O(log d).                  (3)

This is a fraction of the retained triples at the new cut,
not a fraction of every query in the original tree. The
previous .301 fraction used a different cut. At the old
.74K endpoint with G=2K there were .22274K forced matches
before the additive saving term. Here .401 times .63K is
.25263K. Neither bound supplies an upper bound on J.

Run python -B -m unittest test_two_partners. The tests check
the constants by integer log bounds, the upper envelopes
through b=32 and (1) on splitting trees through six labels
without exterior constraints. For finite checks U is rounded
up by rounding its discount factor upward. These checks do
not verify the infinite argument. See also [Contact examples](CONTACT_EXAMPLES.md).
