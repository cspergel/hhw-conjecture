# A Gaussian weight on free slots

Unreviewed AI-assisted research draft. The asymptotic conjecture is
open. This argument uses one actual path and does not require any
grouping or bound on the number of unresolved labels. It is a
different selection from [Short support](SHORT_SUPPORT.md).

## Result

Let 0<d<n<=3d and let a correct adaptive OR tree for the full layer
have height H=n-S<=n-2. Write D=3d-n. On one feasible prefix, with
the distinctions below, we obtain

    S + D/2 + .048 W + .34 B_2 + .02 B_3 + .0004 P
        <= .17 M + .01872 T + O(n^(2/3)).

* A mixed transfer is a rule 3 test of reduced width two with
  one exterior and one free label. Before the test examine the
  exterior clauses after deleting known goods. If the old endpoint
  belongs to a positive pair whose other member appears in no
  other clause and is unfixed, count the transfer in B_2. Otherwise
  if it belongs to a positive triple with both other members
  unfixed and appearing nowhere else, count it in B_3.
* P counts all remaining mixed transfers. M counts the negative
  answers among P.
  **These M pairs are disjoint.** All mixed transfers together form a forest.
* T counts labels transferred from free to exterior on probes of
  reduced width three, up to three per probe, hit or miss.
* W counts transfers on wider probes, up to four per probe.
  All transferred labels (including the new endpoints in all
  three mixed categories) are distinct.

Width deletes goods covered by previous misses. The counts are for
the scored phase below. They exclude all preliminary responses to
fixed bits and pending pairs. Free is an adversarial state. A free label can have appeared as ignored
padding or as a member of a now resolved positive pair. Exterior
labels have already been transferred. No assumption is made that
the strategy itself uses this classification.

In particular one may replace T by three times the number of actual
reduced triples on the prefix. For any fixed density above one third the term D/2 is linear,
so even a one-test improvement on individual testing would require
linearly many mixed misses or triple transfers on this path.
At n=3d with a linear saving and
sublinear triple exposure, there would have to be at least
S/.17-o(n) disjoint mixed misses. This last implication is
conditional. The inequality does not exclude linear triple exposure
or linear matchings. Compare [Triple misses](TRIPLE_MISSES.md),
which forces negative triples on a potentially different path.

## Bookkeeping

We use the pair device of [Adaptive blocks](ADAPTIVE_BLOCKS.md)
and [Three levels](THREE_LEVELS.md). See also
[Pending openings](PENDING_OPENINGS.md) for deferred label use and
[Pair tilt](PAIR_TILT.md) for another choice of pair responses.

A pending pair has one reserved defective and one virtual free slot.
Either orientation of a mixed pair of bits is feasible when its slot
is good. If the slot is defective both physical labels are defective.
On any later contact with a pending pair, choose a tested endpoint
defective, release its mate as an ordinary free label and report hit.
No other restrictions involve the pair. This uses one test but
redeems one booked test, leaving the effective elapsed time t+b
unchanged, where t counts real tests and b pending pairs. The number
s of slots counts ordinary free labels and the b virtual slots.

First use the initial phase of Three levels: with k remaining defects
beyond reservations, until 3k-s<=1 take singleton misses and impose
a pending pair on two labels of any larger query, after handling
fixed bits and pending pairs. A pair creation lowers 3k-s by two
and a singleton miss raises it by one. Each creation increases
t+b+s by one. Stop at one remaining good if encountered first.
All locations of that good would be possible and identification
would require b+s-1 further tests by singleton search, contradicting H<=n-2. Thus the scored phase begins
with no exterior, 3k-s in {0,1}, and t+b+s>=n+floor(D/2).

In this phase take L=n^(1/3), and write

    R_s(k) = 2^s exp(-(k-s/3)^2/L)    for integer 0<=k<=s,

zero otherwise. The exterior consists of permanent labels with fixed
bits and positive clauses. For an allowed exterior word Y put k(Y)
equal to d less the booked defects, defects already fixed outside
the exterior, and defects in Y. Define

    C = sum_Y R_s(k(Y)),          V = t+b+log2 C.

For each Y with nonzero weight, every choice of the indicated number
of defective slots lifts to a legal input. The weight of a slot layer
is assigned once, without a binomial multiplicity. Initially
V>=n+D/2-O(1). We stop at s<=20 n^(2/3). Since b<=s and the
remaining tree must distinguish at least C/2^s exterior words,
V<=H+O(n^(2/3)) at this stop. Below we prove the path reaches it.

## Moves

Always delete missed goods. Answer a query containing a previously
fixed defective by a hit, or an empty residual query by a miss,
leaving V increased by one. Apply pending contacts next. In the
remaining rules, fixed exterior defectives may simply be left in
the exterior as positive unit clauses. Free labels queried here are
ordinary slots. Mark all transfers permanent, including on a miss.
Use a fixed label order for ties.

1. On a free singleton, remove the slot and fix its value according
   to the answer. On two free labels alone a miss fixes both good
   and removes both slots. A hit instead creates a pending pair,
   reducing s and k by one each.
2. With at least four free labels queried, transfer four of them
   and require their four-set positive. Answer hit, ignoring padding.
3. In all other probes transfer all f queried free labels to the
   exterior and impose the actual answer on the whole residual query.
   If f=0 this simply partitions the exterior. Otherwise let
   j be the smaller of four and the reduced width. Then either
   j=2,f=1 or j=3,4 with 1<=f<=3 and f<=j.

Each move preserves the lifting statement. In particular a pending
pair was made from free labels and can be resolved in either order.
The only goods fixed are covered by actual misses. Before the first
transfer there are no exterior labels. Every mixed edge attaches a new
vertex to an old one, and a miss removes both endpoints from
subsequent reduced probes. This gives the forest and matching claims.

## Local comparison

For each binary move attach fixed reference probabilities p_i to
the two answers. Include a deterministic hit as a one-answer move.
Write C_i,b_i for the child quantities. Up to a negligible tail E
specified below, the comparisons have the form

    sum_i p_i 2^(1+b_i-b) C_i >= exp(-16/L) 2^(-c) (C-E).

Here c is a cost in bits. Put x=exp(2(k-s/3)/L) for an exterior
word before a free-only move. Removing f slots and accounting for
a further a defects multiplies its weight by

    2^(-f) x^(a-f/3) exp(-(a-f/3)^2/L),

when the child count is in range. Thus the two free singleton
ratios including the real test, before the exponential correction,
are x^(2/3), x^(-1/3). Use hit probability 1/3 and weighted AM-GM.
For a free pair the ratios including bookings are 2x^(2/3) and
x^(-2/3)/2. Use hit probability 1/2. Both have c=0. An exterior-only
query uses probabilities 1/2,1/2 and c=0 by partition.

For the transfers put q=1/(1+x) and U=2x^(1/3)/(1+x).
For rule 2 take j=f=4. For rule 3 with f>0 choose j-f of the
queried exterior labels. Hold fixed the rest of the exterior.
Define k now *before* counting defects on those j-f labels, and
use this k to define x. On these old labels the allowed words
form an increasing family because all fixed goods were removed.
Give an old word of weight a the temporary mass x^a. Its actual
contribution is R_s(k) times this mass times exp(-a^2/L), using
the Gaussian formula extended outside the interval as an upper
bound. For a new word with h defects on the transferred labels,
the combined contribution divided by R_s(k) is

    2^(-f) x^(a+h-f/3) exp(-(a+h-f/3)^2/L).

The last exponential is at least exp(-16/L). Ignoring it, the
ratio of total mass after transfer to the temporary old mass is
U^(-f). Under normalized temporary weights the selected exterior
labels are Bernoulli bits of defect probability 1-q conditioned
on the increasing family, independent of the new Bernoulli bits.
The all-good probability on the selected old labels is at most
q^(j-f): either the all-good word is excluded or all words are
allowed. Thus the hit probability is at least 1-q^j even with
extra padding.

Take reference hit probability (1+lambda)/2. The local comparison
follows if

    1+lambda-2 lambda q^j >= 2^(-c) U^f.

Here are rational parameters. In the last row the deterministic
hit uses lambda=1. The last column gives the comparison factor used in the test.

| j | f | lambda/f | c/f | lower comparison factor |
|---|---|---|---|---|
| 2 | 1 | .069036 | .07616 | .948580 |
| 3 | 1,2,3 | .205258 | .01872 | .987110 |
| 4 | 1,2,3 | .273768 | -.05064 | 1.035730 |
| 4 | 4 | .250000 | -.04800 | 1.033900 |

More precisely the last column is **at least** 2^(-c/f), and
the polynomial comparison holds with that column in place of
2^(-c/f). The script cubes both sides and verifies the resulting
polynomial on [0,1] by subdivision in the Bernstein basis. It
also checks the conversion to bits by integer powers.

### Mixed transfers with private neighbors

The j=2 row applies to P. For B_i improve it by conditioning
outside the chosen i-item clause instead of outside the old
endpoint alone. All other members are private to the clause,
so the remaining restrictions either force the old endpoint
defective or leave just the positive clause. The number of
local positions including the fresh one is at most four, so
the same Gaussian error applies. Under the temporary weights
the mixed test misses with probability at most

    a_i = q^2 (1-q^(i-1))/(1-q^i).

Indeed the old endpoint must be good in a positive i-set
and independently the fresh bit must be good. For i=2,3 use
lambda=1,.61 respectively. The same Bernstein check after
cancelling 1-q and clearing denominators gives

    1+lambda-2 lambda a_i >= K_i U,
    K_2=1.27 > 2^.34,    K_3=1.02 > 2^.02.

Use deterministic hit for B_2 and a separate forecast type
for B_3. The costs are -.34 and -.02 respectively.

For the tail convention, keep for comparison only fibers containing
a parent word with |k(Y)-s/3|<=s/6. All parent and child counts in
each such fiber are in range for sufficiently large n, as the moves
change counts by bounded amounts. Elsewhere discard the parent mass,
not any actual restrictions. The discarded total is at most

    E=2^n exp(-s^2/(36L)) <= 2^(-10n)

while s>20 n^(2/3). This uses at most 2^(n-s) exterior words.
The same convention works for free-only moves.

## Selecting one path

Use a separate history for each of the finitely many types above
(including f), omitting deterministic moves. Let h,m be previous
hits and misses of this type, and take forecast weights
a_hit=(h+1)/(h+m+2), a_miss=1-a_hit. Choose the answer maximizing

    p_i 2^(1+b_i-b) C_i / a_i.

This maximum is at least the weighted sum in the local comparison.
Therefore the gain in V is at least

    -c + log2(a_i/p_i) - O(1/L)

whenever C>=2^(-1.2n). For any prefix the product of forecasts for a type
with h hits and m misses is 1/((h+m+1) binom(h+m,h)). Its cumulative
log ratio to the reference law is at least

    (h+m) KL_2(h/(h+m) || p_hit) - log2(h+m+1),

where KL_2 is binary relative entropy in bits. This is a pathwise
identity and inequality, valid also at adaptive stopping.

For the induction we bound V directly. As long as V>=.8n we have C>=2^(-1.2n) since
t,b<=n. The preceding gain estimate thus holds with the
same error by the tail bound. At every prefix the sum of positive
costs is at most .07616n by distinct transfers. The nonnegative
divergences, O(log n) total forecast overhead and O(n^(2/3))
accumulated Gaussian error keep V above .8n by induction for
large n. This also guarantees a central word while above cutoff.
Its free slots admit multiple placements, so no leaf can intervene.
All chosen answers have positive mass and the finite tree forces
the stated stop.

Summing and comparing with the terminal bound gives

    S + D/2 + .048 W + .34 B_2 + .02 B_3 + sum of empirical divergences
        <= .07616 P + .01872 T + O(n^(2/3)),

where each divergence is weighted by the number of observations
of its type. On P the reference miss probability is
p=.465482. For any miss fraction z, tilting the miss weight by
2^(-.17) and using nonnegative relative entropy gives

    KL_2(z || p) >= -.17 z - log2(1-p+p 2^(-.17))
                   >= -.17 z + .07656.

This yields the stated bound. The next obstacle is to control
mixed pair misses and triple transfers on this very path. Neither
the amount of small support nor a miss count from another path
alone provides that control.

Run python -B -m unittest test_gaussian_slots. The numerical
certificates do not machine-verify the path argument.
