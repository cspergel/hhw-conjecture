# How early can a wide negative test occur?

Unreviewed AI-assisted research draft. This adds a timing
condition on the path in [Paid misses](PAID_MISSES.md).
It does not bound the total saving from late negative tests
or resolve the asymptotic conjecture.

## 1. Result in the original tree

Use the pruned tree, large S and notation of Paid misses:
d defectives on 3d items, height at most 3d-S, X disjoint
double returns in the prefix and J later ones. The same path
can satisfy the bounds there, including X+J >= S/2.78,
with this additional property at **every** negative test of
reduced width w>=3. Write

* h for the number of earlier positive answers,
* g for the number of goods not yet covered by earlier misses,
  including the w items about to be covered,
* beta = 2^(1/w)-1.

Then, with an absolute bounded rounding allowance,

    h >= d + X - beta (g + 1.06 d) - O(1),                    (1)
    h >= d + X - beta g
           - .53 d max(0,.381-1.619 beta) - O(1).            (2)

In particular, if v=2d-g goods have already been covered,

    w>=3:  h >= .480 d + X + .26 v - O(1),
    w>=4:  h >= .581 d + X + .19 v - O(1).

The first line follows by taking .26 instead of beta in
(2), the second by taking .19. Before the substitution the
quantity being subtracted is increasing in beta for the
actual residual counts used in the proof. For the displayed
simplification use the substitution before bounding b by .53d.

Since beta<=1/w by the binomial theorem, a miss with
w>=epsilon d needs h>=d+X-O(1/epsilon) prior hits.
More generally until h reaches d+X-delta d, all misses
have bounded width for fixed delta>0. These are statements
about one path, not a restriction on every strategy branch.

## 2. A modified slot mass

Use the marked induction of [Double returns](DOUBLE_RETURNS.md)
and Paid misses. This section makes two changes to its
auxiliary mass, leaving the score and the cut unchanged.

First, in [Narrow returns](NARROW_RETURNS.md) section 2 use
the rows below, with discount 2^(-.834) instead of 2^(-.9).
The score per retired mark is 1.834 here.

    K0=(1,4,5),  K1=(2,1.5,1),  K2=(2,3,1).

For both exterior bits unrestricted these still give
K0(x)+2x K1(x)+x^2 K2(x)=1+8x+10x^2+5x^3+x^4, where
a row lists coefficients in increasing degree. When 00
is forbidden, each relevant row is dominated by (3,3,1).
The law (.66,.30,.04) has mean .38 and for all three rows
its weighted entropy exceeds H(.38)+.834, with H binary
entropy in bits. This preserves the strict local gaps.

Second, put rho=.381 and set U(b,r)=0 unless

    0 <= r <= min(b,1+rho b).

Keep U(0,0)=1. Inside the support take the minimum over
the same convolutions, using the new rows. For clarity
each option is a positive discount times a weighted sum
of U(b-k,r-j) over shifts j, with the following coefficients:

| k | coefficients | discount |
|---|---|---|
| 1 | 1,1 | 1 |
| 1 | 1,2,1 | 2^(-.4448) |
| 2 | 5,14,14,6,1 | 2^(-2.8) |
| 1 | 1.362,2.191,2.191 | 2^(-.834) |
| 1 | each new K row | 2^(-.834) |

Omit k=2 for b<2. The support endpoint drops by at most
k in a step of size k, and each option allows all shifts
from zero through k. Positivity on support follows. All
one-step upper bounds on U still hold, including off
support, so the score induction is unchanged.

### Why truncation preserves the exponent

At r nearest .38 b the lower bound is still

    log2 U(b,r) >= b H(.38) - O(log(b+2)).

Here is the detail for the narrow gap between .38 and rho.
Use the sampling proof of [Star returns](STAR_RETURNS.md)
with the laws of Double returns and the new rows above.
In a sufficiently small fixed neighborhood of .38 adjust
each law to the current density x as there, moving mass
between shifts zero and one. Use Bernoulli(x) for the
first row. All adjusted shifts stay on support for large
remaining size n, by taking the neighborhood strictly
inside (0,rho). The expected shift is kx. Weighted Jensen
gives the per-position reward at least

    H(.38) + H'(.38)(x-.38) - C (x-.38)^2

for some fixed C, by the strict gaps and smoothness.

Stop sampling upon exit from this neighborhood or at a
fixed small remaining size. Log mass from any supported
state of size n is at least -3n: follow one supported
summand at each step. Freeze the stopped density and give
each remaining position reward -3. On exit enlarge C so
the same quadratic lower bound holds there too. The
bounded final sizes cost O(1) separately. At two-position
steps hold density fixed for the first position and reveal
the draw on the second, splitting the reward equally.
This stopped density is a martingale with increments
O(1/n), so its squared deviation from .38 has expectation
O(1/n) by summing increment variances, including initial
rounding. Its mean differs from .38 by O(1/b). Summing
the reward bound proves the estimate. The constants need
not be small and this supplies no practical finite cutoff.

## 3. Paying for two ways to change an answer

The new rows have a useful adjacent-weight bound:

    r U(b,r) <= (4b-r+1) U(b,r-1)    for 1<=r<=b.             (3)

For row coefficients c_j in the table,
(j+1)c_(j+1) <= (4k-j)c_j, with missing coefficients zero.
Take the minimizing row at r-1 and use it as an upper
bound at r. Split r=(r-j)+j in each summand. Apply induction
to the first part and reindex the second. The coefficient
of U(b-k,r-1-j) is bounded, before discount, by

    c_j [4(b-k)-r+j+1] + (j+1)c_(j+1)
       <= (4b-r+1)c_j.

Only supported terms matter, and a positive shifted index
in support has its predecessor in support. This proves (3).

Consider any state of the marked induction with K defectives,
G goods, b disjoint marks, and e positive exterior clauses.
An exterior word A gets mass U(b,r) with r=K-b-|A|.
It has G-2b+r exterior goods. Normalize by the total Z.
Let Q be an exterior test of width w. We claim

    Pr(miss) <= [(G+2b)/(G+2b+(K-b-e)_+)]^w,                 (4)

and, for any nonnegative lower surplus K-b-e-rho b-1,

    Pr(miss) <= [V/(V+K-b-e-rho b-1)]^w,
    V = G-2b+rho b+1.                                       (5)

Only tests with positive miss mass need consideration.
Expose one proposed good at a time, removing earlier goods
from the clauses. This leaves the same weighted form, with
G decreasing and no increase in e. This is the fixed-layer
argument of [Swap margin](SWAP_MARGIN.md) with a second
kind of exchange.

For one proposed item z, send mass from each word omitting
z to words containing z. Each defective not uniquely
protecting an exterior clause can move to z, sending one
copy of the word mass. There are at least K-b-r-e such
moves. In addition send r copies by adding z without
removing any exterior defective, reducing r by one. This
is a weighted comparison of exterior words, not a claim
that the marks have independent bits.

At a target of residual index j, ordinary moves can come
from at most G-2b+j sources, each of the same mass as
the target. The second kind comes from just the word
without z, sending at most 4b-j times the target mass
by (3) at j+1. Thus the combined incoming multiplier is
at most G+2b, even when the two mechanisms reach the same
word. Each source sends at least K-b-e copies, giving (4).
For (5) use only ordinary moves, bounding r by rho b+1
at both source and target. Multiplication over the w
successive conditional probabilities proves the claims.

A refinement explains the witness scarcity in a wide miss.
For each word avoiding Q let a_z count all legal ordinary
replacements by z, including a uniquely protecting item
when z itself meets all its sole clauses. Send directly to
words meeting Q exactly once. These target classes are
disjoint by z, and the other w-1 tested goods cannot be
inverse moves. If the miss retains at least half the mass,

    E[r + (sum_{z in Q} a_z)/w | miss] <= (G+2b-w+1)/w.

Thus a large miss on this induction branch leaves little
average freedom for these particular exchanges. This
conditional expectation need not hold for an arbitrary
individual word chosen later.

## 4. Timing on the lifted path

Follow Paid misses. At the early crossing stop, instead
of arbitrary completion, take all surviving rows as exterior
clauses with b=0 and always keep a larger child until
identification. This does not affect the prefix payments
or the crossing-stop case of the tradeoff. At a marked
cut run the modified induction above. If b=0 continue to
identification. All exterior tests of width at least three
use a larger-mass child. The free pair rule of Paid misses
is unchanged. A test touching a mark can miss only at
width one or two. The prefix also misses only at width at
most two.

Count h before the current test. In the forward simulation
the following ledger holds once the cut is reached:

    h >= d-K + e + b + X.                                    (6)

Indeed at the cut e+b is the number of surviving rows.
An opening adds one row and one hit. Free singleton hits
and projected pair hits each pay for one removed defective.
A miss removing a defective erases at least one row.
A double crossing erases two rows and spends one hit for
two removed defectives and one increment of X. Other
erasures only improve the inequality. Do not count future
projection hits in advance.

In the continuation an exterior hit adds at most one row
or pays for one projected defective. A marked miss with
projection deletes a mark for a defective. An assigned hit
deletes a mark and two defectives. A wide retirement moves
one mark to at most two exterior clauses or two marks to
at most three clauses. Other pure retirements are cheaper.
Thus (6) persists. Inserting skipped hits increases h.

For a wide exterior miss, (4) and (5) imply respectively

    K-b-e <= beta (G+2b),
    K-b-e <= beta G + [rho-(2-rho)beta] b + 1+beta.

The latter holds also for nonpositive lower surplus.
The number of marks never increases after the cut and
is at most .53d+O(1) by the row stopping rule. G counts
goods remaining after prior misses. Combining with (6)
gives (1) and (2). In the numerical corollaries one may
increase beta in the two local inequalities since both
G+2b and V are nonnegative.

### Terminal segments

Here is why a wide miss cannot slip in unaccounted on
lifting. Before any terminal completion the reduced tests
are unchanged up to naming and earlier missed padding.
Ordinary projection inserts hits. The avoiding exchange
in the score proof can change a final miss to a hit and
append tests. It leaves the earlier prefix intact.

At the end of the forward simulation all marks have been
retired. If goods remain, the exterior family at identification
is a singleton. Each of its K defectives needs a sole clause
by exchange with a remaining good. Thus e>=K and (6) gives
h>=d+X before any extra suffix. The one-good and two-good
terminal exceptions in the score induction leave no goods.
If no goods remain, no additional miss of positive reduced
width can occur unless a final miss changes to a hit. If
that changed miss had width at most two, at most two goods
are available for subsequent misses. If its width was at
least three, its state had b=0: a positive-mass word needs
at least one good in every active mark, untouched by an
exterior miss. Here G=w, and (4) implies K-e<=beta w<=1.
The changed test adds a hit, so again h>=d+X. Under further
lifts this suffix bound persists: earlier hits are kept and
a change to a last miss can only restore goods from that
last test. If all suffix misses together had at most two
goods available, they still do. This covers appended tests
as well as those chosen by the induction. Work with the
original pruned tree throughout.

## 5. A limit to the argument

If d-1 defectives are already fixed by singleton hits and
one remains among n items, testing floor(n/2) of them has
miss probability at least one half under the uniform layer.
For even n both children are equal. At the node this linear
width is compatible with optimal binary search. This example
does not assert a short worst-case tree from the HHW root.
The new restriction delays wide misses, but it does not
yet prevent a strategy accumulating savings after many hits.

Run python -B -m unittest test_wide_timing. The tests check
the rows, constants, adjacent-weight inequality, small
constrained exterior families and the joint score with
(4) weakened using the initial marks and the intervening
hit count on splitting trees through six labels. They do not verify the
general induction or the lift.
