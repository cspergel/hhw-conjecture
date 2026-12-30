# Blocking a batch of shortened clauses

Unreviewed AI-assisted research draft. This adds a history
restriction to [Release fan](RELEASE_FAN.md). It covers
larger positive pools that would turn into many pairs at
a single negative answer. No assumption on the order of
creation of these pools is needed. The general asymptotic
problem remains open.

## 1. An exact layer test

In the assigned exterior use the positive clauses after
public simplification, before the one total. Choose disjoint
sets T, R, V of unfixed, unlinked assigned items. Let their
sizes be t >= 1, r >= 0 and n. The current real query
contains T. It may have arbitrary extras. Require:

1. Every old clause touching V meets T or R.
2. If T is all good, the bits of V must satisfy an increasing
   condition B. For example each earlier positive pool
   consisting of a pair in V and some members of T forces
   that pair on a miss of T.

Use public choices only. R consists of optional outside
guards, not required to be in the query. Let B(z) count
the words satisfying B by their number of defectives.
Write M=1+z. If coefficientwise

    z^(t+r) M^n >= M^r B(z),                              (1)

answer positively, retaining the single condition that T
hits. This does **not** fix every member of T or R.

Indeed hold the rest of the assigned list fixed and work
at each weight j on the selected sets. Let Q count inputs
missing T and P inputs hitting T. If Q is nonzero the
right coefficient bounds Q from above. Set all of T and R
defective. This preserves all exterior requirements away
from V by monotonicity, and frees V by condition 1. So
the left coefficient bounds P from below. The conclusion
P >= Q also holds trivially if Q=0. Redraw uniformly on
all P feasible hits with this same outside and weight.
Conditional entropy falls by at most log2((P+Q)/P) <= 1,
paid by the real test. More generally a coefficient factor
c >= 1 earns log2(2c/(1+c)) bits.

As in [Center lock](CENTER_LOCK.md) the selected weight
is recoverable on both sides. No pending status, debt,
exact total or discrepancy changes. Even with large sets
the discrepancy increment is identically zero. The
conditional entropy argument needs no report of the
outside bits. Reoptimize on the restricted family. Use
the rule after skipping known answers, taking just one
applicable positive restriction before other processing.
Do not also count ordinary observation credit or an
opening. A different priority restriction also prevents
a negative answer, though it may retain different clauses.

## 2. Adding different positive patterns

A useful extension replaces one cover by several. Keep T
fixed. For each chosen nonempty subset A of T choose
V_A, R_A outside T, disjoint from each other within this
choice. Require all clauses touching V_A to meet A or R_A,
and a miss of the whole T to imply B_A on V_A. Use the
same unfixed, assigned and unlinked conditions on the union.
If

    z^(|A|+|R_A|) M^|V_A| >= c_A M^|R_A| B_A(z)

coefficientwise for nonnegative constants c_A summing to
at least one, the hit rule still works. For this term
count only hits with exactly A defective in T and every
bit of R_A defective. Fix the weight of the union including
T and fix the outside. For each A separately partition
these inputs by the values off T, V_A and R_A. Within
each part having misses, the previous coefficient comparison
bounds the number of these hits below by c_A times the
miss count. Sum first over that partition. Each resulting
inequality has the same total miss count. Now sum over
A: the hits are disjoint by their exact pattern on T.
No common partition or independence is needed. Redraw
on the whole union at its old weight.

In particular suppose T missing would impose two distinct
pairs, and for each pair there is one member of T meeting
every old clause touching either endpoint. If these two
members differ, each singleton pattern contributes 1/2
since z M^2 dominates z(2+z)/2. If they coincide, use
that singleton pattern on all the endpoints: disjoint
pairs use z M^4 >= [z(2+z)]^2 and adjacent pairs use
the star inequality below. Thus one miss cannot create
two such pairs, even inside an arbitrarily large test.
The one-member cover for each pair is essential to this
argument. In its absence take two disjoint pairs and
two gates in the sharp example below at weight two.

## 3. Stars and the two forest examples

One positive pair has polynomial z(2+z). Two pairs with
a common center and distinct leaves form a star with

    S = z M^2 + z^2 = z + 3z^2 + z^3.

Both M^3 and z M^3 dominate S coefficientwise. Therefore
with r=0, if a miss would impose m vertex-disjoint such
stars and 1 <= t <= m, it is blocked. Multiply t copies of
the second comparison and m-t copies of the first. There
is no need to assign individual gates to individual stars.
Take V to be their vertices. Extra clauses are fine if
the cover condition holds. One may always drop other
requirements from B to get an upper bound.

With t=m+1 this universal claim fails: at weight m the
all-center word satisfies the stars but the left coefficient
vanishes. Section 4 shows how to realize the obstruction.
The count is for a *single* shortening event, not the
number of stars that can arise over an entire history.

In the two [Bounded trees](BOUNDED_TREES.md) constructions
there are 40 and 47 immediate child centers respectively
across the four roots. Use two private leaves per center
and the four independent root-pad pairs, disjoint from
those stars. With k=40 or 47 the test checks (1) for

    n=3k+8,   r=0,   B(z)=S^k [z(2+z)]^4.

All t from 1 through k+3 pass, giving **43 and 50**.
At k+4 the minimum coefficient on the right is 16 at
degree k+4 versus 1 on the left. Keeping only one edge per
star gives just 31 and 37 for this check.

These numbers apply when a miss of T would impose these
edges and T covers all clauses touching the chosen vertices.
For example they exclude forming the entire indicated pattern
by shortening pools at once from an otherwise unconstrained
exterior with this cover. They say nothing about a preexisting
forest with unguarded edges. The thresholds need not be
optimal for the full trees.

## 4. Sharpness of the coefficient test

For any nonempty increasing B, suppose (1) fails at j.
Use only the selected labels and impose the condition

    (every bit of T and R is one)
    OR
    (B holds and the weight on V and R together is at least j).

This is an increasing family described by positive pools:
write the second disjunct as monotone CNF, and append each
single member of T union R in turn to each clause, keeping
all copies. The result satisfies both conditions in section 1.
At total j the second disjunct forces T all good, and
every hit requires the first disjunct. Hence Q and P equal
the right and left coefficients exactly. For uniform input
the entropy loss of forcing a hit exceeds one bit even with
the best redraw at this weight. This is a limitation of a
universal same-layer hit rule under these two conditions.
It does not quantify the cost of constructing the clauses,
or exclude other moves, such as answering negatively.

## 5. Disjoint pairs and an asymptotic threshold for this rule

For m disjoint pairs take n=2m and B(z)=[z(2+z)]^m.
At r=0 the first m that works for a given t satisfies

    m_min(t)/t -> alpha = max_{0<z<1} -ln(z)/ln(rho(z)),
    rho(z) = (1+z)^2 / (z(2+z)),
    1.3588064 < alpha < 1.3588066.

This is a threshold for the local comparison, unrelated
to the conjectured global cutoff ratio of three. Existence
follows from the check at (t,m)=(1,2) by multiplying t
copies. Increasing m preserves the comparison by multiplying
by M^2 on the left and z(2+z) on the right.

Necessity follows by evaluating (1) at each z>0, giving
z^t rho(z)^m >= 1. For sufficiency fix epsilon>0 and use
m=ceil((alpha+epsilon)t). The function

    ln z + (alpha+epsilon) ln rho(z)

is strictly positive on (0,infinity) and tends to infinity
at either end since alpha>1. Its minimum delta is positive.
Thus the ratio of left to right values is at least exp(t delta).
For any degree j in the right support [m,2m] set

    z=(j-t)/(2m-j+t).

The term of degree j is maximal among terms of z^t M^(2m)
at this z: the binomial law has integer mean j-t, a mode
by the adjacent-term ratio. Consequently this term alone
is at least the left value divided by 2m+1, hence eventually
at least the whole right value uniformly in j. Cancel z^j
to prove coefficient dominance.

To evaluate alpha put D=(1+z)(2+z). The derivative of ln rho
in ln z is -2/D. The derivative of the maximized expression
has sign opposite to D ln rho + 2 ln z. This latter function
has derivative D' ln rho > 0 in z, tends to minus infinity
at zero and is positive at one. At its unique zero the
maximum equals D/2. The test brackets that zero by
.22267611 and .22267612 with rational log enclosures.

## 6. Checks

Run python -B -m unittest test_batch_miss. The checks include
direct enumeration of the sharp examples at small sizes,
arbitrary extra clauses through a single gate on two pairs,
star and forest coefficients, the log bracket and the table
below. Entries give the first m for the pair test (1).

| Guard count r | t=1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| 0 | 2 | 4 | 5 | 6 | 8 | 9 |
| 1 | 4 | 5 | 7 | 8 | 9 | 11 |
| 2 | 6 | 7 | 8 | 10 | 11 | 12 |
| 3 | 9 | 9 | 10 | 11 | 13 | 14 |

The proof leaves open mixed histories where the clauses
have different times of shortening, where older conditions
on the same vertices have no small cover, or where pending
links prevent the redraw.
