# Cumulative prices for misses, including reused positions

Unreviewed AI-assisted research draft. The asymptotic conjecture
remains open. We give two conclusions with different input laws.
The width-five cutoff belongs to the uniform root calculation.
It does not automatically hold on [Recharge](RECHARGE.md).

## 1. Necessary narrow misses at the root

Take a tree of height at most 3d-S for exactly d defectives
among 3d items, S>=0. On a uniform input from this layer,
with probability at least 1-eta, write m_w for the number of
misses of reduced width w, deleting previously missed labels.
Then for any fixed choice 0<a<=.001,

    S + sum_{w>=5} (.05 + 1.5(w-5)) m_w
       <= .75 m_2 + 1.125 m_3 + .9375 m_4 + error,           (1)
    error = 96 a d + ln((3d+1)/eta)/a.

For example a=sqrt(ln((3d+1)/eta)/(96d)) works for sufficiently
large d and inverse polynomial eta. A linear saving forces
linearly many misses among just these three widths on almost
all inputs. The estimate also charges the total width of
the tail. Section 3 removes additional cases by overlap.

## 2. A finite inequality

More generally let g positions have exactly j defectives,
0<j<g, p=j/g, q=1-p. Other positions can have fixed statuses.
For analysis only, run the same tree under independent p bits
on the g positions, stopping on undefined branches. At a node
choose any upper bound P on conditional miss probability under
this product law, given the transcript. On the exact layer
let L count tests and u count the g-j goods never missed.
Put

    F_a(x) = ln(1+(exp(a)-1)x)/a.

With probability at least 1-eta on the uniform j-layer,

    L >= sum_misses F_a(1/P) + u ln(1/q)/a
                              - ln((g+1)/eta)/a.             (2)

For the proof multiply by exp(-a) on every test, and additionally
by 1+(exp(a)-1)/P on a miss. Conditional expected multiplier
is at most one. At P=0 use just the first factor. The product
at stopping has expectation at most one since the tree is finite.

Each leaf identifying an exact-layer word also accepts every
word obtained by adding defectives among its u uncovered goods.
The total product probability of these extensions including
the word itself is q^(-u) times its probability. They give
the same multiplier and distinct identifying leaves have
disjoint extensions. Thus on conditioning on count j the
expected product **including** q^(-u) is at most g+1, since
j is a binomial mode. Markov's inequality proves (2).
No conditional independence on the exact layer was used.

At the root take g=3d, j=d. After earlier misses, the remaining
conditions on the product bits are positive clauses. For a pool
of w remaining items, setting all w to zero can only decrease
the probability of those clauses under independent bits.
Bayes' rule therefore gives P=q^w. This remains valid on
arbitrary adaptive histories of positive probability.

Write R=3/2. For 1<=x<=8,

    F_a(x) >= x - a x^2/2 >= x-32a

by exp(a)-1>=a and ln(1+y)>=y-y^2/2. At widths one through
four subtract R^w from Rw to obtain the four deficits
0, 3/4, 9/8, 15/16. At five, F_a(R^5)>=7.55.
The real function w -> F_a(R^w) is convex by differentiation.
Its slope at five is at least

    ln(R) R^5/(1+a R^5) > 3

using ln(R)>=2/5. Thus beyond five the surplus above Rw
increases by at least 1.5 per unit. Sum over misses, using
sum w=2d-u, L<=3d-S and ln(R)/a>=R. Dropping zero-width
misses only weakens the estimate. This proves (1).

## 3. Testing positions in earlier hits

At each node shorten the earlier positive clauses by earlier
misses. Delete duplicates and supersets. Suppose one clause
meets the current pool in s>=1 positions and its r remaining
positions occur in no other surviving clause. We can use

    P = q^w (1-q^r)/(1-q^(r+s)).                             (3)

Condition first on all other clauses. The r positions are
still independent and untouched by that conditioning. The
pool misses with probability at most q^w, and its s positions
are all zero with probability at most q^s by the same
monotonicity argument. Intersecting a miss with the selected
clause requires a hit on the r positions, whereas the clause
itself has probability at least 1-q^(r+s). This proves (3),
including the impossible miss when r=0. Choose the best valid
bound before the answer. The tested positions can be shared.

In (1) replace each width-one through four deficit by

    1.5 w - min(8,1/P).

In particular a miss touching a live pair with private remainder
contributes at most **-.75** at any of those widths. A triple
with one tested position and two private others leaves deficits
.15 and .225 at widths two and three and a surplus above .4 at
four. Taking two positions of a triple with private remainder
gives a surplus already at width two. These are alternative
prices for the same miss and cannot be added together.

## 4. Transfer to the ordinary suffix of Recharge

Here is a version on the earlier constructed path. Use (2)
only on entry to ordinary replay, before lifting. Conditional
on the base word D of [Reserved replay](RESERVED_REPLAY.md),
the additional j labels are uniform on g positions. Put h=g-j.
For h>=2 first set aside a uniform j-j' of the additions where
j'=min(j,floor(h/2)). Given those labels the rest are a uniform
j'-subset on h+j' positions. Skip tests meeting a fixed defective
for (2). They always hit. All actual misses keep their reduced
widths. Write C_s for the number of suffix hits minus the number
of distinct sole witnesses in them. If L' counts unskipped tests
and m counts misses, then C_s>=L'-m-j', since unskipped hits
can protect at most j' different labels and each skipped hit
can add at most one. Thus, with R=1+j'/h, using P=R^(-w),

    C_s >= sum_misses [F_a(R^w) - R w]
             + u [ln(R)/a - (R-1)] - ln((h+j'+1)/eta)/a.    (4)

Here u is suffix uncovered goods. Average over the conditioning.
Taking eta=1/8 permits intersection with the width and length
events in Reserved replay. For h<2 there is no pooled miss.
At the nine-good guard simply allow bounded error.

For clarity this gives an explicit, very large constant cutoff
on this path. Eventually 1+10^(-9)<=R<=1.5 by j=floor(10^(-8)K)
and g<=6K. Put W=32 times 10^9 and a=d^(-1/3).
For all sufficiently large d, F_a(R^w)>=2.5w for w>=W.
Indeed at the smallest R, R^W>10^12 by
ln(1+x)>=x/(1+x). At W the limiting value as a decreases
to zero exceeds 2.5W and the limiting slope exceeds 2.5.
Both value and slope increase in R, and convexity applies.
For the fixed finite range below W, uniformly in R,

    F_a(R^w) >= R^w - a (1.5)^(2W)/2.

Consequently C_s pays all excess width w-1 at w>=W and
at least R^w-1-(R-1)w at smaller positive widths, with
total error o(d). The u
coefficient in (4) is eventually at least one. These
constants are asymptotic and impractical.

To see the accounting, the old suffix hit indices are disjoint
from all groups used in Recharge. Insertions are separate hits.
The avoiding exchange removes no defective in an inner hit.
Adding a defective to a hit cannot create a new sole witness.
Hence C_s can be added to the excess-hit lower bound there.
Terminal extensions change the available miss budget by only
O(log(d+2)) by Reserved replay. With B and quota q as in
Recharge this yields, up to o(d),

    S+B+q <= E_sim + sum_{suffix misses, 2<=w<W} (Rw-R^w)_+,

where E_sim counts excess width outside E0 before ordinary
entry. This is a bound on the sum, with no charge for the
remaining tail. It still permits linear savings from bounded
widths. In particular the stronger small set of widths in
(1) applies to another probability law.

Run python -B -m unittest test_miss_prices. The tests check
constants, all families of up to three positive clauses on
four labels and exact multiplier expectations for small
adaptive trees. They do not formalize the path construction.
