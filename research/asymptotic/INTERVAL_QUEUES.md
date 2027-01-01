# An interval condition for savings

Unreviewed AI-assisted research draft. The asymptotic cutoff remains
open. This extends [Mixed pairs without a capacity limit](UNBOUNDED_PAIRS.md).
A mixed pair need change partners at most once. All remaining costs
can be charged to excesses of two signed counts on intervals, even
with unrelated adaptive tests between contributing events.

## 1. Statement

Suppose a correct tree identifying exactly d defectives among n
items has height H=n-S<=n-2, where 0<d<n<=3d. Write

    G = S + (3d-n)/2.

For a signed sequence X on consecutive tests let E_b(X) be the
maximum of sum_I (sum_{i in I} X_i - b) over disjoint nonempty
intervals. The empty collection is allowed. For any integer capacity
B>=9 there is a feasible scored prefix with

    G <= .057 E_{B-2}(L) + .0228 E_{B-8}(Hq) + .76 B + O(n^(1/3)).

The constant is uniform in B. The path can depend on B. Taking
B=max(9,ceil(n^(1/3))) keeps the additive error O(n^(1/3)).

Here are the two signed increments. Use only the row for the action
actually taken, after fixed responses and booked-pair contacts.
A fresh label is an ordinary free slot, an old label an ordinary
exterior bit. The counters are named low and high after the
reference values .1 and .25 of the variable x.

| event | L | Hq |
|---|---:|---:|
| M, nonprivate mixed pair opening miss | 3 | 0 |
| J1, mixed triple miss with one fresh label | 1 | 0 |
| J2, mixed triple miss with two fresh labels | 3 | 0 |
| I, waiting second endpoint tested alone, either answer | 0 | 5 |
| F, one deferred member and one fresh label, miss | 0 | 9 |
| O, hit deferring three fresh labels | 0 | -9 |
| E, one deferred member and one old label, either answer | 0 | -8 |
| U, one deferred member alone | -3 | -1 |
| last bullet of section 4 only | -4 | -1 |
| wide transfers of f=1,2,3,4 fresh labels | -1,-3,-4,-3 respectively | 0 |
| B2, private mixed test with private pair neighbor | -6 | 0 |
| everything else | 0 | 0 |

In particular a waiting-pair contact taking priority over a deferred
contact has no deferred service. An F-type hit gives zeros in both columns. A mixed triple hit that defers the
three labels is not O. No charge is assigned to a rotation or to a
miss testing a waiting second endpoint with a fresh label.

**Macroscopic consequence.** If G>=delta n for fixed delta>0,
take B=floor(delta n/2). For large n the error including .76 B
is at most delta n/2. On this path there is one contiguous interval
of length at least delta n/20 on which one of the two counts has
average greater than 6 delta. Indeed one of the two maxima must be
at least delta n/.1596. In a maximizing collection some interval
has excess per test at least delta/.1596, as total length is at
most n. Its length exceeds (B-8)/9 since neither count exceeds
nine per test. This is necessary for any improvement at a fixed
density above one third. It does not rule out such intervals.

## 2. Bookkeeping for two counters

Use the initial phase and common multiplier lemma of
[Finite weight](FINITE_KERNEL.md), the action conventions of
[Rational weights](RATIONAL_PAIRS.md), and the unbounded waiting
construction, with the changes below. We do not use the optional
star or direct rules, or assume any earlier gain on top of a
service payment. Use

    x=z^30, u=1+x, w=2x^(1/3), T=(4x)^1.3,
    v=(10x)^(1/30), y=(4x)^(1/30).

Start two integer counters l,h at zero, each of capacity B.
A negative increment removes its absolute value, clipped at zero.
Each positive Hq request goes to h first. If it does not fit,
leave h unchanged and request two low units for I or one for F.
The positive L requests go directly to l. A low request that does
not fit is rejected in full without changing l. Requests determined
by an answer are evaluated separately for each candidate action.

Multiply the formal action price by v^(change in l) y^(change in h).
In the actual coefficient weight, multiply the prefactor by
10^(l/30) 4^(h/30) and use the previous index minus l+h.
Indeed the new Laurent monomial has exponent equal to the sum of
the changes. Service requires a stronger comparison, while an
accepted request can replace a numerical boost. At each query take
a single action maximizing the weighted child mass including elapsed
time, booking changes and any remaining boost. The probabilities
below only prove lower bounds on this maximum.

For accepted requests there is no boost. On final rejection use
these factors, with their upper costs in bits.

| event | boost | cost | rejected low units |
|---|---:|---:|---:|
| M | 1.0834 | .116 | 3 |
| J1 | 1.0238 | .034 | 1 |
| J2 | 1.065 | .091 | 3 |
| I | 1.0821 | .114 | 2 |
| F | 1.006 | .009 | 1 |

Thus each rejected low unit costs at most .057. The test script
checks the changed polynomial inequalities on the positive axis.
All probabilities, boosts and changes of index belong to fixed
finite lists independent of B and n. In particular a large counter
never requires a large jump.

## 3. Waiting pairs with one rotation

Give the first endpoint a of a waiting positive pair ab orientation
weights alpha xw for a=1 and (C-alpha)xw for a=0, with

    alpha=.899, C=c=1.752 before rotation, C=d'=1.792 after.

On a nonprivate opening use hit probability .5562 to create the
unrotated pair, or miss and fix both good. Check
1.1124 alpha>=1 and

    1.1124 c xw + .8876 g >= u w,

with g=v^3 on acceptance or the M boost on rejection.

Upon testing b with just one fresh label f, if still unrotated,
answer hit by rotating to bf with probability .656, or miss with
probability .344. On rotation return a to the exterior and retain
ab as a clause. On miss fix a defective and b,f good. For

    V=2[.656 d' xw + .344]

the comparisons are V>=alpha w^2 and V+1.312 alpha w>=c w^2.
No boost is used even on a miss.

**Witness after rotation.** Renaming the new pair ab, its new
first endpoint has just one other clause, a pair with its predecessor.
No later restriction can introduce another clause on a without
first resolving this waiting pair. Ignored padding imposes nothing.
Shortening or satisfying the clause can force a defective or leave
it free of exterior clauses. In those cases convert immediately,
as in Unbounded pairs section 2. These conversions have no cost
since alpha<=1 and C<=2. They remove a waiting pair and add a
slot. If a predecessor becomes another waiting first endpoint,
the shared clause is retained.

For the singleton or one-fresh resolution of a rotated pair, hold
fixed the outside of the pair and its predecessor. Let r be the
allowed weight of the predecessor when a=0 divided by its allowed
weight when a=1, excluding a's own weight. Discard empty fibers.
The predecessor must be defective in the numerator and is allowed
defective in the denominator by monotonicity. Hence r is 1 or x/u
for an ordinary predecessor, and at least alpha/d'>=1/2 for a
waiting first endpoint. A waiting second endpoint cannot occur in
another exterior clause. Thus it suffices to check r=x/u,1/2,1.
Without a witness check r=0,1. These comparisons are affine in r.
Use the actual bounded fiber before division for the multiplier.

On a singleton b with raw hit probability p and multiplier g on
both answers check

    2g[p(x+r)+1-p] >= [alpha+(C-alpha)r] w.

For a high acceptance take p=.56 and g=y^5 for both types.
For a low acceptance use .597 before rotation or .627 afterwards,
with g=v^2. On rejection use .6337 or .673 respectively and
g=1.0821. On b with one fresh label after rotation, use raw hit
probability .742 and otherwise miss. Check

    2[.742(u^2-1)+.258+.742 r u] >= [alpha+(d'-alpha)r] w^2.

In particular the chain ends here. No repeated rotation is needed.

All remaining waiting contacts use the selection and raw release
rules of Unbounded pairs. For a first endpoint contact force it
defective and release its mate. For a second endpoint with a deferred
member force the selected hit. For k selected second endpoints with
f selected fresh and e selected old companions, take these hit
probabilities, ignoring extra padding for deterministic hits.

| k,f,e | p |
|---|---:|
| 1,0,1 | .6587 |
| 1,1,1 | .7351 |
| 1,2,0 | .8083 |
| 1,3,0 | 1 |
| 2,0,0 | .788 |
| 2,1,0 | .9083 |
| 2,2,0 | 1 |
| 3,0,0 | 1 |

With one second endpoint and zero or one fresh companion select an
old companion if present. With multiple second endpoints use the
earlier priority for three second endpoints, then two with up to
two fresh companions. Extra old padding on nondeterministic rows
can only help. The exact checks use the larger d' throughout these
remaining comparisons, which only increases the parent sum.
For several pairs use the increasing-family prefix sums from
Rational weights section 4.

## 4. Other tests and service

Keep the fixed, booked, free singleton, free pair, exterior-only
and B3 rules. For J1 and J2 keep the opening probabilities of
[Deferring positive triples](TRIPLE_SLOTS.md), using the present
T. Replace the miss boost by v and v^3 respectively on acceptance.
These affect only the unrestricted comparison. For wide transfers
with f=1,2,3,4 use hit probabilities .65,.85,.97,1. For actual
low service i check

    2[p u^4-(2p-1)] >= w^f u^(4-f) v^i.

For B2 take the deterministic hit as before and check

    2[(u^2-1)u-x] >= w v^i (u^2-1),    0<=i<=6.

Here and below the power on the right pays for the decrease in
the corresponding counter.

On three fresh labels let j=min(9,h). Use hit probability
1/(1.3-j/30), deferring on a hit and serving j high units only
then. A miss still deletes all three goods. Weighted AM-GM gives
the previous opening comparison with T replaced by T/y^j.

After the preceding priorities write P=u^3-1 and A=u^2-1.
Use the deferred contact rules below.

* F type. If the high request fits, force the miss and book the
  residual pair. This is exact since 4x y^9=T. Otherwise use .77
  raw hit and .23 booked miss with g=v on low acceptance or the
  rejection boost. Check 1.54(Pu-A)+.92 xwg >= Tw.
* E type. At full service force a raw hit, using
  2P>=Ty^8 and 2(Pu-A)>=Tuy^8. At zero service use the .531
  hit rule in Finite weight. For j units mix the two laws with
  weight j/8 on full service. AM-GM gives the required y^j.
  Serve j on either answer.
* U. For i low and j high units with i+j>0, use probability
  (i+j-1)/10 of forcing the member defective and releasing two
  slots, otherwise miss and book the remaining pair. The two
  prices including the test are 2xw^2 and 4xw. Their weighted
  geometric mean is 8x^((39+i+j)/30)>=T v^i y^j since
  10^i 4^j<=4096 for i<=3,j<=1. At zero use Finite weight's
  U rule without claiming its gain.
* For two members from one triple, a collision of two triples,
  or a member with at least two other labels, force the selected
  hit, releasing raw. The last case selects two fresh labels if
  possible, else one fresh and one old, else two old. For
  Z=T v^i y^j with 0<=i<=4 and 0<=j<=1 check

      2Au >= Z,    2(P^2-A^2) >= TZ,
      2(Pu^2-A) >= Z times each of w^2, wu, u^2.

  A collision earns service once. As before, excluding an all-good
  old word only improves the selected-hit comparison.

## 5. Exact count and interval proof

Use the common multiplier of Finite weight with m=ceil(n^(1/3)).
Its degree N is O(m), independently of B. All untouched first
endpoints are conditioned on for a comparison, except a selected
predecessor when checking the witness. Unchanged orientation factors
are common on a fiber. The predecessor when waiting contributes its
own common xw with the appropriate scalar on each value. On summing
the selected words, all price comparisons before taking differences
are between nonnegative-coefficient Laurent polynomials. Thus the
common multiplier applies also to the tests with shifted counters.
Its relative error costs O(m^-2) per test.

For clarity let s count slots, b booked pairs, t deferred triples,
and k waiting pairs. For an exterior word Y excluding waiting
endpoints put q=d less its defects, other fixed defects and b.
The index is

    30q - 10s - 39t - 40k - l - h.

Use the normalized kernel of Finite weight at this index, multiplied
by 2^(s+k) 4^(1.3t) 10^(l/30) 4^(h/30) and the sum of compatible
orientation weights without their xw factors. Sum over Y. The
potential is the binary logarithm of that sum plus elapsed tests
and b. At entry it is at least n+(3d-n)/2-O(1).

Stop at s+t+k <= (N+10+2B)/9 + 10. Above cutoff and on crossing,
the count differs from s/3+1.3t+4k/3 by at most (N+10+2B)/30,
strictly inside the margins as each step drops size by less than
ten. Every contributing Y lifts by making all waiting first
endpoints defective. The mates are then free. As in Unbounded
pairs multiple lifts prevent a premature leaf. Entry below cutoff
is already feasible. Only ordinary queries and finitely many
conversions are used, so the cutoff is reached.

Counting distinct exterior words at stop costs at most

    b+s+2.6t+k log2(2d') + B log2(40)/30
        <= 2.6(s+t+k) + .18 B
        <= .76 B + O(m)

in the comparison of potential with height. Here b<=s and the
orientation sum is at most (d')^k. The total multiplier error is
O(n/m^2). Consequently G is bounded by .057 times the number of
rejected low units plus .76 B + O(n^(1/3)).

For any one counter with initial level zero and largest positive
request a<=B, the number of rejected units is at most E_{B-a+1}
of its actual signed requests, counting service offers before
clipping. Split at returns to zero. In each excursion with a
rejection retain the interval through its last rejection. There
was no clipped service within this interval, and its final level
is at least B-a+1. Subtracting the final level from the signed
input gives the rejected volume exactly. Sum over these disjoint
intervals.

Thus rejected high volume is at most E_{B-8}(Hq). Each rejected
high unit contributes at most .4 forwarded low units on average
within its request. For the low counter, adding nonnegative
forwarded traffic increases E_{B-2}(L) by at most its total.
This proves section 1 on a single path. For example the signed
counts here allow an initial run of O followed by a long run of
F misses, even though some such blocks cancel in the earlier
unshifted proof. The argument does not yet show that overload
is impossible on the selected path. One cannot simply import
a cancellation that changes the two terminal counter levels.

## 6. Optional blocks chosen in advance

The statement still holds with an additional choice. Before moving,
inspect the actual tree for a continuation ending above cutoff.
Choose the entire block at once. Leave both counters unchanged
and assign zero increments to each of its tests.

**Covering condition.** For a positive integer r, suppose at least
3r ordinary slots are free. A continuation of length t>=3r is
admissible if there are disjoint sets of r and 2r such labels
respectively with the following properties.

* Every prescribed hit contains a label from the first set or an
  explicitly fixed defective.
* Every prescribed miss is contained in the second set together
  with explicitly fixed goods.

Fix the first set defective and the second good, including any
padding chosen to reach these sizes. These are adversarial
restrictions, so later tests must treat even untested fixed goods
as fixed. Retain all other restrictions. The index is unchanged
since the free count drops by 3r and the defect count by r.
The potential gains t-3r exactly. In particular one can take a
positive abc, positive ad, negative de, fixing a defective and
d,e good while leaving b,c free.

**Other blocks.** The following copies may interleave while
respecting internal orders, with no additional actions or padding.
Use distinct labels fresh at entry, disjoint between copies.

* A positive abc followed by a negative ad. Fix a,d good and
  book bc. The price ratio is 8x/w^3=1 including the booking.
* A positive abc, positive ad, negative be. Fix b,e good.
  Retain the isolated star ac,ad. The ratio is
  8x(u^2+x)/w^5 >= 1.08 by Unbounded pairs section 6.

Include the last comparison in the common multiplier. The endpoint
sums factor because all copies use separate free slots. For k stars
the lower factor is at least [1.08/(1+C/m^2)]^k, where C is the
fixed multiplier constant. Indeed a coefficient comparison
K A >= lambda K B0 implies K A^k >= lambda^k K B0^k by multiplying
successively by nonnegative powers of A and B0. This costs at most
O(n/m^2) over all blocks. In each version positive weight at the
chosen endpoint gives a legal lift satisfying all intermediate
answers. This argument does not license retrospective changes to
counters on an already selected path.

Run python -B -m unittest test_interval_queues test_unbounded_pairs
test_rational_pairs test_finite_kernel test_triple_slots
test_gaussian_slots on one line. The new tests certify local
inequalities and check short queue sequences. The path and
asymptotic arguments still require mathematical review.
