# Combining first contacts, chains and unused path entropy

Unreviewed research draft with AI assistance. This gives one
comparison in which difficult first contacts have bounded cost,
arbitrary long-chain rules remain available, and ordinary later
splits have no charge. It also gives a limitation of relying on
reuse alone. All the earlier prefix, projection and layer arguments
are dependencies. The asymptotic question remains open.

## 1. A common bound

Use [Deep cut](DEEP_CUT.md) and let A be its total surviving arm
charge. In the final exterior count free pair paths (both ends
outside) of lengths 2, 4 and at least 5 by P2,P4,P5, respectively.
Count only original such paths still present without a change,
not paths created by opening cycles. Put

    S = .207 P2 + .131 P4 + .051 P5.

Use the stopping mean mu=1/2+4p per isolated triple where
p=(3-sqrt(5))/4 and q=1-p. Use the Joint draws conventions for
the full families, the public choices, optimal queries and hidden
assignment. Under the policy below a saving tree must satisfy

    n-T + (3d-n+F)/2 + max(-D0,.001 D0) + S
      + E[.012 J + .078 K + .007 L]
      <= A + E[.0192 N + .0175 X] + O(sqrt(n)).

Here F counts dense opening singleton misses. J,K,N refer only
to ordinary first contacts in [Padding odds](PADDING_ODDS.md)
section 1 with its exact definitions. L counts the two-observation
rules of Joint draws section 3 (take only rows with the certified
.007 gain). X counts the one-observation selections of section 2
below. In particular there is no Split width sum in this version.
On histories using these rules, each fresh packet is consumed once.

Select any applicable Joint draws or Long chain block, or a
probability-based Old pool or Second return block with the eligibility
restriction below. Count no gain for those blocks except the stated
L gain. For a remaining exact x+y with just one member of a fresh
triple and a fresh free bit, use section 2. Otherwise use section 3.
Selection is by a public deterministic priority, before group draws.
There is no requirement to charge the later behavior of a group.

For Old pool and Second return use only already drawn positions
outside fresh packets and free reserves. In particular a consumed
ordinary packet is available immediately after its observation.
Use actual public odds where required. Omit the automatic Old pool
test based on reference marginal bounds. The new packet draws need
not have those marginals. In this version every later ordinary test
without fresh packets is just a real observation and pays its own
binary entropy. No later charge or eligibility relies on a spent
packet retaining its original distribution.

## 2. Pay once, even without a return

Observe x+y. Use the first miss class of Joint draws (contract b,c)
and for class 1 require just a hit and the original positive triple.
Use tilt one. The normalized hit mass and mean are

    Z = 4 (p + qp(1-q^2)),
    M1 = (p(1+3p) + qp(1-q^2+2p)) / (Z/4).

The first miss has normalized mass 1 and mean 1+p. Choose the
hit probability l=(mu-1)/(M1-1-p). Then 0<l<1 and

    l log2 Z > -.0175.

This comparison ends after one observation, irrespective of what
is tested next. Even if a return would have been available, there
is no obligation to activate it. No delayed credits are needed.

## 3. Compatible first-contact rules

For an ordinary observation draw any needed fresh free padding
bits first with parameter p. Use only the positions actually
observed, so a private four-packet rule ignores all padding.
The public probability t of all padding being good integrates
over hidden bits, including any newly drawn ones. Use the actual
law. Neither query selection nor choice of tangent sees their
values. If needed the probability can be computed under the rules
up to this pre-orientation stage without a future policy.

Use the formulas of Padding odds section 3 with

    w=.015, v=mu-1-2w, u=1-v-w.

These are independent new weight draws conditional on the past
before cutoff. The orientation can still depend on the actual
padding. The conditional expected weight is mu even then.
Replace just the all-t row's cut by .4722 and its lower bound
by -.0192. The remaining lower bounds .012, .090 and zero
survive at the same endpoints and in the same multiple-packet
cases. Take the largest guaranteed payment applicable. For
four or more packets still observe only one position in each
of four privately, as there.

For clarity, if a fresh triple is not needed yet it has no
hidden orientation. For k=2,3,4 fresh weights in a multiple
contact they can be drawn in a single bounded group. Before
cutoff the tangents are bounded affine functions of the answer.
Apply them at the public history, averaging over the past data.
For a single packet, conditional on those data the lower bound
uses the actual padding indicator in place of t. Its average is
the claimed expression. A late draw can violate this calculation
by a bounded amount per consumed packet. The same convention
works with many fresh padding bits by drawing them singly.
If cutoff occurs during those draws then the affected packets
are late too. The weighted sum of t terms here does not condition
on avoiding the cutoff.

Use Joint draws section 5 with Long chain's cap and cutoff.
All fresh draws, including the new ordinary choices, still have
the stated conditional mean before cutoff and the required
variance bounds. Replay is unchanged. Conditional comparison
codes on special blocks and public tangents on ordinary ones
combine by that same entropy argument. In particular no
comparison with independent reference histories is required
for ordinary probes. Unexamined packets cannot remain in a
singleton before cutoff, since a feasible completion near the
remaining mean can vary their orientations. More explicitly,
until cutoff the unused target count is interior by at least
the size of one packet, so its weight can be chosen one.
After cutoff the usual expected tail size suffices.

## 4. Keeping the path slack

For an isolated free path of m edges write Q_m for 2^m times
its product mass. The high price is m+2r, with 2^(-2r)=4p.
The exact path recurrence in Open paths gives

    Q_1=2p(1+q), Q_2=4(p+qp^2),
    Q_(m+2)=2p Q_(m+1)+4pq Q_m.

Q_3=4p is tight. The logarithms of Q_m/(4p) for 2,4,5 exceed
.207,.131,.051 respectively. Convexity propagates .051 from
4,5 to all later lengths. These are independent factors before
the exterior total is imposed. Keeping them in the layer bound
does not change the prescribed mean or its bounded edits.

## 5. Why future reuse need not pay on legal trees

This is a separate example using [Later reuse](LATER_REUSE.md),
not an example of a minimax tree or a necessary prefix.
Take h disjoint copies of an old path u-w-v, a fresh positive
triple x,b,c and two fresh free bits y,e. Add 50h fresh free
buffer positions. Impose one total within one of the sum of
the prescribed means. For the comparison exterior use the
uniform permutation of a rounded type of path configurations
from the conditioned product. This fixes its layer within O(1)
of its mean and has the same entropy to O(log h) by the type
bound. The comparison does not constrain the logical family to
that type.

Use a correct strategy with the following legal initial tests per
copy, ending that copy's probe sequence at the first miss.

    x+y, y+e, e+u.

Visit all copies in order, then test centers w individually,
then finish with singletons, skipping forced tests. On the
comparison branch with a first miss one may project b,c as
usual and use the spare in the singleton finish. The physical
strategy can simply finish by testing individual original labels.
The construction needs only legal tests on the full restricted
families, dropping the requirement to choose optimal first queries.

Indeed every configuration of the 8h nonbuffer labels satisfying
the local clauses can be completed with the buffer for large h.
The total exceeds 8h and is below 50h. Each probe along the hit
sequence can therefore take both answers. Even w after activation
can have either value. The random draw cutoff cannot intervene
during the h probes, since even after consuming 5h new positions
there is linear room at both ends of the buffer.

Select the e,m=2 rule of Later reuse throughout, without an
earlier optional rule. With w good the old edges force u=v=1.
The frequency of this configuration is

    qp^2/(p+qp^2) + O(1/h) > .13

for large h. Given u=1, the chance of activation exceeds .20
by the tilted class means. Thus in expectation more than .026h
activations have no subsequent observation of u at all, since
the test of w forces u on these copies. No other copy's tests
use u. Even on every other activation at most one singleton
can test u. Consequently the signed sum of C_i-V_i is linear
in expectation under that policy. The shared budget policy,
in contrast, can choose X on each attempt, and S alone covers
all h charges. Neither estimate forces any particular optimal
tree to realize the example.

Run python -B -m unittest test_shared_budget test_padding_odds
test_later_reuse on one line. The new test uses the rational
log bounds from Padding odds, with 10^-7 allowance in the
changed weight formulas. For instance the weight errors are
below 10^-17, every log argument in those formulas is between
.001 and 1000, and the log derivative there is below 1500.
The checks verify numerical inequalities and local feasibility,
not the asymptotic transfer or optimality of any example.
