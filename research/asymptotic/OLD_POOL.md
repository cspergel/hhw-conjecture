# Reconnecting a chain to an old pool

Unreviewed research draft with AI assistance. This adds exits to
[Long chain](LONG_CHAIN.md). It uses conditional draws and charges
for the correlation they create. There is still a gap for one old
item of intermediate hit probability. The result depends on the
earlier inventory, layer and comparison lemmas.

**Correction to commit 6c86b21.** The first miss fixes two goods.
Its pair contributes 1+p and the other m-1 bits contribute (m-1)p.
Section 2 and the test previously counted one extra bit. Sections 3
and 4 now use revised coding probabilities and bounds. The exit
thresholds are unchanged. See [Second return](SECOND_RETURN.md)
for additional probability-independent cases.

## 1. Rules

Use the same inspection and cap as Long chain. After m>=2 pair
hits let e=y_m be the far endpoint and b either remaining member
of the original triple. Let R be a nonempty pool of already drawn
slots outside the group. An eligible old slot is one of the
following, still present and not a fixed good.

* An initially constrained exterior slot, or an ordinary free
  bit already drawn by an earlier observation.
* A spare from a completed contraction, or a position of a
  previously selected special group.
* A position of an ordinary packet already spent at a first
  separation in [Split width](SPLIT_WIDTH.md).

Do not use an unspent packet in R. In particular the old data
must be available to the hidden observer **before** the new
draw. Here and below an earlier draw can also be a nominal draw
in the deterministically filled tail.

At the public history **before the first edge**, let s be the
probability that R hits, under the actual comparison law. This
law up to the present history is determined by earlier rules.
Use the following fallback exits if the previous block rules
do not apply. Use a fixed order to break ties, including choices
of subpool. A private row needs only containment, as before.

| Exit | Exact observation allowed | Private hit allowed |
|---|---|---|
| e + R | s <= .04 | s >= .33 |
| b + R | s <= .05 | s >= .45 |
| R alone | s <= .34 or s >= .66 | none here |

There is also an **automatic** version of the private rows.
Use it before checking the s thresholds. For e take two, and
for b take three, distinct previously unretired ordinary old
slots from the proposed padding. These can be ordinary exterior
slots, ordinary projected spares or nonpivots in spent ordinary
packets. Exclude special groups, spent pivots and positions
already used in any such reconnection. Use these selected slots
as R. Section 5 justifies this rule without a public odds check.

Retire every selected R from future K counts and automatic
eligibility as soon as a row is selected, even on a first miss.
Later probability-based rows may reuse retired slots. As in
Long chain all new group positions are excluded from K and
from subsequent ordinary packet accounting. The same bound
holds with no new running term. This is a modified comparison
and can lose later credits. In particular the claim is not a
uniform improvement on each history.

## 2. Conditional groups

The new group consists of the fresh triple and m fresh free
items. It does **not** include R. Use the notation of Long chain.
Class 0 is unchanged and has mass one and mean

    M0=1+mp,   M=M0+delta,   delta=mu-1=4p-1/2.

Write U for the actual hidden OR of R. In class 1 require the
triple and every chain edge positive. Earn one further test
at the exit. Select the following class 1 restriction before
drawing the group.

* In a private row require a hit of the listed subset. When
  U=0 require the indicated position e or b defective. When
  U=1 do not constrain that position.
* In a low-probability exact e or b row require the indicated
  position good when U=0. Thus the exit misses. When U=1 do
  not constrain the position, and the exit hits.
* For R alone the answer is U. No further restriction is needed.

The only contraction is b,c on the first miss. At a private
miss in the deterministic tail, re-optimize on just the subset
restriction and earn zero for that last observation.

There are five class 1 restrictions, indexed by i in
{all,e1,e0,b1,b0}. Let Z_i be 2^(m+2) times their product
probability on the new group and W_i the corresponding
unnormalized weight moment. Use the product law conditioned
on the indicated restriction within class 1. Put

    M_i=W_i/Z_i,   l_i=delta/(M_i-M0).

Here M_i>M for all five choices, as checked below. Choose
class 1 with probability l_i and otherwise class 0. Even
conditional on all past hidden data, the new weight mean is
exactly M. Each l_i is O(1/m). Thus the variance and growing
cutoff argument of Long chain still applies. The old item
is neither redrawn nor charged as a new slot.

## 3. Paying for hidden dependence

Use base-two logs. Let the comparison code give probability
1-x to a first miss and split the remaining probability x among
the possible strings starting with all chain hits. Let r_i be
the fraction of x for the string actually used in class 1.
Then the conditional expected payment above the group target
is bounded below, after averaging, by the average of

    G_i = l_i log(Z_i r_i) - KL(Bern(l_i) || Bern(x)).

Indeed the group entropy conditional on the old bits contains
h2(l_i). Subtracting the public comparison code length instead
of that entropy adds the displayed coding penalty. The product
normalizations supply l_i log Z_i as in Joint draws. There is
no claim that U is publicly known. In particular dropping the
KL term would not be justified.

On random draws use these code probabilities.

* Private e or b hit. Use r_i=1 and x=c/m. For m=2 through 10
  use c=.45,.49,.52,.53,.54,.55,.56,.56,.57 respectively.
  Use .59 through m=30 and .62 thereafter. The score is
  (1-s)G_(e1 or b1) + s G_all.
* Exact low e or b. Use x=.62/m throughout.
  Put t=.04 for e and .05 for b. Give fraction t to an exit hit
  and 1-t to a miss. The score is (1-s)G_(e0 or b0) + s G_all
  with r_(e0 or b0)=1-t and r_all=t.
* Exact R alone. Use x=l_all. Give the more likely answer
  fraction .66 and the other .34. It suffices that
  log Z_all > h2(.34).

For fixed m each of the first two scores is affine in s.
The tests verify positivity at both ends of each specified
interval. The use of the public probability s rather than
odds conditional on being before cutoff is justified in
section 5.

## 4. Uniform certificate

Write a_m,d_m for the normalized chain masses ending defective
and good, normalized here by 2^(m+1). Write c_m,f_m for the
corresponding weight moments. With q=1-p advance by

    a' = 2p(a+d),      d' = 2q a,
    c' = 2p(a+d+c+f),  f' = 2q c.

Start at the triple, using the following values at m=0.

| restriction | a | d | c | f |
|---|---|---|---|---|
| all | 2p | 2qp(1+q) | a(1+2p) | 4qp |
| b1 | 2p^2 | 2qp | a(2+p) | d(1+p) |
| b0 | 2pq | 2pq^2 | a(1+p) | d |

For these three rows take twice the sum of the final masses
and moments. For e1 and e0 use twice the corresponding individual
entries of the all row. The test uses outward rounding and
rational bounds on p for m=2 through 100.

For the tail each of the five Z sequences obeys the convex
recurrence of Long chain. For the moments,

    W_m = 2p W_(m-1) + 4pq W_(m-2) + Z_m.

For example differentiate the mass recurrence with an extra
variable marking each defective, so the coefficients 2p and
4pq both acquire one factor of that variable. This holds for
endpoint projections too by the two-state matrix identity.
Consequently

    M_m = 1 + theta M_(m-1) + (1-theta) M_(m-2),
    theta = 2p Z_(m-1)/Z_m.

Enclose Z for each sequence by its two anchors at 30,31.
The resulting theta bounds give .617(2-theta)<1 and
.619(2-theta)>1. Checking the same anchors for the means
therefore proves by induction

    .617m+.8 <= M_m <= .619m+1.6.

In particular .606 <= m l_i <= .629 for m>=100. To verify
the score for x=c/m the code uses log u <= (u-1)/ln 2 in
the divergence, giving the lower bound

    m G_i >= (m l_i) log(Z_i r_i)
             - 1.443 (m l_i-c)^2 / (c(1-c/m)).

Use the worse endpoints for each term separately. The test
uses 101 as the first tail index after the finite checks.
All coefficients in this section are checked with rational
bounds, including the logarithms.

## 5. Adaptive transfer and automatic rows

For the ordinary steps condition on all special positions
and the old slots selected by the new rows, at the fixed
history in question. This is a reference-law calculation
before the exact-total transfer. A new draw factor depends
only on its own group and the selected old bits. Its previous
projection, if any, is internal to that group. Fixing the old
bits preserves the increasing nature of any remaining positive
constraints. No new factor probes an unspent ordinary packet.
Retired ordinary positions no longer contribute to K. In a
spent packet conditioning on an additional bit is harmless for
the full conditional upper bounds on the other nonpivots in
Split width. The ordinary estimates therefore persist. Only
past selections are fixed here, not future ones.

The replay and reference comparison of Joint draws section 6
still work. On the reference mixture summand matching the
realized cutoff index, pre-cutoff probabilities cancel
conditional on the same past data, including U. Reference
tail draws for groups use the same uniform fallback with full
support as before. The expected relative entropy bound remains
O(sqrt(n)). No entropy for U is added to the group.

For a probability-based row, take the comparison code after
conditioning additionally on the cutoff index for the entropy
upper bound. The total information cost of that conditioning
is O(log(n+1)) by the chain rule as in Joint draws. At a
random draw, averaging back over pre-cutoff indices recovers
the above calculation given the old bits, since the decision
to make this draw precedes the group randomization. The
functions G_i are uniformly bounded. Thus in expectation we
may replace the indicator of a random draw times G_i by G_i
at all selections, with error bounded by a constant per
tail selection. Their expected number is O(sqrt(n)). Now
averaging over U uses exactly the stated public probability
s. Actual tail answer costs are separately bounded by the
sum of late reserved sizes as in Long chain.

For automatic rows add a separate hidden record scheme. Before
the new group draw record the selected old bits. Earlier such
records concern only retired positions. In the reference,
conditional on the public past and these earlier records,
the probability U=1 is at least 1-q^k for k=2 or 3 selected
slots. To see this fix earlier special data and retired
positions as above. Each selected slot has full conditional
good probability at most q, including under further zero
exposures. A spent nonpivot has this bound even if its pivot
is fixed. Ordinary projected spares have the product parameter
p before the older positive tests are imposed. Multiply the
bounds successively, then average. The public selection is
made before observing the new record. This calculation uses
no extra records revealing double indicators.

The reference lower bounds exceed .34 and .46 respectively.
By the relative entropy chain rule and Pinsker's inequality,
the expected number of automatic selections with conditional
total variation above .01 is O(sqrt(n)). On all others the
actual conditional hit probability reaches .33 or .45, so
the affine payment after averaging is nonnegative. The
bounded G_i absorb the exceptions within the stated error.
The same tail replacement works in this hidden record scheme.

Thus the Long chain bound survives these additional selections,
with changed K counts and history. The argument does not pay
all intermediate probabilities for a single old item or exits
that separate another unspent packet.

Run python -B -m unittest test_old_pool test_long_chain test_joint_draw.
The arithmetic checks do not certify the adaptive proof.
