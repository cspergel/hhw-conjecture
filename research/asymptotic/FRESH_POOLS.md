# Fresh pools of any bounded width

Unreviewed AI-assisted research draft. This takes the
pending-pair idea of [Pair separation](PAIR_SEPARATION.md)
to larger pools. A miss that separates a positive pool can
leave a smaller positive pool. Counting that smaller pool
is useful even when the miss probability is exactly half.

## 1. Statement

Let an adaptive binary OR tree of height H identify a
family of inputs. Give the inputs any law pi, with largest
atom pmax. Fix one class of f labels under whose permutations
pi is invariant. No independence across labels is assumed.

Fix an integer W>=2. Count openings by a deterministic
public rule. An opening, after removing labels covered by
earlier misses, must consist entirely of 2 through W members
of the class never previously queried. One may count every
such test. Later tests can use arbitrary padding, overlap
many openings and depend on all previous answers.

Put n equal to the number of openings on the sampled path.
Use natural logarithms in this draft. Set

    tau=1/(4W),   K=12W,   t=tau^2/(128 K),   c=t 4^(2-W)/4.

Except with pi-probability at most 1/8,

    H ln 2 >= -ln pmax + c n - ln 48 - (ln(16(f+1)))/2.     (1)

In particular if H ln 2 + ln pmax=o(d), f=O(d), then
n=o(d) with probability tending to one for fixed W.
Replace 16 by any growing polynomial in the two Markov
bounds below. This conclusion requires the stated small
height slack. The HHW height bound alone does not provide it.

## 2. Conditioning once

Condition on all bits outside the class and on its number
h of defectives. For f>0 the conditional law is uniform,
hence is independent Bernoulli(p) bits with p=h/f conditioned
on their total. That conditioning costs a factor at most
f+1 in any nonnegative expectation, since h is a mode.
The case f=0 is trivial. We use the product law before
conditioning to propagate an upper bound. Inputs outside
the original family need not be identified.

We construct a positive product B of answer factors and
a public nonnegative quantity P starting at zero. There
are three rules, selected according to whether p<tau,
p>3/4 or neither. Each rule can be evaluated on any public
path without the value of p within its range. We show

    E_pi[B exp(2t P_final)] <= f+1,                          (2)
    sum_leaves 2^(-L) B^(-1/2) exp(c n-t P_final) <= 1.      (3)

In (2) use the rule for the actual h. In (3) fix any one
rule on the whole tree. L is the leaf depth. The distinction
matters since h need not be known to the strategy.

## 3. The middle range

Track disjoint pending blocks, initially none. Under the
auxiliary product measure at a node each pending block is
a Bernoulli(p) vector conditioned to be positive. Blocks
are independent of each other and of all other bits.
Never-queried class bits remain independent Bernoulli(p).
We use a relaxed measure below to maintain these properties.

A positive opening creates a pending block of its full
reduced width. Give a block of size m the value 4^(2-m).
Let P be the sum of values. No pending member has been
covered by a miss. At each test count the blocks met in
a nonempty proper subset, calling their number k. An
opening has k=0. A whole block in a query forces a hit
but does not count in k.

Use the following rules for the answer factor multiplying
B. Discarding a block just stops tracking it.

* k=0. Factor one. Only an opening can change P.
* k>=K. On a hit retain all blocks and use factor .64.
  On a miss discard all k touched blocks and use
  2.25 exp(2t k). The k-dependent correction pays for
  discarding a batch that can be larger than K.
  In the auxiliary measure only, send **all** incoming
  words to the hit child with the indicated factor, even
  those actually missing. Enforce the miss on its child.
* 1<=k<K, and at least one of these blocks would have
  just one member left on a miss. Discard all k blocks
  on either answer. Use factors

      hit (1-lambda)/b,    miss (1+lambda)/b,
      lambda=tau/8,        b=1-lambda tau/2.

* Otherwise 1<=k<K and each touched block would retain
  at least two members. Use factor one. Discard the k
  blocks on a hit. On a miss keep the untested remainder
  of each as a new pending block.

For all steps except the specified relaxation, enforce
the actual answer, omitting nonexistent children. The
independence assertion follows by induction. In particular
a miss factors over the touched blocks and outside bits.
An untested remainder is again a product conditioned
positive. A hit involving partially tested blocks either
discards them or ignores the answer in the upper measure.
Entire blocks already force a hit. A relaxed hit may have
queried fresh labels, which are no longer eligible to open.

Write q=1-p. Testing s members of a block of size m has
miss probability (q^s-q^m)/(1-q^m)<=q^s. Hence at k>=K
the miss probability is at most exp(-tau k).
The outgoing mass ratio is at most
.64+2.25 exp(-(tau-2t)k)<1 since (tau-2t)K>2.9. When s=m-1 the miss probability is at
most q/(1+q)<=1/2-tau/4, by summing the geometric series.
The normalized factors then also have mean at most one.
Outside items can only decrease the miss probability.
All other steps preserve or decrease mass.

At a leaf there is at most one genuine input. The relaxed
measure may have many spurious words, but the fraction on
that input is at most (1-tau) per pending block. Indeed
one coordinate has probability at least p of being one
and at least q/(1+q) of being zero, both at least tau.
Since P is at most the number of blocks and 2t<=tau,
the leaf can pay exp(2t P). Summation and conditioning
prove (2). This avoids having to charge many pending
blocks to a single test.

## 4. Fair answers

To prove (3) check that the mean under fair answers of

    factor^(-1/2) exp(c change_in_n - t change_in_P)

is at most one. For an opening with block value v, this
is exp(c)(1+exp(-tv))/2<=1, since tv<=1 and c<=tv/4.
For k>=K the drop in P on a miss is at most k, so
exp(-t k) from the inverse square root cancels its cost.
The mean is at most (1.25+2/3)/2<1.

For a test leaving a singleton the mean is at most

    exp(tK) sqrt(b) [(1-lambda)^(-1/2)+(1+lambda)^(-1/2)]/2
    <= exp(tK) (1-lambda tau/4) (1+lambda^2) <= 1.

For the middle inequality use Taylor's theorem: on
[-1/8,1/8] the second derivative of (1+x)^(-1/2) is
less than two. The last bound follows by taking logs.

In the remaining k>0 case let z be t times the sum of
touched values. On a miss each value at least quadruples,
so the mean is at most (exp(z)+exp(-3z))/2<=1 for
0<=z<=tK<=.01. This follows from convexity and the
endpoint values. Thus even a balanced first separation
pays through the increase on its miss side. Multiplying
the fair bounds down the tree proves (3).

## 5. Outside the middle range and conclusion

For p<tau each opening hits with probability at most
Wp<=1/4. For p>3/4 it misses with probability at most
1/4. Track no blocks. At openings use factor 1.8 on the
less likely answer and .73 on the other. At other queries
use one. The true mean is at most .9975 and the fair mean
times exp(c) is below one. All earlier nonopening queries
leave the never-queried bits independent under the product
law. The same conditioning argument applies.

By (2) the random B exp(2t P_final) exceeds 16(f+1)
with probability at most 1/16. By (3) for each fixed
rule the pi-expectation of B^(-1/2) exp(c n-t P_final)
is at most pmax 2^H, since each leaf has probability at
most pmax. Taking the maximum over three rules costs at
most a factor three in expectation. Markov now gives
(1) with the claimed joint probability.

## 6. Application and limits

At the ordinary suffix in [Reserved replay](RESERVED_REPLAY.md)
take as the class every label absent from the initial
positive clauses. The mixture of a uniform virtual input
and uniformly added defectives is invariant under these
permutations. Apply (1) with pmax bounded by (5) there.
The failure fractions for replay, its bias estimate, Pair
separation and (1) sum to at most 1/4+1/8+3/16+1/8<1.
Hence all four conclusions hold on one sampled suffix.

Using the same height comparison as Pair separation, the
maximum credit at the marked cut can also include c n/ln 2
in bits. The logarithmic cost in (1) fits in the cut margin
since f<=6 times the cut defective count. Here n counts
fresh pools in the reduced suffix. This is an alternative
credit inside the maximum, not an additional summand.

This rules out an explanation of entropy-tight performance
based on linearly many fresh bounded pools, even with
arbitrary later mixing. It does not handle openings mixing
old and new labels, or supply a bound on the earlier
double-return credit. The constants deteriorate with W.

Run python -B -m unittest test_fresh_pools. The tests
check local prices, conditioning and small adaptive trees.
They do not certify the general proof.
